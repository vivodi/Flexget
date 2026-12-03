# Linux / BSD

## Configuration

Before scheduling FlexGet you must [write a configuration file](/guide/configuration/index) and test that it works correctly. The SQLite database file will get created in the same directory with the configuration file, so please make sure the user executing flexget has write access to that path.

## Scheduling

FlexGet can be periodically executed from user crontab or via systemd. Another popular option is to run it as a continuously running daemon with built in scheduling.

### Daemon Mode

With FlexGet running in [daemon mode](/guide/scheduling/index.md#daemon-mode) you can use the [`scheduler`](/plugins/scheduler) plugin to define when your tasks should be run inside the configuration file.

To have the daemon start automatically on system boot, see [Auto-Starting the Daemon](#auto-starting-the-daemon) below (or [Platform Guides](/guide/scheduling/index.md#platform-guides) for other operating systems).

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

## Auto-Starting the Daemon

If you prefer running FlexGet in [daemon mode](/guide/scheduling/index.md#daemon-mode) rather than triggering periodic executions, you can configure it to start automatically on system boot using one of the options below.

### Cron

Using cron with `@reboot` is often the easiest and most compatible option, especially if you installed FlexGet in a `virtualenv`.

Open your user crontab:

```console
$ crontab -e
```

Add the following line (adapt `/path/to/flexget` to your environment, e.g., `/usr/local/bin/flexget` or `~/flexget/bin/flexget`):

```text
@reboot /path/to/flexget daemon start -d
```

### Systemd system unit (Ubuntu >=18.04, Arch Linux, Fedora, etc.)

To run FlexGet as a system-wide systemd service, create `/usr/lib/systemd/system/flexget.service`:

```console
$ sudo nano /usr/lib/systemd/system/flexget.service
```

```ini
[Unit]
Description=Flexget Daemon
After=network.target

[Service]
Type=simple
User=daemon
Group=daemon
UMask=000
WorkingDirectory=/etc/flexget
ExecStart=/usr/local/bin/flexget daemon start
ExecStop=/usr/local/bin/flexget daemon stop
ExecReload=/usr/local/bin/flexget daemon reload

[Install]
WantedBy=multi-user.target
```

The above assumes that a `daemon` user and group are available; modify as needed.

Next, create the directory to store FlexGet's configuration file, logs, and database:

```console
$ sudo mkdir /etc/flexget
$ sudo chown daemon:daemon /etc/flexget
```

You can now place your `config.yml` file in `/etc/flexget`.

Enable or disable FlexGet at boot:

```console
$ sudo systemctl enable flexget
$ sudo systemctl disable flexget
```

Read the systemd log:

```console
$ journalctl -u flexget
```

Control the daemon:

```console
$ systemctl status flexget
$ systemctl stop flexget
$ systemctl start flexget
```

### Systemd user unit (Ubuntu >=18.04, Arch Linux, Fedora, etc.)

To run FlexGet as a systemd user unit (see the [ArchWiki User Services guide](https://wiki.archlinux.org/index.php/Systemd/User#User_Services) for details), create `/usr/lib/systemd/user/flexget.service` or `~/.config/systemd/user/flexget.service`:

```ini
[Unit]
Description=FlexGet Daemon
After=network.target

[Service]
ExecStart=/usr/local/bin/flexget daemon start
ExecStop=/usr/local/bin/flexget daemon stop
ExecReload=/usr/local/bin/flexget daemon reload

[Install]
WantedBy=default.target
```

To allow users who are not logged in to run long-running services (spawning a user manager at boot and keeping it running after logout):

```console
$ sudo loginctl enable-linger <username>
```

Any user can enable or disable the service:

```console
$ systemctl --user enable flexget
$ systemctl --user disable flexget
```

Read the log:

```console
$ journalctl --user --user-unit flexget
```

Control the daemon:

```console
$ systemctl --user status flexget
$ systemctl --user stop flexget
$ systemctl --user start flexget
```

### Insserv script (Debian compatible)

This script allows the FlexGet daemon to automatically start on system boot. All of the following commands should be run as the `root` user.

First, create `/etc/default/flexget` with the following content:

```ini
# Configuration for /etc/init.d/flexget

# User to run flexget as.
# Daemon will not start if left empty.
FGUSER=""

# Full path to the flexget config.yml file to use.
# Defaults to FGUSER $HOME/.flexget/config.yml
CONFIG=""

# Path to the directory where flexget should log. Do not add trailing slash.
# Defaults to the FGUSER $HOME/.flexget directory
LOG=""

# Log verbosity
# Available options : none critical error warning info verbose debug trace
# Defaults to info
LEVEL=""
```

Note that `FGUSER` must be defined for the daemon to start. It can be set to your current user, or you can run FlexGet as its own dedicated user.

Then, create `/etc/init.d/flexget`:

```bash
#!/bin/bash

### BEGIN INIT INFO
# Provides:          flexget
# Required-Start:    $network $remote_fs
# Required-Stop:     $network $remote_fs
# Should-Start:
# Should-Stop:
# Default-Start:     2 3 4 5
# Default-Stop:      0 1 6
# Short-Description: Flexget
# Description:       FlexGet is a multipurpose automation tool
#                    for content like torrents, nzbs, podcasts,
#                    comics, series, movies, etc.
### END INIT INFO

# Author: Antoine Joubert, 19/01/2014

NAME="flexget"
DAEMON="/usr/local/bin/flexget"
SETTINGS="/etc/default/$NAME"

DESC="Flexget"
PIDFILE="/var/run/$NAME.pid"

set -e

. /lib/lsb/init-functions

unset FGUSER CONFIG LOG LEVEL

# Exit if flexget not installed
if [ ! -x "$DAEMON" ]; then
        log_action_msg "$DESC: Could not find flexget executable. Exiting."
        exit 2
fi

# Read configuration variables
if [ -r /etc/default/$NAME ]; then
        . /etc/default/$NAME
else
        log_action_msg "$DESC: /etc/default/$NAME not found. Exiting."
        exit 2
fi

# Exit if FGUSER has not been set in /etc/default/flexget
if [ -z $FGUSER ]; then
        log_action_msg "$DESC: FGUSER not set in /etc/default/$NAME. Exiting."
        exit 2
fi

# Function to verify if flexget is already running
run_check() {
        if [ -e $PIDFILE ]; then
               status_of_proc -p $PIDFILE $DAEMON $NAME > /dev/null && RETVAL=0 || RETVAL="$?"
        else
                RETVAL="2"
        fi
}

end_log() {
        if [ $RETVAL -eq 0 ]; then
                log_end_msg 0
                return 0
        else
                log_end_msg 1
                exit 1
        fi
}

# Function to define config file, log file and log level
conf_check() {
        if [ -z "$CONFIG" ]; then
                OPTIONS="$OPTIONS"
        else
                OPTIONS="-c $CONFIG"
        fi
        if [ -z "$LOG" ]; then
                OPTIONS="$OPTIONS"
        else
                OPTIONS="$OPTIONS -l $LOG/flexget.log"
                if [ ! -d "$LOG" ]; then
                        mkdir -p -m 750 $LOG
                        chown $FGUSER $LOG
                fi
        fi

        if [ -z $LEVEL ]; then
                OPTIONS="$OPTIONS"
        else
                OPTIONS="$OPTIONS -L $LEVEL"
        fi
}

start_flexget() {
        run_check
        if [ $RETVAL = 0 ]; then
                log_action_msg "$DESC: Already running with PID $(cat $PIDFILE). Aborting."
                exit 2
        else
                conf_check
                log_daemon_msg "$DESC: Starting the daemon."
                start-stop-daemon --start --background --quiet --pidfile $PIDFILE --make-pidfile --chuid $FGUSER \
                --user $FGUSER --exec $DAEMON -- $OPTIONS daemon start
                RETVAL=$?
                end_log
        fi
}

stop_flexget() {
        run_check
        if [ $RETVAL = 0 ]; then
                log_daemon_msg "$DESC: Stopping the daemon."
                start-stop-daemon --stop --quiet --chuid "$FGUSER" --pidfile "$PIDFILE" --retry 30
                RETVAL=$?
                [ -e "$PIDFILE" ] && rm -f "$PIDFILE"
                end_log
        else
                log_action_msg "$DESC: Not currently running. Aborting."
                exit 2
        fi
}

status_flexget() {
        run_check
        if [ $RETVAL = 0 ]; then
                log_action_msg "$DESC: Currently running with PID $(cat $PIDFILE)."
        else
                log_action_msg "$DESC: Not currently running."
        fi
        exit $RETVAL
}

case "$1" in
        start)
                start_flexget
        ;;
        stop)
                stop_flexget
        ;;
        restart)
                stop_flexget && sleep 2 && start_flexget
        ;;
        status)
                status_flexget
        ;;
        *)
                echo "Usage: $0 {start|stop|restart|status}"
esac

exit 0
```

Give execution permissions to the script:

```console
$ chmod +x /etc/init.d/flexget
```

Generate the necessary symlinks for the service to start on boot:

```console
$ insserv -d flexget
```

OR

```console
$ update-rc.d flexget defaults
```

Start, stop, or check if the daemon is running:

```console
$ /etc/init.d/flexget start
$ /etc/init.d/flexget stop
$ /etc/init.d/flexget status
```

OR

```console
$ service flexget start
$ service flexget stop
$ service flexget status
```

### Upstart script (Ubuntu <=16.04)

Create `/etc/init/flexget.conf`:

```console
$ sudo nano /etc/init/flexget.conf
```

```bash
# Flexget daemon autostart

description "Flexget daemon"
author "Kempe / Shrike"

start on (filesystem and networking) or runlevel [2345]
stop on runlevel [016]

respawn
respawn limit 5 30

# Will not respawn if flexget daemon is stopped or killed/terminated
normal exit 0 TERM

env user=<YOURUSERNAME>
# to find your local run the locale command an example local would be en_US.utf8
env LANG=<YOUR UTF-8 LOCALE>
#log levels none, critical,error, warning, info, verbose, debug, trace
env loglvl=info

exec start-stop-daemon -S --chuid $user --user $user --exec /usr/local/bin/flexget -- --loglevel $loglvl daemon start
```

Read the log:

```console
$ sudo tail -f /var/log/upstart/flexget.log
```

Control the daemon:

```console
$ sudo status flexget
$ sudo stop flexget
$ sudo start flexget
```
