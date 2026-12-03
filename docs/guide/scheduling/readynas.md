# ReadyNAS (out-of-date)

Scheduling on Linux using crontab can be done in different ways. On a ReadyNAS device, you can configure a crontab file as follows:

```console
$ echo "*/30 * * * * /usr/local/bin/flexget" > /root/crontabfile
$ crontab /root/crontabfile
```
