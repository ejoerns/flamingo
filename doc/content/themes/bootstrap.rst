is_template: False


Bootstrap
=========

Flamingo ships two plugins that add
`Bootstrap <https://getbootstrap.com/>`__ support:
``flamingo.plugins.Bootstrap3`` and ``flamingo.plugins.Bootstrap4``.
They contain no plugin code and bring only static files.

Additionally ``flamingo.plugins.rstBootstrap3`` adds reStructuredText
directives for Bootstrap components. Despite its name, its directives work
with Bootstrap 4 too, except for ``.. col::``, which uses the Bootstrap 3
grid classes.

The project template ``bootstrap4``, which is the default template of
``flamingo init``, comes with a Bootstrap 4 based theme and can be used as a
starting point.

.. code-block:: text

    $ flamingo init wobsite project_name="Wobsite"


Installation
------------

.. code-block:: python

    # settings.py

    PLUGINS = [
        'flamingo.plugins.Bootstrap4',
    ]

To use Bootstrap 3, use ``flamingo.plugins.Bootstrap3`` instead. Both plugins
bring their own copy of Bootstrap, so only one of them should be installed at
a time.


Static files
------------

The plugins add a theme path each, which places Bootstrap in the static
directory of your website. The version number is part of the path.

``flamingo.plugins.Bootstrap3`` (Bootstrap 3.4.1)

.. code-block:: text

    /static/bootstrap-3.4.1/css/    # bootstrap[.min].css,
                                    # bootstrap-theme[.min].css
    /static/bootstrap-3.4.1/js/     # bootstrap[.min].js, npm.js
    /static/bootstrap-3.4.1/fonts/  # glyphicons

``flamingo.plugins.Bootstrap4`` (Bootstrap 4.3.1)

.. code-block:: text

    /static/bootstrap-4.3.1/css/  # bootstrap[.min].css,
                                  # bootstrap-grid[.min].css,
                                  # bootstrap-reboot[.min].css
    /static/bootstrap-4.3.1/js/   # bootstrap[.min].js,
                                  # bootstrap.bundle[.min].js


Usage
-----

The static files have to be included by your theme. Bootstrap's JavaScript
depends on jQuery, which flamingo ships as well, using the plugin
``flamingo.plugins.jQuery3``.

.. code-block:: html

    <!-- theme/templates/base.html -->

    <link rel="stylesheet" href="/static/bootstrap-4.3.1/css/bootstrap.min.css">

    <script src="/static/jquery/jquery-3.4.1.min.js"></script>
    <script src="/static/bootstrap-4.3.1/js/bootstrap.min.js"></script>

The plugin ``flamingo.plugins.Menu`` ships menu templates for both Bootstrap
versions, which can be included in your templates.

.. code-block:: html

    <!-- theme/templates/base.html -->

    <ul class="navbar-nav mr-auto">
      {% include "menu/bootstrap4.html" %}
    </ul>


reStructuredText directives
---------------------------

``flamingo.plugins.rstBootstrap3`` adds directives for Bootstrap components.

.. code-block:: python

    # settings.py

    PLUGINS = [
        'flamingo.plugins.rstBootstrap3',
    ]


Grids
~~~~~

``.. row::`` and ``.. col::`` generate Bootstrap grids. The argument of
``.. col::`` consists of one of the aspects ``xs``, ``sm``, ``md`` or ``lg``,
and a column count between 1 and 12.

``.. row::`` takes the optional options ``margin-top`` and ``margin-bottom``,
which get rendered into the ``style`` attribute of the row.

.. code-block:: rst

    .. row::
        :margin-top: 1em

        .. col:: md-6

            Left half

        .. col:: md-6

            Right half

.. code-block:: html

    <div class="row" style="margin-top: 1em;">
      <div class="col-md-6">
        <p>Left half</p>
        <div class="clearfix"></div>
      </div>
      <div class="col-md-6">
        <p>Right half</p>
        <div class="clearfix"></div>
      </div>
    </div>


Containers
~~~~~~~~~~

``.. div::`` wraps its content in a plain ``div``, which gets closed by a
``clearfix``.

.. code-block:: rst

    .. div::

        Lorem ipsum

.. code-block:: html

    <div>
      <p>Lorem ipsum</p>
      <div class="clearfix"></div>
    </div>


Alerts
~~~~~~

``.. alert::`` generates a Bootstrap alert. Its argument is the alert type
and has to be one of ``success``, ``info``, ``warning`` or ``danger``.

.. code-block:: rst

    .. alert:: warning

        This page is work in progress

.. code-block:: html

    <div class="alert alert-warning" role="alert">
      <p>This page is work in progress</p>
    </div>


YouTube videos
~~~~~~~~~~~~~~

``.. youtube::`` embeds a YouTube video in a responsive container. Its
argument is the id of the video, not its URL.

.. code-block:: rst

    .. youtube:: dQw4w9WgXcQ

By default videos get embedded using YouTube's privacy enhanced mode, which
means ``youtube-nocookie.com`` gets used instead of ``youtube.com``. This can
be turned off for a single video using the option ``privacy-enhanced-mode``,
or for all videos using the setting below.

.. code-block:: rst

    .. youtube:: dQw4w9WgXcQ
        :privacy-enhanced-mode: false


Settings
--------

.. raw-setting::

    RSTBOOTSTRAP3_YOUTUBE_PRIVACY_ENHANCED_MODE = True

    When set to ``False``, videos embedded with ``.. youtube::`` get loaded
    from ``youtube.com`` instead of ``youtube-nocookie.com``.
