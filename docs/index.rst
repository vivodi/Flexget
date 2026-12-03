:html_theme.sidebar_secondary.remove:

.. container:: fg-hero sd-text-center sd-mb-5

   .. image:: _static/logo.svg
      :alt: FlexGet
      :align: center
      :width: 280px
      :class: sd-mb-3 dark-light fg-logo

   .. rubric:: Multipurpose automation for all of your media
      :class: sd-fs-2 sd-font-weight-bold fg-hero-title sd-mb-2

   .. container:: sd-fs-5 sd-text-muted sd-mb-3 fg-hero-subtitle

      Automate downloads, filtering, and organization with clean YAML workflows.

   .. container:: sd-mb-4 fg-badges

      :bdg-muted-line:`Torrents`
      :bdg-muted-line:`NZBs`
      :bdg-muted-line:`TV & Movies`
      :bdg-muted-line:`Podcasts`
      :bdg-muted-line:`Comics`
      :bdg-muted-line:`RSS / HTML / CSV`

   .. container:: fg-hero-actions sd-mt-3

      .. button-ref:: guide/installation/index
         :color: primary
         :shadow:
         :class: sd-fs-5 sd-px-4 sd-py-2 fg-btn-primary

         :octicon:`download;1.1em` Get Started

      .. button-ref:: cookbook/index
         :color: secondary
         :outline:
         :class: sd-fs-5 sd-px-4 sd-py-2 fg-btn-secondary

         :octicon:`book;1.1em` Explore the Cookbook

.. grid:: 1 2 4 4
   :gutter: 3
   :class-container: sd-my-4

   .. grid-item-card:: :octicon:`upload;1.2em;sd-text-primary` Upgrading
      :link: guide/upgrading/upgrade-actions
      :link-type: doc
      :shadow: sm
      :class-card: fg-card fg-card-clickable

      Check required config changes before upgrading.

   .. grid-item-card:: :octicon:`comment-discussion;1.2em;sd-text-primary` Live Chat
      :link: support
      :link-type: doc
      :shadow: sm
      :class-card: fg-card fg-card-clickable

      Join the community via your preferred chat client.

   .. grid-item-card:: :octicon:`question;1.2em;sd-text-primary` Forums & Help
      :link: https://github.com/flexget/flexget/discussions
      :shadow: sm
      :class-card: fg-card fg-card-clickable

      Ask questions and share configs on GitHub Discussions.

   .. grid-item-card:: :octicon:`bug;1.2em;sd-text-danger` Bug Reports
      :link: https://github.com/flexget/flexget/issues
      :shadow: sm
      :class-card: fg-card fg-card-clickable

      Found an issue? Report it directly on GitHub.

----

Features
========

.. grid:: 1 2 3 3
   :gutter: 3
   :class-container: sd-mt-4 sd-mb-3

   .. grid-item-card::
      :shadow: sm
      :class-card: fg-card fg-feature-card

      .. container:: fg-icon-badge fg-icon-orange

         :material-twotone:`extension;1.8em`

      **Extensible Plugins**

      Rich :doc:`plugins ecosystem <plugins/index>` to add features, transform data,
      and work with sites that don't provide useful feeds.

   .. grid-item-card::
      :shadow: sm
      :class-card: fg-card fg-feature-card

      .. container:: fg-icon-badge fg-icon-blue

         :material-twotone:`device_hub;1.8em`

      **Client Integration**

      Directly integrates with `Deluge <http://deluge-torrent.org/>`_,
      `Transmission <http://www.transmissionbt.com/>`_,
      `uTorrent <http://www.utorrent.com/>`_,
      `rTorrent <https://rakshasa.github.io/rtorrent/>`_,
      `SABnzbd <https://sabnzbd.org>`_, and more.

   .. grid-item-card::
      :shadow: sm
      :class-card: fg-card fg-feature-card

      .. container:: fg-icon-badge fg-icon-green

         :material-twotone:`sync;1.8em`

      **Site & Tracker Sync**

      Manage and track your series and movies directly from
      `trakt.tv <http://trakt.tv/>`_, `thetvdb.com <http://thetvdb.com/>`_,
      or `imdb.com <http://imdb.com/>`_.

   .. grid-item-card::
      :shadow: sm
      :class-card: fg-card fg-feature-card

      .. container:: fg-icon-badge fg-icon-purple

         :material-twotone:`schedule;1.8em`

      **Daemon & Scheduling**

      Run FlexGet in :ref:`daemon mode <daemon mode>` and handle
      :doc:`scheduling <plugins/scheduler>` directly inside your config.

   .. grid-item-card::
      :shadow: sm
      :class-card: fg-card fg-feature-card

      .. container:: fg-icon-badge fg-icon-pink

         :material-twotone:`video_library;1.8em`

      **Smart Media Handling**

      Full series and movie support with :doc:`automatic scheduling <plugins/scheduler>`,
      searching, quality filtering, downloading, and sorting.

   .. grid-item-card::
      :shadow: sm
      :class-card: fg-card fg-feature-card

      .. container:: fg-icon-badge fg-icon-teal

         :material-twotone:`dashboard;1.8em`

      **Web Interface**

      A modern :doc:`web interface <guide/web-ui/index>` is actively being developed
      to help manage configurations, tasks, and settings visually.

.. grid:: 1 1 1 1
   :gutter: 3
   :class-container: sd-mb-5

   .. grid-item-card:: :material-twotone:`auto_awesome;1.3em;sd-text-warning`  And much more...
      :shadow: sm
      :class-card: fg-card fg-banner-card

      Not built for any single client or purpose — FlexGet is a flexible pipeline engine
      that can automate almost any kind of content processing.

----

How Easy Is It to Use?
======================

.. grid:: 1 1 12 12
   :gutter: 4
   :class-container: sd-mt-3 sd-mb-5 sd-align-items-center

   .. grid-item::
      :columns: 12 12 5 5

      Easy configuration was a top priority from day one. If you've ever used a
      command-line tool, you're already more than qualified.

      FlexGet uses `YAML <https://en.wikipedia.org/wiki/YAML>`_ for configuration.
      New to YAML? Don't worry — FlexGet ships with a built-in validator that
      pinpoints mistakes and guides you through fixing them.

      * :octicon:`check-circle;1.1em;sd-text-success` Minimal boilerplate to get started
      * :octicon:`check-circle;1.1em;sd-text-success` Strict schema validation with clear errors
      * :octicon:`check-circle;1.1em;sd-text-success` Experimental :doc:`Web UI <guide/web-ui/index>` in progress

   .. grid-item::
      :columns: 12 12 7 7

      .. card:: Complete Working Examples
         :shadow: sm
         :class-card: fg-card fg-code-card

         .. tab-set::

            .. tab-item:: TV Series

               .. code-block:: yaml

                  tasks:
                    tv_shows:
                      rss: http://example.com/torrents.xml
                      series:
                        - Pioneer One
                        - Some Series
                      download: ~/series

               Downloads new episodes of ``Pioneer One`` and ``Some Series`` to
               ``~/series`` using the :doc:`series <plugins/series/index>` plugin.

            .. tab-item:: Daemon Schedule

               .. code-block:: yaml

                  schedules:
                    - tasks: [tv_shows]
                      interval:
                        minutes: 30

               Runs your tasks automatically every 30 minutes via the built-in
               :doc:`scheduler <plugins/scheduler>`.

----

Get Involved!
=============

.. grid:: 1 1 3 3
   :gutter: 3
   :class-container: sd-mt-3 sd-mb-4

   .. grid-item-card:: :octicon:`code;1.2em;sd-text-primary` Developers Wanted
      :link: support
      :link-type: doc
      :shadow: sm
      :class-card: fg-card fg-card-clickable

      We're seeking Python and TypeScript/React developers for the
      web interface and core plugins. Jump into chat to say hi!

   .. grid-item-card:: :octicon:`pencil;1.2em;sd-text-info` Improve Docs
      :link: dev/write-docs
      :link-type: doc
      :shadow: sm
      :class-card: fg-card

      This documentation site is community-driven. Spot an outdated page or a
      missing example? Contributions and PRs are always welcome!

   .. grid-item-card:: :octicon:`heart;1.2em;sd-text-danger` Sponsor FlexGet
      :link: https://github.com/sponsors/gazpachoking/
      :shadow: sm
      :class-card: fg-card fg-card-clickable fg-donate-card

      FlexGet is a community effort. If you'd like to help cover hosting and
      infrastructure costs, you can support us via GitHub Sponsors.

.. toctree::
   :maxdepth: 2
   :hidden:

   guide/index
   plugins/index
   CLI <cli/index>
   cookbook/index
   dev/index
   API <api/flexget>
   changelog
   support
