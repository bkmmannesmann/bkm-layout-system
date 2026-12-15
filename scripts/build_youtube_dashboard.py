#!/usr/bin/env python3
"""Bündelt das YouTube-Dashboard zu einer einzigen HTML-Datei.

dashboards/youtube/index.html lädt Schriften, Logo und daten.js über
relative Pfade aus dem Repository. Das reicht, solange die Datei im
Repository geöffnet wird. Zum Weitergeben per Mail oder Ablage braucht es
eine Datei, die alles mitbringt: Schriften und Logo als data:-URI, die
Daten eingebettet.

    python3 scripts/build_youtube_dashboard.py
    python3 scripts/build_youtube_dashboard.py --ausgabe pfad/datei.html

Die Ausgabe liegt standardmäßig unter dashboards/youtube/export/ und ist
in .gitignore eingetragen: Sie ist abgeleitet und enthält die
Markenschriften, die das Repository nicht verlassen sollen, ohne dass
die Lizenzfrage geklärt ist (siehe assets/fonts/README.md).
"""

from __future__ import annotations

import argparse
import base64
import re
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
ORDNER = WURZEL / "dashboards" / "youtube"
MIME = {".ttf": "font/ttf", ".svg": "image/svg+xml", ".woff2": "font/woff2"}


def data_uri(pfad: Path) -> str:
    if not pfad.exists():
        raise SystemExit(f"Datei fehlt: {pfad.relative_to(WURZEL)}")
    return f"data:{MIME[pfad.suffix]};base64,{base64.b64encode(pfad.read_bytes()).decode()}"


def buendeln(html: str) -> str:
    # Schriften und Logo: jeder relative Verweis auf ../../assets/
    def ersetze(treffer: re.Match) -> str:
        return treffer.group(1) + data_uri((ORDNER / treffer.group(2)).resolve()) + treffer.group(3)

    html, anzahl = re.subn(r'((?:url\(|src=)")(\.\./\.\./assets/[^"]+)(")', ersetze, html)
    if anzahl < 4:
        raise SystemExit(f"Nur {anzahl} Asset-Verweise gefunden, erwartet: 3 Schriften und das Logo.")

    daten = (ORDNER / "daten.js").read_text(encoding="utf-8")
    if "</script" in daten.lower():
        raise SystemExit("daten.js enthält '</script' und lässt sich nicht einbetten.")
    marke = '<script src="daten.js"></script>'
    if marke not in html:
        raise SystemExit("Verweis auf daten.js in index.html nicht gefunden.")
    return html.replace(marke, f"<script>\n{daten}\n</script>")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--ausgabe", type=Path, default=ORDNER / "export" / "youtube-dashboard.html")
    args = parser.parse_args()
    html = buendeln((ORDNER / "index.html").read_text(encoding="utf-8"))
    args.ausgabe.parent.mkdir(parents=True, exist_ok=True)
    args.ausgabe.write_text(html, encoding="utf-8")
    groesse = args.ausgabe.stat().st_size / 1024
    print(f"{args.ausgabe.relative_to(WURZEL) if args.ausgabe.is_relative_to(WURZEL) else args.ausgabe}: {groesse:,.0f} KB".replace(",", "."))
    return 0


if __name__ == "__main__":
    sys.exit(main())
