#!/usr/bin/env python3
"""Baut Leistungserklärung (DoP) und CE-Etikettvorlage im BKM-Layout.

    python3 produktnachweise/leistungserklaerung-dop/build.py 1220276-01_bkm-fs-aqua

Ergebnis im Produktordner (Dateistamm aus content.json, Feld file_stem):
    <file_stem>_Leistungserklaerung-DoP.pdf          Fassung zur Unterschrift
    <file_stem>_Leistungserklaerung-DoP_intern.pdf   mit internem Prüfteil
    <file_stem>_CE-Kennzeichnung.pdf                 Etikettvorlage, A5 quer
Solange offene Marker bestehen, tragen alle Dateien den Zusatz _ENTWURF.
"""
import argparse
import json
from pathlib import Path

from jinja2 import Environment, FileSystemLoader
from weasyprint import HTML

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def render(env, template, data, out_pdf):
    html = env.get_template(template).render(**data)
    tmp = HERE / "_build.html"
    tmp.write_text(html, encoding="utf-8")
    HTML(filename=str(tmp), base_url=str(HERE)).write_pdf(str(out_pdf))
    tmp.unlink()
    print(f"{out_pdf.relative_to(ROOT)} – offene Marker: {html.count('class=\"marker\"')}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("ordner")
    args = ap.parse_args()

    folder = HERE / args.ordner
    raw = (folder / "content.json").read_text(encoding="utf-8")
    data = json.loads(raw)
    data["root"] = "../.."
    draft = "_ENTWURF" if ("[ANGABE FEHLT" in raw or "[ZU PRÜFEN" in raw) else ""
    stem = data["file_stem"]
    env = Environment(loader=FileSystemLoader(HERE), autoescape=True)

    render(env, "template.html.j2", data, folder / f"{stem}_Leistungserklaerung-DoP_intern{draft}.pdf")
    render(env, "template.html.j2", {**data, "review": []}, folder / f"{stem}_Leistungserklaerung-DoP{draft}.pdf")
    render(env, "ce.html.j2", data, folder / f"{stem}_CE-Kennzeichnung{draft}.pdf")


if __name__ == "__main__":
    main()
