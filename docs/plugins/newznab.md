# Newznab plugin

:::{tip}
This plugin is part of [search](/plugins/index.md#search) plugin system
:::

The newznab plugins is used in conjunction with the [`discover`](/plugins/discover) plugins.

With the [`next_series_episodes`](/plugins/next_series_episodes)

```yaml
discover:
  what:
    - next_series_episodes: yes
  from:
    - newznab:
        website: <value>
        apikey: <value>
        category: <value>
```

or the [`movie_list`](/plugins/movie_list)

```yaml
discover:
  what:
    - movie_list: movies
  from:
    - newznab:
        website: <value>
        apikey: <value>
        category: <value>
```

You need then to configure the newznab plugins, which take 3 parameters:

| Option   | Description                                                             |
| -------- | ----------------------------------------------------------------------- |
| website  | website of the newznab server                                           |
| apikey   | most newznab requires this key in order to make search on their website |
| category | type of search to do on newznab tv or movie                             |
