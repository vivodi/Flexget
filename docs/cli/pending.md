# `pending`

View and manage entries [pending approval](/plugins/pending_approval).

## Sub-commands

| Sub-command | Option                                                                                   | Description                                                          |
| ----------- | ---------------------------------------------------------------------------------------- | -------------------------------------------------------------------- |
| `list`      | List pending entries                                                                     |                                                                      |
|             | _optional:_                                                                              |                                                                      |
|             | `--task-name <task_name>`                                                                | Filter by `<task_name>`                                              |
|             | `--approved`                                                                             | Show only approved entries                                           |
|             | `--pending`                                                                              | Show only pending entries                                            |
|             | [`--table-type {plain,porcelain,github,single,double}`](/cli/index.md#table-list-styles) | Select output table style                                            |
|             | [`--porcelain`](/cli/index.md#table-list-styles)                                         | Make the output parseable. Similar to using `--table-type porcelain` |
| `approve`   |                                                                                          | Approve pending entries                                              |
|             | _positional:_                                                                            |                                                                      |
|             | `(<entry_id>\|all)`                                                                      | Approve one pending entry by ID, or all pending entries              |
| `reject`    |                                                                                          | Reject pending entries                                               |
|             | _positional:_                                                                            |                                                                      |
|             | `(<entry_id>\|all)`                                                                      | Reject one pending entry by ID, or all pending entries               |
| `clear`     | Clear all unapproved pending entries                                                     |                                                                      |
|             | _optional:_                                                                              |                                                                      |
|             | `--task-name <task_name>`                                                                | Filter by task name                                                  |

## Examples

```console
$ # List all pending entries
$ flexget pending list

$ # Approve all pending entries
$ flexget pending approve all
```
