def test_rstBootstrap3(flamingo_env):
    flamingo_env.settings.PLUGINS = ["flamingo.plugins.rstBootstrap3"]

    flamingo_env.write(
        "/content/test.rst",
        """


    .. div::

        .. alert:: info

            info

        .. youtube:: foo

    .. row::

        .. col:: md-6

            foo

        .. col:: md-6

            bar
    """,
    )

    flamingo_env.build()


def test_rstBootstrap3_youtube_privacy_enhanced_mode(flamingo_env):
    flamingo_env.settings.PLUGINS = ["flamingo.plugins.rstBootstrap3"]

    flamingo_env.write(
        "/content/test.rst",
        """


    .. youtube:: foo

    .. youtube:: bar
        :privacy-enhanced-mode: false
    """,
    )

    flamingo_env.build()

    output = flamingo_env.read("/output/test.html")

    assert "https://www.youtube-nocookie.com/embed/foo" in output
    assert "https://www.youtube.com/embed/bar" in output
