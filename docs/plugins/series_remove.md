# Series Remove

Removes accepted entries for series, season or episode from the [`series`](/plugins/series/index) plugin database.

Similar to the CLI command [`flexget series remove`](/cli/series)

```yaml
series_remove: yes
```

## Options

The optional `forget` parameter will remove the entries from the _entire database_ (including [`seen`](/plugins/seen) plugin).

Similar to the CLI command [`flexget series forget`](/cli/series)

```yaml
series_remove:
  forget: yes
```
