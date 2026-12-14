#!/usr/bin/env python3
"""index.py – erzeugt Sprung-Indizes (INDEX.md) für Markdown-Verzeichnisse.

Nutzung:  scripts/index.py [VERZEICHNIS ...]      (Default: docs, falls vorhanden ideen)
          scripts/index.py --pruefen [VERZ ...]    (Exit 1, wenn ein INDEX.md veraltet ist)

Pro Datei: Titel (frontmatter `titel` oder erste H1), Status/Reife/Tags aus dem
Frontmatter und alle H2/H3 als Sprunglinks mit GitHub-kompatiblen Ankern.
Nur Python-Standardbibliothek.
"""
import re
import sys
from pathlib import Path

from _md import ueberschriften, zum_repo_root

KOPF = "<!-- Automatisch erzeugt von scripts/index.py – nicht von Hand bearbeiten. -->"


def frontmatter(text):
    if not text.startswith("---\n"):
        return {}, text
    ende = text.find("\n---", 4)
    if ende == -1:
        return {}, text
    daten = {}
    for zeile in text[4:ende].splitlines():
        if ":" in zeile:
            k, v = zeile.split(":", 1)
            daten[k.strip()] = v.strip()
    return daten, text[ende + 4:]


def anker(titel, gesehen):
    a = titel.strip().lower()
    a = re.sub(r"[`*_~]|\[|\]|\(.*?\)", "", a)
    a = re.sub(r"[^\w\- ]", "", a)
    a = a.replace(" ", "-")
    if a in gesehen:
        gesehen[a] += 1
        a = f"{a}-{gesehen[a]}"
    else:
        gesehen[a] = 0
    return a


def index_fuer(verz: Path):
    zeilen = [KOPF, "", f"# Index: {verz.name}", ""]
    dateien = sorted(p for p in verz.rglob("*.md") if p.name != "INDEX.md")
    if not dateien:
        zeilen.append("_Noch keine Einträge._")
    for datei in dateien:
        fm, body = frontmatter(datei.read_text(encoding="utf-8"))
        gesehen, titel, unter = {}, fm.get("titel"), []
        for _, lvl, text in ueberschriften(body.splitlines()):
            a = anker(text, gesehen)
            if lvl == 1 and not titel:
                titel = text
            elif lvl in (2, 3):
                unter.append(("  " * (lvl - 2)) + f"  - [{text}]({datei.relative_to(verz).as_posix()}#{a})")
        titel = titel or datei.stem
        meta = [f"{k}: {fm[k]}" for k in ("status", "reife", "tags") if fm.get(k)]
        meta_txt = f" _({'; '.join(meta)})_" if meta else ""
        zeilen.append(f"- [{titel}]({datei.relative_to(verz).as_posix()}){meta_txt}")
        zeilen.extend(unter)
    return "\n".join(zeilen) + "\n"


def main(argv):
    pruefen = "--pruefen" in argv
    argv = [a for a in argv if a != "--pruefen"]
    if argv:
        verz = [Path(a) for a in argv]
    else:
        verz = [Path(p) for p in ("docs", "ideen") if Path(p).is_dir()]
    veraltet = False
    for v in verz:
        ziel, neu = v / "INDEX.md", index_fuer(v)
        alt = ziel.read_text(encoding="utf-8") if ziel.exists() else ""
        if alt == neu:
            continue
        if pruefen:
            print(f"veraltet: {ziel}")
            veraltet = True
        else:
            ziel.write_text(neu, encoding="utf-8")
            print(f"aktualisiert: {ziel}")
    return 1 if veraltet else 0


if __name__ == "__main__":
    zum_repo_root()
    sys.exit(main(sys.argv[1:]))
