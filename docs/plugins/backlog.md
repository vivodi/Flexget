# Backlog

Keeps task entries in a temporary backlog for a given amount of time and re-injects them into the task on subsequent executions if they are no longer returned by the task's inputs.

:::{note}
`backlog` is a built-in plugin and is enabled on all tasks by default. It is primarily used internally by other plugins (such as [`retry_failed`](/plugins/retry_failed) and [`series`](/plugins/series/index)), though it can also be configured manually on a task.
:::

## Configuration

```yaml
backlog: <interval>
```

The value must be a valid interval string (e.g., `seconds`, `minutes`, `hours`, `days`, `weeks`).

### Example

Keep all entries seen in this task in the backlog for 4 days:

```yaml
tasks:
  my_task:
    rss: http://example.com/feed.xml
    backlog: 4 days
```

## How it works

1. **Snapshot before metainfo:** Before the `metainfo` phase runs, `backlog` takes a serialized snapshot of each entry's initial state so it can be restored cleanly later.
2. **Input injection:** At the end of the `input` phase, `backlog` restores any stored entries for the current task that are not already present in the task (matched by both `title` and `url`).
3. **Expiration cleanup:** During the `input` phase, expired entries (`expire < now`) for the current task are purged from the database.
4. **Learning entries:**
   - When `backlog: <interval>` is explicitly configured on a task, all current entries in the task are saved to the backlog with an expiration time of `now + <interval>`. If an entry with the same `title` already exists in that task's backlog, its expiration time is extended if the new expiration is later.
   - When a task is aborted (`on_task_abort`), any entries currently in the task are automatically saved to the backlog with no extra duration so they will be retried on the next execution.

## Commandline usage

See the [`backlog` CLI](/cli/backlog) documentation.
