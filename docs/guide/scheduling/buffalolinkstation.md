# Buffalo LinkStation (out-of-date)

## Cron job

If you want FlexGet to automatically run, for example every 45 minutes, you can include the following in your crontab:

```text
*/45 * * * * /opt/bin/python25 /opt/local/bin/flexget
```

If you are not sure how to work with `crontab`, here is a short walkthrough:

```console
$ crontab -e
<i> (for edit mode)
<enter new line from above>
<ESC>, <:>, <w>, <q>, <ENTER> (to save and close)
$ # so you basically would load edit the crontab file (crontab -e), hit i, insert the new line, hit ESC, :wq, done
```
