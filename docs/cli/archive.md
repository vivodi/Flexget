# `archive`

Search and manipulate the [`archive`](/plugins/archive) plugin database.

## Sub-commands

| Sub-command   | Option                                                                                   | Description                                                           |
| ------------- | ---------------------------------------------------------------------------------------- | --------------------------------------------------------------------- |
| `search`      |                                                                                          | Search from the archive                                               |
|               | _positional:_                                                                            |                                                                       |
|               | `<keyword>`                                                                              | Keyword(s) to search for                                              |
|               | _optional:_                                                                              |                                                                       |
|               | `--tags <tag> [<tag> ...]`                                                               | Tag(s) to search within                                               |
|               | `--sources <source> [<source> ...]`                                                      | Source(s) to search within                                            |
|               | [`--table-type {plain,porcelain,github,single,double}`](/cli/index.md#table-list-styles) | Select output table style                                             |
|               | [`--porcelain`](/cli/index.md#table-list-styles)                                         | Make the output parseable. Similar to using `--table-type porcelain`  |
| `inject`      |                                                                                          | Inject entries from the archive back into tasks                       |
|               | _positional:_                                                                            |                                                                       |
|               | `ID`                                                                                     | Archive ID of an item to inject                                       |
|               | _optional:_                                                                              |                                                                       |
|               | `--immortal`                                                                             | Injected entries will not be able to be rejected by any plugins       |
|               | _execute arguments:_                                                                     |                                                                       |
|               |                                                                                          | Arguments from the [`execute` command](/cli/execute) are allowed here |
| `tag-source`  |                                                                                          | Tag all archived entries within a given source                        |
|               | _positional:_                                                                            |                                                                       |
|               | `<source>`                                                                               | The source whose entries you would like to tag                        |
|               | `<tag>`                                                                                  | The tag(s) you would like to apply to the entries                     |
| `consolidate` |                                                                                          | Migrate old archive data to new model. This may take a long time.     |

## Examples

```console
$ # searches the archive for "foo"
$ flexget archive search "foo"
```
