# Add Trackers

Adds the listed trackers to any torrents grabbed by the feed. Also works on magnet urls.

## Example

```yaml
add_trackers:
  - http://tracker1.com/announce
  - udp://tracker2.com/announce
```

TIP: You can use global [`template`](/plugins/template) in configuration to make this enabled on all feeds.
