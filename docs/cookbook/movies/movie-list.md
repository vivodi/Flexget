# Fill movie_list from 3rd party input

This task will add movies from [trakt.tv](http://trakt.tv) watchlist to your [`movie_list`](/plugins/movie_list). This is not intended to download anything, just fill the FlexGet movie list from there. You will have to have another task to do the actual downloading with the [`list_match`](/plugins/list_match) to accept entries. You can remove [`trakt_list`](/plugins/trakt_list) plugin from this recipe if you do not want to use that particular site and use another eg. [`imdb_list`](/plugins/imdb_list), [`couchpotato_list`](/plugins/couchpotato_list).

```yaml
tasks:
  watchlist:
    priority: 1
    trakt_list:
      account: my_acc_name
      list: watchlist
      type: movies
    accept_all: yes
    seen: local # We don't want accepted movies on this feed to affect actual download feed
    list_add:
      - movie_list: watchlist # you can call this whatever you want
```

**NOTE:** Make sure you don't have download/deluge/transmission plugin in this task, (or in a global template,) you aren't actually downloading anything here.

## Plugins used

| Plugin                              | Reason                                                         |
| ----------------------------------- | -------------------------------------------------------------- |
| [`priority`](/plugins/priority)     | Run the task early, before other tasks that may do downloading |
| [`trakt_list`](/plugins/trakt_list) | Watch list source                                              |
| [`accept_all`](/plugins/accept_all) | We want to add all items to the queue                          |
| [`list_add`](/plugins/list_add)     | Add accepted entries to specified list                         |
