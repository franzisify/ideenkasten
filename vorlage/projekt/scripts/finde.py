#!/usr/bin/env python3
"""finde.py – tokensparsame Volltextsuche in Markdown-Wissen.

  scripts/finde.py BEGRIFF [PFAD ...] [--max N]
Default-Pfade: docs ideen tickets (soweit vorhanden). Groß/klein egal, Umlaute ok.
Mehrere Wörter in BEGRIFF = alle müssen in derselben Zeile vorkommen.
Ausgabe je Treffer: datei:zeile [Abschnitt] Auszug
"""
import sys
from pathlib import Path

from _md import ueberschriften, zum_repo_root


def main(args):
    if not args:
        print(__doc__); return 2
    mx = 40
    if "--max" in args:
        i = args.index("--max"); mx = int(args[i + 1]); del args[i:i + 2]
    woerter = args[0].casefold().split()
    pfade = [Path(p) for p in args[1:]] or [Path(p) for p in ("docs", "ideen", "tickets") if Path(p).is_dir()]
    treffer = []
    for basis in pfade:
        dateien = [basis] if basis.is_file() else sorted(basis.rglob("*.md"))
        for d in dateien:
            if d.name == "INDEX.md":
                continue
            zeilen = d.read_text(encoding="utf-8", errors="replace").splitlines()
            titel = {i: t for i, _, t in ueberschriften(zeilen)}
            h = ""
            for i, z in enumerate(zeilen):
                h = titel.get(i, h)
                if not z.lstrip().startswith("<!--") and all(w in z.casefold() for w in woerter):
                    t = z.strip()
                    treffer.append(f"{d.as_posix()}:{i + 1} [{h}] {t[:137] + '...' if len(t) > 140 else t}")
    if not treffer:
        print(f"Keine Treffer für: {args[0]}"); return 0
    print("\n".join(treffer[:mx]))
    if len(treffer) > mx:
        print(f"… {len(treffer) - mx} weitere Treffer (--max erhöhen oder Begriff schärfen)")
    return 0


if __name__ == "__main__":
    zum_repo_root()
    sys.exit(main(sys.argv[1:]))
