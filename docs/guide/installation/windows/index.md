# Windows

:::{warning}
FlexGet is currently mostly command line based, although we have an experimental [Web UI](/guide/web-ui/v2) under development. Be aware that this is not "double click to install and a beautiful UI pops up". But it's not that hard either. [Help is available.](/guide/support)
:::

## Set up environment

### Install Python

Supported versions of Python: {{ py_versions }}

If you already have a compatible version of Python installed, you can continue to the next step.

Otherwise, install a compatible version of 3.x (see supported versions list above) from [python.org](http://python.org/download/).

(verify-python-is-in-your-path)=

### Verify Python is in your PATH

The Python installer should put the Python interpreter into your [PATH](http://en.wikipedia.org/wiki/Environment_variable#System_path_variables) environment variable. You can easily test this.

Run this program as an administrator: `Start Menu` &rarr; `Accessories` &rarr; `Command Prompt`. At the command prompt, copy and paste this command and press Enter:

```doscon
C:\>python -V
```

If anything happens other than displaying the version of Python that is installed, Python is not in your PATH.

If you used the installer from python.org, there should be an item on the Start Menu for Python. Right-clicking on it and choosing Properties will tell you where the actual program file is located (hint: if the directory contains "Start Menu", that's the Start Menu item and not the actual program). Generally it should be in a directory named `pythonXX` where `XX` is the version, like `27` for v2.7.

You should also add the `scripts` subdirectory of your Python folder to your PATH.

The directories will look something like a set of these, depending on your version of Windows and how Python was installed. It may also be different. The important thing is that you're adding the _full directory names_ for Python and the scripts folder to your PATH, not just the literal phrases `Python35` and `Scripts`.

```text
C:\Python35
C:\Python35\Scripts

C:\Users\<username>\AppData\Local\Programs\Python\Python35
C:\Users\<username>\AppData\Local\Programs\Python\Python35\Scripts
```

[ComputerHope](https://www.computerhope.com/issues/ch000549.htm) has a good article on how to change your PATH. Note that you want to _add_ to your path, _not replace it_, or other things on your system might stop working.

### Install/Upgrade pip

#### Install

Typically, Python comes with pip pre-installed. If not, you will need to install pip by following the instructions at [packaging.python.org](https://packaging.python.org/en/latest/tutorials/installing-packages/#ensure-you-can-run-pip-from-the-command-line).

#### Upgrade

Ensure `pip` is on a supported version. If not, open a command prompt and run this command:

```doscon
C:\>python -m pip install -U pip setuptools
```

This will upgrade `pip` and `setuptools` to the latest versions.

## Install FlexGet

:::{note}
If you do not have the Python scripts directory in your [PATH](http://en.wikipedia.org/wiki/Environment_variable#System_path_variables) you will
need to use the full path for commands
`pip` and `flexget`. Otherwise you will get a "command not found" error. Find instructions on the previous page for [modifying your PATH](#verify-python-is-in-your-path) to make your life easier!
:::

### Install

Run this program as an administrator: `Start Menu` &rarr; `Accessories` &rarr; `Command Prompt`.

Type this command in the command prompt:

```doscon
C:\>pip install flexget
```

This will install FlexGet and all of the additional components it requires.

### Verify installation

Run this command in the command prompt:

```doscon
C:\>flexget -V
```

This should output the installed version.

## Continue

```{toctree}
:maxdepth: 1
scheduling
```
