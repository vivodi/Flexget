# `failed`

list or clear remembered failures

## Sub-commands

| Sub-command | Option                                                                                   | Description                                                          |
| ----------- | ---------------------------------------------------------------------------------------- | -------------------------------------------------------------------- |
| `list`      |                                                                                          | List all the entries that have had failures                          |
|             | _optional:_                                                                              |                                                                      |
|             | [`--table-type {plain,porcelain,github,single,double}`](/cli/index.md#table-list-styles) | Select output table style                                            |
|             | [`--porcelain`](/cli/index.md#table-list-styles)                                         | Make the output parseable. Similar to using `--table-type porcelain` |
| `clear`     |                                                                                          | Clear all failures from database so they can be retried              |

## Examples

```console
$ # lists all the entries with failures
$ flexget failed list
```
