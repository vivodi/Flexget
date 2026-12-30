# Installation via uv

[uv](https://docs.astral.sh/uv/) has multiple purposes, but one of them ([uv tool](https://docs.astral.sh/uv/guides/tools/)) is to easily install python based CLI tools (like FlexGet!) and not worry about the virtual environment or python management yourself. Here are the steps to install and update FlexGet using uv tool.

## Install uv

Instructions can be found [at the uv website.](https://docs.astral.sh/uv/getting-started/installation/)

## Install FlexGet

We can then use uv to install FlexGet:

```console
$ uv tool install flexget
```

or with fully locked dependency versions:

```console
$ uv tool install flexget[locked]
```

This will install FlexGet into a uv managed virtual environment, and add the binaries to your PATH.

The `locked` extra is not required, but is recommended.

:::{admonition} Benefits and downsides of `locked`
:class: tip
**Benefits:**

- Ensures you get the exact direct and transitive dependency versions that FlexGet was tested with.
- Provides reproducible installations across different environments and over time.
- Prevents unexpected breakage caused by newly released upstream dependency updates.

**Downsides:**

- More dependencies will need to be updated when upgrading FlexGet.
- Version conflicts are more likely when adding extra packages with `--with`, because all direct and transitive dependencies are pinned to exact versions.
- Security patches or bug fixes in dependencies will not be picked up until a new version of FlexGet is released with an updated lockfile.
- It is only available in official builds (where `BUILD_LOCKED_EXTRAS` is enabled), not when installing directly from source or a Git repository without that environment variable.
  :::

### Specifying python version

You can also specify what version of python you would like to use

```console
$ uv tool install flexget[locked] --python 3.13
```

:::{warning}
You probably don't want to specify a specific FlexGet version during `uv tool install`, as this version constraint will keep applying when you try to `uv tool upgrade` later. It is better to do the install, then "upgrade" to the specific version you need right now.
:::

### Adding extras

There are several extras we include that install optional dependencies needed by some of the most common plugins. They are:

- [`boto3`](/plugins/sns)
- [`deluge`](/plugins/deluge)
- ftp (used by [`ftp_list`](/plugins/ftp_list) and [`ftp_download`](/plugins/ftp_download) plugins)
- [`qbittorrent`](/plugins/qbittorrent)
- [`plexapi`](/plugins/plex)
- [`rarfile`](/plugins/decompress)
- sftp (used by [`sftp_list`](/plugins/sftp_list), [`sftp_download`](/plugins/sftp_download) and [`sftp_upload`](/plugins/sftp_upload) plugins)
- [`subliminal`](/plugins/subliminal)
- [`transmission`](/plugins/transmission)
- [`telegram`](/plugins/telegram)
- all (this will include all of the above)

You can specify them when installing and an appropriate version of the dependency will be installed and upgraded alongside flexget for you. e.g.

```console
$ uv tool install flexget[locked,all]
$ uv tool install flexget[locked,deluge,telegram]
```

If you need extra dependencies other than the extras listed above, they can also be specified.

```console
$ uv tool install flexget[locked] --with myotherdependency
```

:::{note}
If you later decide you want to switch python versions or change extras, you can simply run the `uv tool install` command again with your new options.
:::

## Run FlexGet

FlexGet will be added to your PATH, so you can run it from anywhere.

```console
$ flexget --help
```

## Uninstalling

If you installed with this method, you can:

```console
$ uv tool uninstall flexget
```
