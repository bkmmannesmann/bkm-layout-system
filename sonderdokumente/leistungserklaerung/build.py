#!/usr/bin/env python3
"""Baut eine Leistungserklärung (DoP) im BKM-Layout.

    python3 sonderdokumente/leistungserklaerung/build.py fs-aqua
    python3 sonderdokumente/leistungserklaerung/build.py fs-aqua --ohne-pruefteil

Ergebnis: sonderdokumente/leistungserklaerung/<ordner>/<ordner>-leistungserklaerung.pdf
Dazu: <ordner>-ce-kennzeichnung.pdf (Etikettvorlage, A5 quer).
Mit --ohne-pruefteil entfällt der interne Prüfteil (Fassung zur Unterschrift).
"""
import argparse
import json
from pathlib import Path

from jinja2 import Environment, FileSystemLoader
from weasyprint import HTML

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("ordner")
    ap.add_argument("--ohne-pruefteil", action="store_true")
    args = ap.parse_args()

    src = HERE / args.ordner / "content.json"
    data = json.loads(src.read_text(encoding="utf-8"))
    if args.ohne_pruefteil:
        data["review"] = []
    data["root"] = "../.."

    env = Environment(loader=FileSystemLoader(HERE), autoescape=True)
    html = env.get_template("template.html.j2").render(**data)

    out_html = HERE / "_build.html"
    out_html.write_text(html, encoding="utf-8")
    suffix = "-unterschrift" if args.ohne_pruefteil else ""
    out_pdf = HERE / args.ordner / f"{args.ordner}-leistungserklaerung{suffix}.pdf"
    HTML(filename=str(out_html), base_url=str(HERE)).write_pdf(str(out_pdf))
    out_html.unlink()

    ce_html = HERE / "_build_ce.html"
    ce_html.write_text(env.get_template("ce.html.j2").render(**data), encoding="utf-8")
    ce_pdf = HERE / args.ordner / f"{args.ordner}-ce-kennzeichnung.pdf"
    HTML(filename=str(ce_html), base_url=str(HERE)).write_pdf(str(ce_pdf))
    ce_html.unlink()
    print(f"{ce_pdf.relative_to(ROOT)} geschrieben")

    offen = html.count('class="marker"')
    print(f"{out_pdf.relative_to(ROOT)} geschrieben – offene Marker: {offen}")


if __name__ == "__main__":
    main()
