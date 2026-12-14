#!/usr/bin/env python3
"""projekt-anlegen.py – legt aus einer Idee ein neues, PRIVATES Projekt-Repo an.

  scripts/projekt-anlegen.py NAME "Kurzbeschreibung" IDEE-DATEI [--ohne-github]

- Ziel: $CLAUDE_REPOS/NAME (Default: Elternordner des Ideenkastens, z. B. ~/Claude/NAME)
- kopiert vorlage/projekt/, füllt Platzhalter, erzeugt docs/INDEX.md, git init auf main
- legt per `gh repo create --private` das GitHub-Repo an und pusht (immer privat!)

Nur ausführen, wenn die Nutzerin ausdrücklich gesagt hat, dass die Idee ein Projekt wird.
"""
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

KASTEN = Path(__file__).resolve().parent.parent
QUELLE = KASTEN / "vorlage" / "projekt"
PLATZHALTER_DATEIEN = ["CLAUDE.md", "README.md", "docs/ueberblick.md"]


def lauf(*cmd, cwd):
    subprocess.run(cmd, cwd=cwd, check=True)


def main(args):
    ohne_gh = "--ohne-github" in args
    args = [a for a in args if a != "--ohne-github"]
    if len(args) != 3:
        print(__doc__)
        return 2
    name, beschreibung, idee = args
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", name):
        print("NAME bitte in kebab-case (a-z, 0-9, -).", file=sys.stderr)
        return 2
    idee_pfad = (KASTEN / idee) if not Path(idee).is_absolute() else Path(idee)
    if not idee_pfad.is_file():
        print(f"Idee nicht gefunden: {idee}", file=sys.stderr)
        return 1
    ziel = Path(os.environ.get("CLAUDE_REPOS", KASTEN.parent)) / name
    if ziel.exists():
        print(f"Existiert bereits: {ziel}", file=sys.stderr)
        return 1

    shutil.copytree(QUELLE, ziel, ignore=shutil.ignore_patterns("__pycache__"))
    werte = {"{{PROJEKT}}": name, "{{KURZBESCHREIBUNG}}": beschreibung,
             "{{IDEE_LINK}}": f"ideenkasten/{idee_pfad.relative_to(KASTEN).as_posix()}"}
    for rel in PLATZHALTER_DATEIEN:
        p = ziel / rel
        text = p.read_text(encoding="utf-8")
        for k, v in werte.items():
            text = text.replace(k, v)
        p.write_text(text, encoding="utf-8")

    version = (QUELLE / ".claude" / "vorlage" / "VERSION").read_text().strip()
    lauf("git", "init", "-q", "-b", "main", cwd=ziel)
    lauf(sys.executable, "scripts/index.py", "docs", cwd=ziel)
    lauf("git", "add", "-A", cwd=ziel)
    lauf("git", "commit", "-q", "-m", f"Projekt aus Ideenkasten angelegt (Vorlage {version})", cwd=ziel)
    print(f"Lokal angelegt: {ziel}")

    if ohne_gh:
        print("GitHub übersprungen (--ohne-github).")
    elif shutil.which("gh") is None:
        print("gh nicht gefunden – GitHub-Repo bitte privat anlegen und pushen.")
    else:
        lauf("gh", "repo", "create", name, "--private", "--source", ".", "--remote", "origin", "--push", cwd=ziel)
        print("Privates GitHub-Repo angelegt und gepusht.")
    print("Nächste Schritte: Idee auf 'ausgelagert' setzen, projekte.md ergänzen, Tickets/Doku im Projekt anlegen.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
