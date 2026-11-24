# Movie Search

```yaml
movies search:
  trakt_lookup: yes # can also use imdb_lookup or tmdb_lookup
  priority: 10 # run after the movie queue fill task
  discover:
    what:
      - movie_list: watchlist
    from:
      - piratebay: yes
    interval: 7 days
  torrent_alive: 10 # Will reject results with less than 10 seeds
  quality: dvdrip+ # Make sure no screeners or cams are downloaded
  list_match:
    from:
      - movie_list: watchlist
  transmission: yes # You could use another output plugin instead of this (deluge, download)
```

- Plugins used: [`movie_list`](/plugins/movie_list), [`trakt_lookup`](/plugins/trakt_lookup),[`transmission`](/plugins/transmission),[`accept_all`](/plugins/accept_all), [`movie_list`](/plugins/movie_list), [`list_match`](/plugins/list_match), [`seen`](/plugins/seen), [`torrent_alive`](/plugins/torrent_alive),[`priority`](/plugins/priority),[`discover`](/plugins/discover),[search plugin](/plugins/index.md#search) [piratebay](/plugins/piratebay).
