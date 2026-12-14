#!/usr/bin/env python3
"""abschnitt.py – nur einen Abschnitt einer Markdown-Datei lesen statt der ganzen Datei.

  scripts/abschnitt.py DATEI              Gliederung: Zeilennummer + Überschriften
  scripts/abschnitt.py DATEI "Teil"       Abschnitt, dessen Überschrift "Teil" enthält,
                                          bis zur nächsten Überschrift gleicher/höherer Ebene
"""
import sys
from pathlib import Path

from _md import ueberschriften, zum_repo_root


def main(args):
    if not args:
        print(__doc__); return 2
    d = Path(args[0])
    if not d.is_file():
        print(f"Datei nicht gefunden: {d}", file=sys.stderr); return 1
    zeilen = d.read_text(encoding="utf-8").splitlines()
    hs = list(ueberschriften(zeilen))
    if len(args) == 1:
        for i, lvl, t in hs:
            print(f"{i + 1:5}  {'#' * lvl} {t}")
        return 0
    q = args[1].casefold()
    for n, (i, lvl, t) in enumerate(hs):
        if q in t.casefold():
            ende = next((j for j, l2, _ in hs[n + 1:] if l2 <= lvl), len(zeilen))
            print("\n".join(zeilen[i:ende]).rstrip())
            return 0
    print(f"Abschnitt nicht gefunden: {args[1]}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    zum_repo_root()
    sys.exit(main(sys.argv[1:]))
