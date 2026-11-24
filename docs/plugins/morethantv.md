# Morethantv

:::{tip}
This plugin is part of [search](/plugins/index.md#search) plugin system
:::

This search plugin will get results from [https://www.morethantv.me/](https://www.morethantv.me/), also known as MTV.

## Configuration

Requires username and password. (your usual login credentials)

```yaml
morethantv:
  username: xxxxxxx
  password: xxxxxxx
  category: TV
  all_tags: yes #match no matter what tag the search results have
```

**Categories**

- HD Episode
- HD Movies
- HD Season
- SD Epiosde
- SD Movies
- SD Season

**Tags**

_action, adventure, animation, anime, art, asian, biography, celebrities, comedy, cooking, crime, cult, documentary, drama, educational, elclasico, family, fantasy, film.noir, filmromanesc, food, football, formula.e, formula1, gameshow, highlights, history, horror, investigation, lifestyle, liga1, ligabbva, ligue1, martial.arts, morethan.tv, motogp, musical, mystery, nba, news, other, performance, philosophy, politics, reality, romance, romanian.content, science, scifi, short, silent, sitcom, sketch, sports, talent, tennis, thriller, uefachampionsleague, uefaeuropaleague, ufc, war, western, wta_

Tags are what you'd expect from defining a typical genre that you wish to get entries from. Use case would likely be for more generic downloading and not targeting specific shows/movies.

Normally, you'd just want to use `all_tags: yes`

## Usage

Say you want to perform a search on mtv using your [input](/plugins/index.md#input) entries, and the entries are all TV shows. You can do that using the [`discover`](/plugins/discover) plugin.

```yaml
discover:
  what:
    - next_series_episodes: yes
  from:
    - morethantv:
        username: '{? mtv.username ?}'
        password: '{? mtv.password ?}'
        category:
          - HD Episode
        all_tags: yes
```

## Miscellaneous

Morethantv plugin includes extra information about torrents in the search result, letting you access them in your config.

- torrent_internal (boolean)
- torrent_fast_server (boolean)
- torrent_sticky (boolean)
- torrent_tags
