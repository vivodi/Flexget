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

- Go to TD > Login if you haven't already
- Right click then left click _Inspect Elements_ (or hit _Ctrl+Shift+I_)
- Go to _Applications tab_ across the top, then _Cookies_ on the left
  - expand it if you have to and click on _td_
- For each of the 3 cookies, right click on the value (redacted from the screenshot), copy
- Paste into your flexget config

![How to get Chrome cookies](http://i68.tinypic.com/2qvqb1g.png)

### FireFox

- From the Tools menu, select _Preferences_
- Along the top, click the _Privacy_ tab
- Click _remove individual cookies_
- Search for _torrentday_
- copy the _Content_ for each of the 3 cookies (redacted from the screenshot)
- Paste into your flexget config

![How to get FireFox cookies](http://i63.tinypic.com/2e6cufr.png)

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
