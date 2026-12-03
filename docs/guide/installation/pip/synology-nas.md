# Synology NAS

There are a few different ways to go about running FlexGet on your NAS. They are listed below in order of preference.

:::{seealso}
Synology NAS supports running FlexGet via Docker. Go to the DSM Package Center to install the Docker package, then follow the [Installation via Docker](/guide/installation/docker) guide to set up and run the container.
:::

## Python package

This method uses the Python installation available from Entware-ng's opkg Package Center. This is a relatively easy process for anyone with basic CLI experience, but does require some maintenance and troubleshooting.

### Before We Begin

:::{note}
Supported Python versions: {{ py_versions }}
:::

The Python installation available in DSM’s Package Center provides Python 3.5.1, and as such, is not compatible with current releases of FlexGet. As a result, the current recommendation is to uninstall Python and Python 3 from the DSM Package Center, and to use Entware-NG’s opkg source instead.

While not technically required, there are a couple of highly useful application packages that will make your life easier if you are not a Linux expert. Config File Editor is a basic text editor for your Synology config files, and is extremely useful for maintaining configuration files. It can be used to edit your FlexGet configuration file, and is also great for editing your startup files for Entware services to begin running at boot.

NOTE: Config File Editor requires you to be logged in to the “admin” account to use it, which many users have disabled. You can follow the [instructions here](https://community.synology.com/enu/forum/17/post/56615?page=5&sort=oldest) to fix this issue if you want to use it with other accounts.

You will need to use `ssh` or `telnet` to access your server for this guide. To ensure `ssh/telnet` is enabled, go to the `Control Panel` on your Synology NAS, go to `Terminal & SNMP`, and check the box to enable the service you choose. SSH is recommended for security.

### Install Entware-ng

Go to the [Entware Github installation page](https://github.com/Entware/Entware-ng/wiki/Install-on-Synology-NAS) and follow the instructions to install Entware onto your system.

Please note that for Synology DSM 6.0 and greater, your startup script should be placed in Task Scheduler as a triggered task under the root user for best results, and run at boot. You can use Config File Editor to modify the `/etc/profile` file (DSM 6.0 and above) to add `/opt/bin` and `/opt/sbin` to the `PATH` variable for interactive login.

Reboot your NAS once Entware is installed.

### Install Required Dependencies

Now that we have Entware installed, we can use opkg commands to install Python, pip, setuptools, and gcc. These are required in order to install and use FlexGet on Synology.

```console
$ sudo su
$ opkg install python3
$ opkg install python3-dev
$ opkg install python3-pip
$ opkg install gcc
```

With your dependencies installed, we’re going to make a couple modifications to make things easier on us in the future. To begin, we’re going to link our python 3 installation to the main python folder. If you initially had python 2.X or a previous version of python, this will also eliminate FlexGet’s attempts at pulling from the wrong Python version and failing.

```console
$ rm /opt/bin/python
$ ln -s /opt/bin/python3 /opt/bin/python
```

Finally, we are going to upgrade pip from the outdated opkg release, and install setuptools to be able to install FlexGet.

```console
$ pip3 install -–upgrade pip
$ pip install setuptools
```

### Install FlexGet

Install using the following command:

```console
$ pip install flexget
```

NOTE: You will receive an error that FlexGet requires feedparser v.5.2.1, and that 6.0.0b1 is incompatible. Ignore this message as its quite the opposite since some lib2to3 requirements are either non-functional or missing in the Synology releases of Python. Without upgrading to the beta version of feedparser, you will get Syntax errors, and FlexGet will not run. You must, however install feedparser AFTER installing FlexGet, as the FlexGet installation will replace the feedparser installation.

### Verify installation

Run the following command, and FlexGet will display its version number:

```console
$ flexget -V
3.1.82
You are on the latest release.
```

### Configuration

Before you can run FlexGet you must [write a configuration file](/guide/configuration/index) and test that it works correctly. FlexGet stores a number of files in the same directory as its config file so make sure the user that will be executing FlexGet can write to the appropriate path. Where you choose to place the config file is up to you. By default, FlexGet will check the following locations:

```text
/volume1/homes/(username)
/usr/syno/synoman/webapi
/var/services/homes/(username)/.flexget
/var/services/homes/(username)/.config/flexget
```

You can use Config File Editor to create and write a configuration file by modifying the `Config File Editor` entry at the bottom of the dropdown list. Use the notation of `path/to/file.ext,dropdown name` to create your file. For example, if you want to use the home folder and have the dropdown list title it as `Flexget Config`, you would use:
`/volume1/homes/(username)/config.yml,FlexGet Config`

Once you have written your config file, you can check it using:

```console
$ flexget check
```

If you intend to use Transmission for FlexGet to send jobs to, you can use the SynoCommunity Transmission package without issue, or you can choose to install via pip. I recommend the former, as it is easier to manage.

As with Transmission, it is not recommended to run FlexGet as the root user.

### Important caveat

Be aware that with Synology, the contents of `/etc/init` and `/etc/profile` are reset to system defaults every time you install a major version OS update. So, if you choose to make any changes here (such as adding `. /opt/etc/profile` at the end of `/etc/profile` for OPKG) when you update from e.g. DSM 6.1 to DSM 6.2, your changes will get wiped out. For this reason it is important that you back them up so that you can easily replace them after updating. Minor version updates do not reset these files/folders.

## Synocommunity package

The [synocommunity](https://synocommunity.com/) repository includes a FlexGet package for DSM.

If you are less comfortable with the command line, you may find this method easier. It will be, however, be more difficult to maintain, and has the least amount of documentation to help with errors. You must also wait for the package maintainers to update the FlexGet package; with the above methods, updates to FlexGet may be installed as soon as they are released.

Follow the homepage instructions to add synocommunity to your NAS, and then install Python and FlexGet through the web interface. The config file is located at `/usr/local/flexget/var/config.yml` on DSM v6 and at `/var/packages/flexget/target/share/config.yml` on DSM v7 RC.
