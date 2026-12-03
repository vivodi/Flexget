# Installation via Docker

## Install Docker

Follow the instructions for your operating system [here](https://docs.docker.com/engine/install/).

## FlexGet Docker image

Official multi-architecture images (`linux/amd64` and `linux/arm64`) are published to:

- [flexget/flexget](https://hub.docker.com/r/flexget/flexget) (Docker Hub)
- [ghcr.io/flexget/flexget](https://github.com/flexget/flexget/pkgs/container/flexget) (GitHub Container Registry)

The image is based on `python:3.11-alpine`, sets `WORKDIR /config` and `ENTRYPOINT ["flexget"]`, and pre-installs FlexGet's optional dependency groups (`all`), including:

- `boto3`
- `deluge-client`
- `ftputil`
- `libtorrent`
- `matrix-nio`
- `paramiko`
- `plexapi`
- `pysftp`
- `python-telegram-bot`
- `qbittorrent-api`
- `rarfile`
- `subliminal`
- `transmission-rpc`

If you need other Python or Alpine packages, see [Customizing the image](#customizing-the-image) below.

### Image tags

Valid image tags:

- `latest` (default) - latest tagged release
- `develop` - latest commit on the `develop` branch
- `major.minor.patch` version (e.g. `flexget/flexget:3.22.18`)
- `major.minor` version (e.g. `flexget/flexget:3.22`)
- `major` version (e.g. `flexget/flexget:3`)

:::{tip}
Since configuration files may need updating when the minor version gets bumped, it is best practice to pin at least the minor version in your `compose.yaml` or `docker run` command (e.g. `flexget/flexget:3.22`) rather than using `latest`.
:::

## Usage

Because the image uses `ENTRYPOINT ["flexget"]`, any command arguments passed to the container are forwarded directly to `flexget`. Passing `daemon start` runs FlexGet continuously in daemon mode.

::::{tab-set}
:sync-group: docker

:::{tab-item} docker run
:sync: docker-run

```console
$ docker run -d \
    --name flexget \
    -v /host/config:/config \
    -v /host/downloads:/downloads \
    -e TZ=UTC \
    -p 5050:5050 \
    --restart unless-stopped \
    flexget/flexget \
    daemon start
```

**Parameters:**

- `-v /host/config:/config` _(required)_: Mounts the host configuration directory to `/config` inside the container.
- `-v /host/downloads:/downloads` _(optional)_: Mounts any host directories referenced by your tasks (downloads, media libraries, watch folders, etc.).
- `-e TZ=UTC` _(optional)_: Sets the container timezone (e.g., `Asia/Tokyo`, `America/Los_Angeles`). Defaults to `UTC`.
- `-p 5050:5050` _(optional)_: Exposes port `5050` for the WebUI.
- `--restart unless-stopped` _(optional)_: Automatically restarts the container on exit or host reboot unless manually stopped (or use `always`).

:::

:::{tab-item} docker compose
:sync: docker-compose

Create a file called `compose.yaml`:

```yaml
services:
  flexget:
    image: flexget/flexget
    container_name: flexget
    command:
      - daemon
      - start
    ports:
      - 5050:5050 # optional: for WebUI
    environment:
      - TZ=UTC # optional: e.g. America/Los_Angeles
    volumes:
      - /host/config:/config # required
      - /host/downloads:/downloads # optional
    restart: unless-stopped
```

In the same directory as `compose.yaml`, start the container in detached mode:

```console
$ docker compose up -d
```

:::

::::

Replace the host paths under `volumes` (e.g. `/host/config` and `/host/downloads`) with the directories on your host. Any paths you reference in `config.yml` must be mounted into the container.

Replace `UTC` in `TZ` with your desired timezone from the [tz database](https://en.wikipedia.org/wiki/List_of_tz_database_time_zones) (using the **TZ identifier** column).

### Configuration and WebUI

- Place your `config.yml` inside the host directory mounted to `/config` (e.g. `/host/config/config.yml`). FlexGet also stores its SQLite database (`db-config.sqlite`) and logs in `/config`.
- Exposing `-p 5050:5050` alone does not enable the WebUI; you must also configure `web_server` in `config.yml`. See {doc}`/guide/web-ui/index` for setup details.

### Running FlexGet commands

You can run any FlexGet CLI command inside the running container using `docker exec` (or `docker compose exec`):

::::{tab-set}
:sync-group: docker

:::{tab-item} docker run
:sync: docker-run

```console
$ docker exec flexget flexget check
$ docker exec flexget flexget daemon reload-config
$ docker exec flexget flexget execute --now
$ docker exec -it flexget flexget web passwd <password>
```

:::

:::{tab-item} docker compose
:sync: docker-compose

```console
$ docker compose exec flexget flexget check
$ docker compose exec flexget flexget daemon reload-config
$ docker compose exec flexget flexget execute --now
$ docker compose exec -it flexget flexget web passwd <password>
```

:::

::::

To view container logs, run `docker logs -f flexget` (or `docker compose logs -f flexget`).

## Customizing the image

If you need to install additional Python (`pip`) or Alpine (`apk`) packages, you can either build your own Docker image (recommended) or use a custom entrypoint script.

### Custom Dockerfile

Create a `Dockerfile`, adding any extra `apk` or Python packages you need:

```dockerfile
FROM flexget/flexget

RUN apk add --no-cache PKG && \
    pip install --no-cache-dir PKG
```

Build the image from the directory containing your `Dockerfile`:

```console
$ docker build -t my-flexget:latest .
```

You can then run it using the same `docker run` or `compose.yaml` configuration shown in the [Usage](#usage) section above, substituting your custom image tag (`my-flexget:latest`). To rebuild with the latest base image and packages, run:

```console
$ docker build --pull --no-cache -t my-flexget:latest .
```

### Custom entrypoint

:::{note}
A custom entrypoint installs packages every time the container starts, which slows down startup and requires network access at runtime. Prefer a [Custom Dockerfile](#custom-dockerfile) when possible.
:::

Create an `entrypoint.sh` script inside your `/host/config` directory:

```sh
#!/bin/sh
set -e

apk add --no-cache "$PKG1"
pip install --no-cache-dir "$PKG2"
exec flexget "$@"
```

Using `exec flexget "$@"` ensures `flexget` runs as PID 1 so it receives shutdown signals (`SIGTERM`) cleanly and still accepts arguments such as `daemon start`.

Make sure the script is executable:

```console
$ chmod +x /host/config/entrypoint.sh
```

Pass the custom entrypoint when starting the container:

::::{tab-set}
:sync-group: docker

:::{tab-item} docker run
:sync: docker-run

Add the `--entrypoint` argument:

```console
$ docker run -d \
    --name flexget \
    -v /host/config:/config \
    --entrypoint /config/entrypoint.sh \
    --restart unless-stopped \
    flexget/flexget \
    daemon start
```

:::

:::{tab-item} docker compose
:sync: docker-compose

Add `entrypoint`:

```yaml
services:
  flexget:
    image: flexget/flexget
    container_name: flexget
    entrypoint: /config/entrypoint.sh
    command:
      - daemon
      - start
    volumes:
      - /host/config:/config
    restart: unless-stopped
```

:::

::::
