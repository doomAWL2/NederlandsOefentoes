"""
Oefentoets Nederlands (exe-versie).
Opent dezelfde webpagina (index.html) in een volledig-scherm venster.
Gebruikt het ingebouwde Windows-venster (WebView2), dus geen browser nodig.
"""
import os
import sys

import webview


def basismap():
    # bij een exe staan de bestanden tijdelijk in sys._MEIPASS
    return getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))


class Api:
    """Wordt door de webpagina aangeroepen om het venster te sluiten."""

    def __init__(self):
        self.venster = None

    def afsluiten(self):
        if self.venster is not None:
            self.venster.destroy()


def main():
    api = Api()
    pad = os.path.join(basismap(), "index.html")
    api.venster = webview.create_window(
        "Oefentoets Nederlands",
        pad,
        fullscreen=True,
        background_color="#120c2b",
        min_size=(800, 600),
        js_api=api,
    )
    webview.start()


if __name__ == "__main__":
    main()
