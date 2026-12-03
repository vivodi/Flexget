# Synology NAS

On a Synology NAS, you can either start FlexGet in [daemon mode](/guide/scheduling/index.md#daemon-mode) automatically at boot using DSM's Task Scheduler, or schedule periodic executions via `cron`.

## Starting FlexGet at Boot (Daemon Mode)

Open `Control Panel` and navigate to `Task Manager` (or `Task Scheduler`). Click on `Settings` and check the box to `Save output results`. Select your `Server name` from the `Select` page, and click `OK`.

Click `Create -> Triggered Task -> User Defined Script`. `Name` the task whatever you like, select the `User profile` you want to execute FlexGet as (it is not recommended to run FlexGet as `root`), and set the `Event` to `Boot-up`. If you use `Task Manager` to launch Entware services, select that script as the `Pre-task`, and check `Enabled`.

Navigate to `Task Settings` on the top bar, and in the run command box enter the following (adjust `/opt/bin/flexget` if FlexGet is installed elsewhere):

```sh
#!/bin/sh
exec /opt/bin/flexget daemon start -d
```

Click `OK`. You can test your script by right-clicking it in the Task Manager window and selecting `Run`. With the script still selected, go to `Action -> View Result`. If the status is `Normal (0)`, you are all set. If not, check the `Standard output/error` field—in most cases, the issue is a misplaced or invalid config file.

## Edit crontab

FlexGet is meant to be executed the from a user's own crontab, **not** from /etc/crontab (root). Although this is possible it is highly discouraged.

See [http://forum.synology.com/enu/viewtopic.php?f=39&t=13473](http://forum.synology.com/enu/viewtopic.php?f=39&t=13473) for details of how to setup scheduling for users other than root.

Create a new user, crontab. As root, create a file named 'crontab' in crontab's home directory containing:

```text
@hourly crontab /path/to/flexget --cron
```

This will run FlexGet every hour. You may run it more frequently as well, but I wouldn't recommend going below 30 minutes since it will cause an unnecessary load on RSS feeds and pages you're subscribed to. Some feed providers even ban your IP if you request a feed too often.

To run more often you may use crontab like this:

```text
*/30 * * * * crontab /path/to/flexget --cron
```

Where 30 is the number of minutes between executions.

Add the crontab to /usr/syno/etc/rc.d/S04crond.sh as described in the link above.

To start or stop cron, use the commands:

```console
$ /usr/syno/etc.defaults/rc.d/S04crond.sh stop
$ /usr/syno/etc.defaults/rc.d/S04crond.sh start
```

Note that cron will need to be restarted after making changes to a crontab.
