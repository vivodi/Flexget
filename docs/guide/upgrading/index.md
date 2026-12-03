# Upgrading

:::{tip}
Before upgrading, check if your config or anything else needs updated on the [upgrade actions](upgrade-actions) page.
:::

```{toctree}
:hidden:
upgrade-actions
```

## Check current version

Start by checking what version you currently have with command:

```console
$ flexget -V
```

Write your current version down somewhere.

## Backup database(s) (optional)

In case you wish to roll back to previous version you will need to make backup of your database since running new version will upgrade it and downgrade is not supported.

Each configuration file has corresponding database file, so for example config.yml will have db-config.sqlite

Copy this file to a backup file containing the version number you were last using, e.g. db-config.sqlite_1.1.59

## Upgrade

:::::{tab-set}

::::{tab-item} uv
If you are using cron and have short cron interval, comment FlexGet out from the cron. If you are running the daemon, you should [stop the daemon](/guide/scheduling/index.md#daemon-mode) until the upgrade is complete.

To update to the latest version of FlexGet, you can run:

```console
$ uv tool upgrade flexget
```

If you need to get a specific version, you can specify it:

```console
$ uv tool upgrade flexget==3.15.36
```

::::

::::{tab-item} Docker
Because your configuration and database live in `/config` on the host, you can safely recreate the container to update FlexGet.

If you are using `docker run`, pull the new image (or your pinned tag) and recreate the container:

```console
$ docker pull flexget/flexget
$ docker stop flexget
$ docker rm flexget
```

Then re-run your `docker run` command.

If you are using `docker compose`, update your pinned image tag in `compose.yaml` if set, then pull and recreate the container:

```console
$ docker compose pull
$ docker compose up -d
```

::::

::::{tab-item} pip
If you are using cron and have short cron interval, comment FlexGet out from the cron. If you are running the daemon, you should [stop the daemon](/guide/scheduling/index.md#daemon-mode) until the upgrade is complete.

:::{tip}
On some environments, pip might be available under name pip3.
:::

```console
$ pip install --upgrade flexget
```

:::{dropdown} Bash Script for automatically updating Flexget
:color: info
:icon: code
This bash script is for safely automating upgrading of flexget. It checks the config after upgrade and reverts to the previous version if the config check fails, this way flexget continues to run until the user can update the config and upgrade flexget manually

The below script is intended as an example, it is designed to be run on linux as root with cron daily or weekly. Customization for your own environment is recommended, please make sure to at least set the variables for FLEXGET_USER and CONFIG_PATH

Details: The script first checks if a new version of Flexget is available. If there is, the flexget service is stopped and the cron jobs for the flexget user are temporarliy disabled, the script waits for all instances of flexget to exit and kill the processes if they do not. It then automatically upgrades flexget with using pip. Once the upgrade is complete, the script finds all files named “config.yml” and runs “flexget check” for each file. If the check should fail for any of the files due to changes in the flexget code, flexget is uninstalled by pip and the version of flexget that was previously installed is installed again. Finally, the cron jobs are restored and the flexget service is started.

```bash
#!/bin/bash
FLEXGET_USER=flexget
CONFIG_PATH=/home/flexget/

FUPDATE=$(/usr/local/bin/flexget -V)
if (echo $FUPDATE | grep "You are on the") > /dev/null; then
    echo "Already on the latest version"
    exit
else
    echo Flexget Upgrade Available
    echo $FUPDATE
fi

CURVER=$(/usr/local/bin/flexget -V | sed -n '1p')
FAILED=0
echo Disabling Cron Jobs
sudo -u $FLEXGET_USER crontab -l > $CONFIG_PATH/cron_backup.txt
sudo -u $FLEXGET_USER crontab -r
echo Stopping Services
/usr/sbin/service flexget stop
sleep 10

PSCOUNT=$(ps -f -u $FLEXGET_USER --no-headers | grep -c flexget)
if [ $PSCOUNT -ne 0 ]; then
    sleep 10
    PSCOUNT=$(ps -f -u $FLEXGET_USER --no-headers | grep -c flexget)
fi
if [ $PSCOUNT -ne 0 ]; then
        sleep 10
        PSCOUNT=$(ps -f -u $FLEXGET_USER --no-headers | grep -c flexget)
fi
if [ $PSCOUNT -ne 0 ]; then
        sleep 10
    echo Sending PKill
        pkill -u $FLEXGET_USER
fi

# Install Flexget Upgrade
echo Installing Flexget Upgrade
/usr/local/bin/pip install --upgrade -q flexget
sleep 5

(find -L $CONFIG_PATH -name config.yml 2>/dev/null) |
while read filename
do
    config=${filename/$CONFIG_PATH/}
    echo Checking "***" ${config/\/config.yml/}
    sudo -u $FLEXGET_USER /usr/local/bin/flexget -c $filename check
    if [ $? -ne 0 ]; then
        FAILED=$((FAILED+1))
    fi
done

if [ $FAILED -ne 0 ]; then
    echo Flexget Check Failed on $FAILED Config Files
    echo Removing Flexget
    yes | /usr/local/bin/pip uninstall -q flexget
    sleep 5
    printf "\n"
    echo Installing Flexget Version $CURVER
    /usr/local/bin/pip install -q flexget==$CURVER
    sleep 5
else
    echo All Flexget Checks Passed
fi

echo Restore Cron Jobs
sudo -u $FLEXGET_USER crontab $CONFIG_PATH/cron_backup.txt
echo Starting Services
/usr/sbin/service flexget start
echo Complete
/usr/local/bin/flexget -V
```

:::

::::

:::::

## Verify

Check if your configuration file is still valid, there may have been some changes to the configuration format.

```console
$ flexget check
```

If your configuration doesn't pass check, have a look at [upgrade actions](/guide/upgrading/upgrade-actions) to see if there are any actions you must take.

The behavior of certain plugins may also have changed, so checking [upgrade actions](/guide/upgrading/upgrade-actions) even if your config passes check is advisable—for example, if you were running 3.1.2, follow all the steps listed above that version.

### Problems ?

If you encounter problems, there are ways to get [help](/support) !

If you receive errors about database upgrades please report them via an [issue](https://github.com/Flexget/Flexget/issues). If you do not care about the history for that plugin, you can reset the database for that plugin with `--reset-plugin PLUGINNAME` to get it working again.
