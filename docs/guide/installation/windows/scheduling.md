# Scheduling

## Configure

Follow the [configuration tutorial](/guide/configuration/index) and make a basic configuration file as a starting point.

### Windows-specific tips

You can place the configuration file anywhere you like. One good place is `C:\Documents and Settings\<your user>\flexget\config.yml` as this location is automatically checked regardless where you execute `flexget` command. Another logical choice would be `c:\program files\flexget\config.yml`.

If you opt later you'll need to specify the configuration file explicitly with `flexget -c <config>` if you run FlexGet from anywhere else than this directory. This applies also if you use different name than `config.yml`.

## Scheduling

Now, let's get FlexGet to run once per hour!

Open _Scheduling Tasks_ from windows _Control panel_.

**1.** Create new Task

![Screenshot of how to schedule tasks](images/scheduling-1.png)

**2.** Open the newly created task

![Screenshot of how to schedule tasks](images/scheduling-2.png)

**3.** Command to execute. If you stored `config.yml` under `Documents and Settings\<user profile>\flexget\` then the `Start in` is not necessary. \\
**NOTE:**

- If you would like to avoid the cmd window popup, you can use the `flexget-headless` executable instead of plain `flexget`.
- If you have not added the python scripts folder to your PATH environment variable, you should use the full path to flexget in this step. i.e. `C:\Python26\Scripts\flexget-headless.exe --cron execute` for python 2.6

![Screenshot of how to schedule tasks](images/scheduling-3.png)

**4.** Go into _Schedule_ tab. And press _Advanced_ button.

![Screenshot of how to schedule tasks](images/scheduling-4.png)

**5.** Enter scheduling values.

![Screenshot of how to schedule tasks](images/scheduling-5.png)
