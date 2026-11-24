# Limetorrents

:::{tip}
This plugin is part of [search](/plugins/index.md#search) plugin system
:::

This search plugin will get results from [https://www.limetorrents.cc](https://www.limetorrents.cc)

## Configuration

Simply enable the plugin:

```yaml
limetorrents: yes
```

You can specify a single category:

```yaml
limetorrents:
  category: movies
```

## List of possible categories

- `all`
- `anime`
- `applications`
- `games`
- `movies`
- `music`
- `tv`
- `other`

You can also specify the sorting of the entries:

```yaml
limetorrents:
  order_by: date
```

This can be either `date` or `seeds`.

Category defaults to `all` and order_by to `date` if none is specified.
