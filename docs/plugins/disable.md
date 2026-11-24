# Disable

This plugin can be used to disable a plugin which you have included via the [`template`](/plugins/template) or [`include`](/plugins/include) plugin, as well as to disable [builtin](/guide/index) plugins.

## Configuration

This plugin should be configured with either the name of the plugin you wish to disable, or a list of plugins you wish to disable. You can also use the special term `builtins` to disable all builtin plugins.

## Example (disabling plugins from a template)

```yaml
movies:
  download: ~/torrents/movies/
  imdb:
    min_score: 6.2
    .
    .

tasks:
  nzbs:
    template: movies
    disable: download
    sabnzbd:
      .
      .
```

Task nzbs uses all other configuration from template movies but removes the download plugin and instead uses [`sabnzbd`](/plugins/sabnzbd).

## Example (disabling builtin plugins)

Disables all builtins:

```yaml
disable: builtins
```

Disables the [`seen`](/plugins/seen) and [`seen_info_hash`](/plugins/seen_info_hash) builtins:

```yaml
disable:
  - seen
  - seen_info_hash
```
