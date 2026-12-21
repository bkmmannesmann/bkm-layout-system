#!/usr/bin/env python3
"""Baut eine Leistungsverzeichnis-Position (Ausschreibungstext) im BKM-Layout.

    python3 produktnachweise/leistungsverzeichnis/build.py P-001-203_bkm-hp-f-pro

Ergebnis im Produktordner (Dateistamm aus content.json, Felder file_stem und doc_name):
    <file_stem>_<doc_name>.pdf          Fassung zur Weitergabe
    <file_stem>_<doc_name>_intern.pdf   mit internem Prüfteil
Ausfüllfelder in eckigen Klammern ([Nr.], [m²] …) werden grau hinterlegt.
"""
import argparse
import json
import re
from pathlib import Path

from jinja2 import Environment, FileSystemLoader
from markupsafe import Markup
from weasyprint import HTML

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def regex_fields(text):
    return Markup(re.sub(r"\[([^\]]+)\]", r'<span class="field">[\1]</span>', str(text)))


def render(env, data, out_pdf):
    html = env.get_template("template.html.j2").render(**data)
    tmp = HERE / "_build.html"
    tmp.write_text(html, encoding="utf-8")
    HTML(filename=str(tmp), base_url=str(HERE)).write_pdf(str(out_pdf))
    tmp.unlink()
    print(f"{out_pdf.relative_to(ROOT)} geschrieben")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("ordner")
    args = ap.parse_args()

    folder = HERE / args.ordner
    data = json.loads((folder / "content.json").read_text(encoding="utf-8"))
    data["root"] = "../.."
    name = f"{data['file_stem']}_{data['doc_name']}"
    env = Environment(loader=FileSystemLoader(HERE), autoescape=True)
    env.filters["regex_fields"] = regex_fields

    render(env, data, folder / f"{name}_intern.pdf")
    render(env, {**data, "review": []}, folder / f"{name}.pdf")


if __name__ == "__main__":
    main()
