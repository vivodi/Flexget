# Scheduling

FlexGet can be scheduled to run automatically in two main ways:

1. **System Scheduling**: Periodically invoking `flexget execute` (or `flexget --cron execute`) using your operating system's built-in scheduler (such as `cron`, `systemd` timers, Windows Task Scheduler, or macOS `launchd`).
2. **Daemon Mode**: Running FlexGet continuously in the background as a daemon, using its built-in [`scheduler`](/plugins/scheduler) plugin to define when tasks run.

(daemon mode)=

## Daemon Mode

FlexGet can be run in daemon mode, which means it will always run in the background, periodically running tasks on a schedule, or running the tasks initiated by another instance of FlexGet. When using daemon mode, you will typically want to configure it to start automatically on system boot—see [Platform Guides](#platform-guides) below for instructions for your operating system. Also see the [daemon CLI documentation](/cli/daemon).

### Usage

To launch the FlexGet daemon, use the `start` command:

:::{tip}
Using the optional `-d` switch will send the FlexGet daemon to the background.
:::

```console
$ flexget daemon start [-d]
```

To stop a currently running daemon you can use `stop`:

```console
$ flexget daemon stop
```

To check the status of the FlexGet daemon you can use `status`:

```console
$ flexget daemon status
```

To have the daemon reload the config file from disk you can use the `reload-config` command:

```console
$ flexget daemon reload-config
```

### Remote Execution

If you run `flexget execute` while a daemon is running, the execution will be sent to the running daemon, and either run immediately, or queued for execution after the current running task has finished. The log results of this execution will be sent back to the calling terminal for viewing as well. This means that if you are running a daemon, you need not worry about concurrent calls of `flexget execute` having problems due to the lock file.

### Built-in Scheduling

The [`scheduler`](/plugins/scheduler) plugin is responsible for executing your tasks periodically. By default, it will run all tasks once an hour when FlexGet is running in daemon mode. Please see the [`scheduler`](/plugins/scheduler) documentation for more information on setting up schedules.

## Platform Guides

Choose your operating system or device below to configure periodic scheduling or automatic daemon startup on boot:

```{toctree}
:maxdepth: 1

windows
linux
macos
readynas
synologynas
buffalolinkstation
```
