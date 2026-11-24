# Filter RSS Feed to different folders

This setup will take a RSS Feed that you want to download everything from. For example, a RSS Feed of your torrent sites Bookmarks/Favorites/... and will filter TV shows, Movies, and other (everything else) into separate locations.

- Replace 'RSS Feed URL' with your Feeds URL
- Change the downloader plugin (used here deluge) to your downloaders plugin, and change the set sections accordingly (may not be possible for all downloaders)
- Change the folder locations from 'D:\...' to your setups.

```yaml
templates:
  book:
    rss:
      url: '<RSS Feed URL>'
      all_entries: no
    # Replace with your Downloader plugin
    deluge:
      path: 'D:\Downloading'
      queuetotop: yes
    accept_all: yes
    no_entries_ok: yes

tasks:
  book-tv:
    priority: 1
    # Set your download location and label according to downloader plugin
    set:
      movedone: 'D:\TV\{{ series_name }}'
      label: 'TV'
    exists_series: 'D:\TV\{{ series_name }}'
    metainfo_series: yes
    tvmaze_lookup: yes
    require_field:
      - tvmaze_series_name
    template: book

  book-movie:
    priority: 2
    # Set your download location and label according to downloader plugin
    set:
      main_file_only: yes
      keep_subs: yes
      hide_sparse_files: no
      movedone: 'D:\Movies'
      label: 'Movies'
    metainfo_movie: yes
    imdb_lookup: yes
    require_field:
      - imdb_name
    # For IMDB lookup issues failures
    if:
      - imdb_name == None: reject
    template: book

  book-other:
    priority: 3
    metainfo_series: yes
    imdb_lookup: yes
    tvmaze_lookup: yes
    if:
      - has_field('imdb_name'):
          # For IMDB lookup issues failures
          if:
            - imdb_name != None: reject
      - has_field('tvmaze_series_name'): reject
    # Set your download location and label according to downloader plugin
    set:
      movedone: 'D:\Other'
      label: 'Bookmarks'
    template: book
```

Uses plugins: [`template`](/plugins/template), [`priority`](/plugins/priority), [`rss`](/plugins/rss), [`deluge`](/plugins/deluge), [`no_entries_ok`](/plugins/no_entries_ok), [`set`](/plugins/set), [`exists_series`](/plugins/exists_series), [`tvmaze_lookup`](/plugins/tvmaze_lookup), [`imdb_lookup`](/plugins/imdb_lookup), [`accept_all`](/plugins/accept_all), [`metainfo_series`](/plugins/metainfo_series), [`require_field`](/plugins/require_field), [`if`](/plugins/if), [`metainfo_movie`](/plugins/metainfo_movie)

[Back to The Cookbook](/cookbook/index)
