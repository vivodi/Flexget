# aRGENTeaM

:::{tip}
This plugin is part of [search](/plugins/index.md#search) plugin system
:::

Retrieves results from [www.argenteam.net](http://www.argenteam.net/), latin american (Argentina) web.

Add an entry field `argenteam_subtitle`, which contains subtitle’s url.

## Configuration

| Option          | Description                                                                              |
| --------------- | ---------------------------------------------------------------------------------------- |
| force_subtitles | `yes` or `no`. Force download release with subtitles made by aRGENTeaM. Default is `yes` |

## Examples

### Simple download

```yaml
argenteam:
  force_subtitles: yes
```

### Download video and subtitles

```yaml
argenteam:
  force_subtitles: yes
exec: ./argenteam_download_subtitle.sh '{{argenteam_subtitle}}' /downloads/transmission >> argenteam_subtitles.log
```

#### Script to download

argenteam_download_subtitle.sh

```console
$ wget "$1" -qO subs.zip
$ unzip -o subs.zip -d "$2"
$ rm subs.zip
```
