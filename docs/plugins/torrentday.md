# Torrentday

:::{tip}
This plugin is part of [search](/plugins/index.md#search) plugin system
:::

This search plugin will get results from [https://torrentday.com](https://torrentday.com)

## Configuration

Configuration requires the 3 cookies from an active login session. You also need rss_key (found in your TD account preferences page).

```yaml
torrentday:
  uid: xxxxxxxx (required) NOT YOUR LOGIN. find this in your browser's cookies
  passkey: xxxx (required) NOT YOUR PASSWORD. see previous
  cfduid: xxxxx (required) AGAIN IN THE COOKIES
  rss_key: xxxx (required) get this from your profile page
  category: xxx
```

category, Can be _one_ of the following:

- _for movies:_ mov480p, movHD, movBD, movDVD, movMP4, movNonEnglish, movPACKS, movSDx264, movX265, movXVID
- _for tv:_ tv480p, tvBRD, tvDVD, tvDVDrip, tvMOBILE, tvPACKS, tvSDx264, tvHDx264, tvX265, tvXVID

You can also specify the category number directly from Torrentday if it is not listed above. Excluding category will search all.

## How to get your cookies

### chrome

- Go to Torrent Day > Login if you haven't already
- Right click then left click _Inspect Elements_ (or hit _Ctrl+Shift+I_)
- Go to _Applications tab_ across the top, then _Cookies_ on the left
  - expand it if you have to and click on _https://www.torrentday.com_
- For each of the 3 cookies, right click on the value (redacted from the screenshot), copy
- Paste into your flexget config

![How to get Chrome cookies](https://i.imgur.com/BhpHzJf.png)

### FireFox

- Go to Torrent Day > Login if you haven't already
- Right click then left click _Inspect_ (or hit _Ctrl+Shift+I_)
- Go to _Storage tab_ across the top, then _Cookies_ on the left
  - expand it if you have to and click on _https://www.torrentday.com_
- For each of the 3 cookies, right click on the value (redacted from the screenshot), copy
- Paste into your flexget config

![How to get FireFox cookies](https://i.imgur.com/YhpEN8C.png)

### Reference

https://kb.iu.edu/d/ajfi
( Includes steps for Safari and IE )

## Example Config

```yaml
tasks:
  moviesTOdiscoverFROMtd:
    discover:
      what:
        - movie_list: moviesTOget
      from:
        - torrentday:
            uid: '123456'
            cfduid: 1234567890abcdef1234567890abcdef1234567890abcd
            passkey: 1234567890abcdef1234567890abcdef
            rss_key: 1234567890abcdef1234567890abcdef
            category: movHD
    list_match:
      from:
        - movie_list: moviesTOget
    list_remove:
      - movie_list: moviesTOget
```
