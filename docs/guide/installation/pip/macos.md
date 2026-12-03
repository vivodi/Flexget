# macOS

macOS (previously called OS X) ships with a version of Python installed, but it is usually not the latest version, and installing additional packages against the system version is not recommended. If you don't already have a separate Python installation, the easiest and safest way is to install a separate copy of Python for use with FlexGet.

## Homebrew

On macOS 10.10 or higher, the easiest way to install Python, pip, and FlexGet is using [Homebrew](https://brew.sh/), also known as simply Brew. (This may work on prior versions of macOS, but Homebrew is not officially supported prior to 10.10.)

First, open Terminal and install the Xcode Command Line Tools using this command:

```console
$ xcode-select --install
```

Then install Homebrew using this command:

```console
$ /usr/bin/ruby -e "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/master/install)"
```

Once Homebrew has been installed, modify your PATH. Edit your `~/.profile` file:

```console
$ nano ~/.bash_profile
```

Add this at the bottom by using your arrow keys to navigate and pasting it on a new line.

```console
$ export PATH="/usr/local/bin:/usr/local/sbin:~/bin:$PATH"
```

Press Control+X which will prompt you to save (press Y then Enter) and exit.

Run this command so your shell reflects the changes you just made:

```console
$ source ~/.bash_profile
```

## Python and pip

Next you will need to install Python and pip. These versions of Python are currently supported: {{ py_versions }}

Homebrew will install the latest version of Python 3, and pip alongside it.

```console
$ # installs the latest version of Python 3.x
$ brew install python
```

Once Python is installed, you can test it by running this command:

```console
$ python -V
```

It should output either v3.7.5 or higher. If it's a lower version, you probably didn't update your `PATH` correctly and it's still using the system-installed version.

By installing Python using Brew, you also installed pip and setuptools. If you installed Python 3, replace the `pip` command going forward with `pip3`.

You should upgrade pip to the latest version, as well as setuptools:

```console
$ # upgrade pip and setuptools (Python 3.x)
$ pip3 install --upgrade pip
$ pip3 install --upgrade setuptools
```

## Install FlexGet

Finally, install FlexGet and its components (using `pip3` in place of `pip` if necessary):

```console
$ pip install --upgrade flexget
```

You can confirm FlexGet has been successfully installed by running the following command:

```console
$ flexget -V
```

This should output the version number of FlexGet.
