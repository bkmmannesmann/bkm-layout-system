#!/usr/bin/env python3
"""Baut einen Technischen Leistungsnachweis im BKM-Layout.

    python3 produktnachweise/technischer-leistungsnachweis/build.py 1220276-01_bkm-fs-aqua

Ergebnis im Produktordner (Dateistamm aus content.json, Feld file_stem):
    <file_stem>_Technischer-Leistungsnachweis.pdf                    Standard: Herausgeberzeile, ohne Unterschrift
    <file_stem>_Technischer-Leistungsnachweis_zur-Unterschrift.pdf   mit Unterschriftsfeld, nur auf Anforderung
    <file_stem>_Technischer-Leistungsnachweis_intern.pdf             mit internem Prüfteil
Übersetzung: --sprache tr liest content.tr.json und schreibt <file_stem>_<doc_file>_TR.pdf
"""
import argparse
import json
from pathlib import Path

from jinja2 import Environment, FileSystemLoader
from weasyprint import HTML

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
DOC = "Technischer-Leistungsnachweis"


def render(env, data, out_pdf):
    html = env.get_template("template.html.j2").render(**data)
    tmp = HERE / "_build.html"
    tmp.write_text(html, encoding="utf-8")
    HTML(filename=str(tmp), base_url=str(HERE)).write_pdf(str(out_pdf))
    tmp.unlink()
    print(f"{out_pdf.relative_to(ROOT)} – offene Marker: {html.count('class=\"marker\"')}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("ordner")
    ap.add_argument("--sprache", default="de", help="de (content.json) oder z. B. tr (content.tr.json)")
    args = ap.parse_args()

    folder = HERE / args.ordner
    src = "content.json" if args.sprache == "de" else f"content.{args.sprache}.json"
    data = json.loads((folder / src).read_text(encoding="utf-8"))
    data["root"] = "../.."
    stem = data["file_stem"]
    env = Environment(loader=FileSystemLoader(HERE), autoescape=True)
    doc = data.get("doc_file", DOC)
    clean = {**data, "review": []}
    if args.sprache != "de":
        lang = args.sprache.upper()
        render(env, {**clean, "unsigned": True}, folder / f"{stem}_{doc}_{lang}.pdf")
        render(env, clean, folder / f"{stem}_{doc}_{lang}_zur-Unterschrift.pdf")
        return

    render(env, data, folder / f"{stem}_{DOC}_intern.pdf")
    render(env, {**clean, "unsigned": True}, folder / f"{stem}_{DOC}.pdf")
    render(env, clean, folder / f"{stem}_{DOC}_zur-Unterschrift.pdf")


if __name__ == "__main__":
    main()
