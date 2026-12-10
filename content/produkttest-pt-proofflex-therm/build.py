"""Setzt den Produkttest PT Proofflex Therm als PDF.

    python3 content/produkttest-pt-proofflex-therm/build.py

Icons: Phosphor Bold aus assets/icons/phosphor/bold, inline eingesetzt
(<!--icon:name--> im HTML), damit WeasyPrint die Inline-Füllung übernimmt.
"""
import re
from pathlib import Path

from weasyprint import HTML

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
ICONS = ROOT / "assets/icons/phosphor/bold"
OUT = ROOT / "output/produkttest-pt-proofflex-therm.pdf"


def icon(match):
    svg = (ICONS / f"{match.group(1)}.svg").read_text(encoding="utf-8")
    return re.sub(r"<\?xml[^>]*>", "", svg).strip()


html = (HERE / "bericht.html").read_text(encoding="utf-8")
html = re.sub(r"<!--icon:([a-z-]+)-->", icon, html)
OUT.parent.mkdir(exist_ok=True)
HTML(string=html, base_url=str(HERE) + "/").write_pdf(OUT, media_type="print")
print(OUT)
