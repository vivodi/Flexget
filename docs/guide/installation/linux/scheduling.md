# Scheduling

## Configuration

Before scheduling FlexGet you must [write a configuration file](/guide/configuration/index) and test that it works correctly. The SQLite database file will get created in the same directory with the configuration file, so please make sure the user executing flexget has write access to that path.

## Scheduling

FlexGet can be periodically executed from user crontab or via systemd. Another popular option is to run it as a continuously running daemon with built in scheduling.

### Daemon Mode

With FlexGet running in [daemon mode](/guide/daemon) you can use the [`scheduler`](/plugins/scheduler) plugin to define when your tasks should be run inside the configuration file.

To start the daemon at system boot you could use following cronjob:

```text
@reboot /usr/local/bin/flexget daemon start -d
```

Note that the path in this example needs to be adapted to your environment. There are also some other methods available, listed [here](/guide/daemon.md#starting-the-daemon).

(using-cronjobs)=

### Using Cronjobs

#### Determine full path to executable

To determine where FlexGet command resides run:

```console
$ which flexget
```

Example output: `/usr/local/bin/flexget`. This may be different in your environment! If you used virtualenv installation remember to activate it before running the previously mentioned command.

#### Edit crontab

FlexGet is meant to be executed from users own crontab, **not** from /etc/crontab (root). Although this is possible it is highly discouraged.

To change default editor for crontab, you can use command:

```console
$ export EDITOR=nano
```

^You may wish to add this into your ~/.bashrc so it will be always the default editor^

To edit user crontab execute command (Note: [ubuntu](https://help.ubuntu.com/community/CronHowto#Enable%20User%20Level%20Cron)):

```console
$ crontab -e
```

Enter one new line on crontab:

```text
@hourly /usr/local/bin/flexget --cron execute
```

This will run FlexGet every hour. You may run it more frequently as well, but I wouldn't recommend going below 30 minutes since it will cause unnecessary load on RSS-feeds and pages you're subscribed to. Some feed providers even ban your IP if you request feed too often.

To run more often you may use crontab in form of:

```text
*/30 * * * * /usr/local/bin/flexget --cron execute
```

Where 30 is the time between executions.

#### Verification

Once FlexGet runs successfully from crontab it will log this few times into the log file. The log file is located in same directory as your configuration file.

### Using systemd/timers

If your system is running with systemd you can directly configure it to run the command every hours as the current user with the following command:

```console
$ systemd-run --on-active="1h" --uid=`id -u` --gid=`id -g` `which flexget` execute
```

This will prompt you for the root password (as system services require root to be configured) and then will let you know the name of the service. You can confirm it was scheduled by looking at the system.d scheduler with `systemctl list-timers`.

## More options

Further more complicated upstart jobs etc can be found [Linux/AutoStart](auto-start)
