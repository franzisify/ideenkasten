#!/usr/bin/env python3
"""vorlage-sync.py – überträgt die verwalteten Vorlage-Dateien in Projekt-Repos.

  scripts/vorlage-sync.py --alle [--trocken] [--commit]
  scripts/vorlage-sync.py PFAD [PFAD ...] [--trocken] [--commit]

--alle     alle Repos neben dem Ideenkasten (Default: Elternordner, z. B. ~/Claude, oder
           $CLAUDE_REPOS), die eine .claude/vorlage/VERSION haben.
--trocken  nur anzeigen, was sich ändern würde.
--commit   im Projekt committen ("Vorlage X übernommen"); ohne Flag bleibt es uncommitted.

Welche Pfade verwaltet sind, steht in vorlage/verwaltet.txt.
"""
import filecmp
import os
import shutil
import subprocess
import sys
from pathlib import Path

KASTEN = Path(__file__).resolve().parent.parent
QUELLE = KASTEN / "vorlage" / "projekt"


def verwaltete_dateien():
    eintraege = [z.strip() for z in (KASTEN / "vorlage" / "verwaltet.txt").read_text(encoding="utf-8").splitlines()
                 if z.strip() and not z.startswith("#")]
    dateien, spiegel = set(), []
    for e in eintraege:
        p = QUELLE / e
        if e.endswith("/"):
            spiegel.append(e.rstrip("/"))
            dateien |= {f.relative_to(QUELLE).as_posix() for f in p.rglob("*")
                        if f.is_file() and "__pycache__" not in f.parts}
        elif p.is_file():
            dateien.add(e)
    return sorted(dateien), spiegel


def version(pfad):
    v = pfad / ".claude" / "vorlage" / "VERSION"
    return v.read_text().strip() if v.exists() else "–"


def sync(projekt: Path, trocken: bool, commit: bool):
    dateien, spiegel = verwaltete_dateien()
    alt, neu = version(projekt), version(QUELLE)
    aenderungen = []
    for rel in dateien:
        q, z = QUELLE / rel, projekt / rel
        if not z.exists():
            aenderungen.append(("neu", rel))
        elif not filecmp.cmp(q, z, shallow=False):
            aenderungen.append(("geändert", rel))
        else:
            continue
        if not trocken:
            z.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(q, z)
    for s in spiegel:
        for z in (projekt / s).rglob("*") if (projekt / s).is_dir() else []:
            rel = z.relative_to(projekt).as_posix()
            if z.is_file() and "__pycache__" not in z.parts and rel not in dateien:
                aenderungen.append(("gelöscht", rel))
                if not trocken:
                    z.unlink()
    print(f"\n== {projekt.name}: Vorlage {alt} -> {neu}" + (" (trocken)" if trocken else ""))
    for art, rel in aenderungen:
        print(f"   {art:9} {rel}")
    if not aenderungen:
        print("   aktuell")
    elif commit and not trocken:
        subprocess.run(["git", "-C", str(projekt), "add", "-A", "--", *[rel for _, rel in aenderungen]],
                       check=True)
        subprocess.run(["git", "-C", str(projekt), "commit", "-q", "-m", f"Vorlage {neu} übernommen"], check=True)
        print("   committet")


def main(args):
    trocken, commit = "--trocken" in args, "--commit" in args
    args = [a for a in args if a not in ("--trocken", "--commit")]
    if args == ["--alle"]:
        basis = Path(os.environ.get("CLAUDE_REPOS", KASTEN.parent))
        projekte = sorted(p for p in basis.iterdir()
                          if p.is_dir() and p != KASTEN and (p / ".claude" / "vorlage" / "VERSION").exists())
    elif args:
        projekte = [Path(a).resolve() for a in args]
    else:
        print(__doc__)
        return 2
    if not projekte:
        print("Keine Projekte mit Vorlage gefunden.")
    for p in projekte:
        if not (p / ".git").exists():
            print(f"Übersprungen (kein Git-Repo): {p}")
            continue
        sync(p, trocken, commit)
    print("\nÄnderungen seit der letzten Übernahme: vorlage/CHANGELOG.md")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
