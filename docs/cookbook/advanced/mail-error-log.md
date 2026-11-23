# Mail errors in log file

This is a simple script that emails all `ERROR`, `WARNING`, and `CRITICAL` entries from FlexGet's log file.

## Prerequisites

- `logtail` — to track new lines added to the FlexGet log file.
- `bsd-mailx` — provides the `-E` option to skip sending an email when there is no content (GNU `mailutils` does not have an equivalent option).

## Setup

Save the following script as `~/bin/flexget_logwatch` and make it executable (`chmod +x ~/bin/flexget_logwatch`):

```bash
#!/bin/sh
/usr/sbin/logtail -f"$HOME/flexget/flexget.log" |
  grep -v INFO |
  grep -v VERBOSE |
  mail -E -s "FlexGet logwatch" example@example.com

```

Remember to replace `example@example.com` with your own email address. You can pass the `-t` option to `logtail` to test the script without advancing the read pointer.

Add the script to your crontab:

```text
@hourly ~/bin/flexget_logwatch
```

You will now receive an email every hour whenever new errors appear in FlexGet's log file.
