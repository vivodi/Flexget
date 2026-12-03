# Transmission with Docker

FlexGet and Transmission make a great pair: FlexGet decides which `.torrent` files to grab (for example, from an RSS feed) and Transmission handles downloading the actual content. Using Docker volumes lets the two containers share a watch directory so FlexGet can drop `.torrent` files directly for Transmission to pick up.

## Build a Transmission image (optional)

If you want to build your own lightweight Transmission image, create a directory and add the following `Dockerfile`:

```dockerfile
FROM        alpine

ARG         DOCKER_UID=1000

# Create a user to run the application
RUN         adduser -D -u ${DOCKER_UID} transmission
WORKDIR     /home/transmission

# Data and config volumes
VOLUME      /home/transmission/.config
VOLUME      /home/transmission/Downloads
VOLUME      /home/transmission/incomplete
VOLUME      /home/transmission/watch

# Install Transmission
RUN         apk update && apk add --no-cache transmission-daemon

EXPOSE      9091

USER        transmission
ENTRYPOINT  ["transmission-daemon", "--foreground", "--log-info"]
```

Navigate into the directory and build the image (substituting your host user's UID if needed):

```console
$ docker build --build-arg DOCKER_UID=1000 -t transmission:latest .
```

## Launch the containers

Docker volumes allow you to mount host directories into your containers:

- Config files stay on the host, making them easy to edit.
- Torrent data and metadata persist even if you recreate or upgrade a container.
- Two containers can share a directory—FlexGet can save `.torrent` files directly into Transmission's watch directory.

Once launched, you can manage container state with `docker stop` and `docker start`.

### Transmission

Create the necessary directories on your host:

```console
$ mkdir -p \
    /path/to/transmission/config \
    /path/to/transmission/incomplete \
    /path/to/transmission/watch \
    /path/to/downloads
```

Launch the Transmission container:

```console
$ docker run -d \
    --env "TZ=America/Los_Angeles" \
    --name transmission \
    --net host \
    --publish 9091:9091 \
    --restart always \
    --volume /path/to/transmission/config:/home/transmission/.config \
    --volume /path/to/transmission/incomplete:/home/transmission/incomplete \
    --volume /path/to/transmission/watch:/home/transmission/watch \
    --volume /path/to/downloads:/home/transmission/Downloads \
    transmission:latest
```

The first startup generates a default configuration file at `/path/to/transmission/config/transmission-daemon/settings.json`. Stop the container before editing it:

```console
$ docker stop transmission
```

Choose a password for the Transmission web UI and update `/path/to/transmission/config/transmission-daemon/settings.json`:

```json
{
  "blocklist-enabled": true,
  "blocklist-url": "http://john.bitsurge.net/public/biglist.p2p.gz",
  "download-dir": "/home/transmission/Downloads",
  "incomplete-dir": "/home/transmission/incomplete",
  "incomplete-dir-enabled": true,
  "rpc-authentication-required": true,
  "rpc-bind-address": "0.0.0.0",
  "rpc-enabled": true,
  "rpc-password": "password",
  "rpc-port": 9091,
  "rpc-url": "/transmission/",
  "rpc-username": "you",
  "rpc-whitelist": "127.0.0.1",
  "rpc-whitelist-enabled": false,
  "start-added-torrents": true,
  "trash-original-torrent-files": true,
  "watch-dir": "/home/transmission/watch",
  "watch-dir-enabled": true
}
```

Save your changes and start Transmission again:

```console
$ docker start transmission
```

The web UI will be available at `http://your-host:9091/transmission/web/` (do not omit the trailing slash).

### FlexGet

Create the configuration directory on your host:

```console
$ mkdir -p /path/to/flexget
```

Start the official [`flexget/flexget`](https://hub.docker.com/r/flexget/flexget) container, mounting the shared watch directory to `/torrents`:

```console
$ docker run -d \
    --env "TZ=America/Los_Angeles" \
    --name flexget \
    --restart always \
    --volume /path/to/flexget:/config \
    --volume /path/to/transmission/watch:/torrents \
    flexget/flexget \
    daemon start
```

With these volume settings, FlexGet can save `.torrent` files to `/torrents`, which maps directly to Transmission's watch directory.

Your config file lives at `/path/to/flexget/config.yml`. After editing it, reload the configuration without restarting the container:

```console
$ docker exec flexget flexget daemon reload-config
```
