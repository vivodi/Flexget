# URL Rewrite

Read [how URL rewriting works](/guide/url-rewriters).

Allows manipulating download pages into proper download URLs. If information required to generate the URL is not present, the site needs urlrewriting plugin.

**Example**

```yaml
urlrewrite:
  sitename:
    regexp: 'http://imaginary.org/tor/(?P<id>\d+)/(?P<name>.*)'
    format: 'http://imaginary.org/download/\g<id>/\g<name>'
```

This would rewrite URL

```text
http://imaginary.org/tor/1234/test.torrent
```

to:

```text
http://imaginary.org/download/1234/test.torrent
```

## Escaping

Few regexp characters absolutely need to be escaped with `\` (in context of urls). At least + and ? metacharacters.

**Example**

```text
http://example.com/?id=1234
```

should be

```text
http://example.com/\?id=(?P<id>\d+)
```
