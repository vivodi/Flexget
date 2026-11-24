# Manage series and multiple feeds easily with a template

With [`template`](/plugins/template) plugin you can avoid having to duplicate configuration in multiple tasks. This can be adapted for movies, comics etc. easily. See [`template`](/plugins/template) documentation for more tips.

```yaml
templates:
  tv:
    download: ~/torrents/series/
    exists_series: ~/storage/series/
    series:
      - pioneer one
      - south park

tasks:
  some-feed:
    rss: http://example.com/feed.xml
    template: tv

  another-feed:
    rss: http://foobar.com/feed.xml
    template: tv
```

Uses plugins: [`template`](/plugins/template), [`rss`](/plugins/rss), [`series`](/plugins/series/index), [`exists_series`](/plugins/exists_series), [`download`](/plugins/download)

[Back to The Cookbook](/cookbook/index)
