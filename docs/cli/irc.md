# `irc`

View and manage [`irc`](/plugins/irc) connections.

## Actions

| action    | option             | description                                |
| --------- | ------------------ | ------------------------------------------ |
| `status`  |                    | Shows status for a specific IRC connection |
|           | _positional:_      |                                            |
|           | `<irc_connection>` | Title of the IRC connection                |
| `restart` |                    | Restart an IRC connection                  |
|           | _positional:_      |                                            |
|           | `<irc_connection>` | Title of the IRC connection                |
| `stop`    |                    | Stops an irc connection                    |
|           | _positional:_      |                                            |
|           | `<irc_connection>` | Title of the IRC connection                |

## Examples

```console
$ # shows the status for a specific irc connection
$ flexget irc status
```
