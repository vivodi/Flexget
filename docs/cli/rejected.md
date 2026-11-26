# `rejected`

List or clear [remembered rejections](/plugins/remember_rejected).

## Sub-commands

| Sub-command | option                                                                                   | description                                                          |
| ----------- | ---------------------------------------------------------------------------------------- | -------------------------------------------------------------------- |
| `list`      |                                                                                          | List all entries that have been rejected                             |
|             | _optional:_                                                                              |                                                                      |
|             | [`--table-type {plain,porcelain,github,single,double}`](/cli/index.md#table-list-styles) | Select output table style                                            |
|             | [`--porcelain`](/cli/index.md#table-list-styles)                                         | Make the output parseable. Similar to using `--table-type porcelain` |
| `clear`     |                                                                                          | Clear all rejected entries from the database so they can be retried  |

## Examples

```console
$ # lists all rejected entries
$ flexget rejected list
```
