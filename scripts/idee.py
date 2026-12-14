#!/usr/bin/env python3
"""idee.py – Zettel im Ideenkasten verwalten.

  scripts/idee.py neu "Titel" [--tags a,b]   neuer Zettel (reife: keim)
  scripts/idee.py liste [--reife R] [--tag T] kompakte Übersicht
  scripts/idee.py reife ID STUFE             keim | wächst | reif | ausgelagert | ruht
  scripts/idee.py links ID                   ausgehende Links und Rückverweise

ID = Zeitstempel oder ein eindeutiger Teil des Dateinamens. Nach neu/reife wird
ideen/INDEX.md neu erzeugt. Nur Python-Standardbibliothek.
"""
import datetime
import re
import subprocess
import sys
from pathlib import Path

KASTEN = Path(__file__).resolve().parent.parent
VERZ = KASTEN / "ideen"
STUFEN = ["keim", "wächst", "reif", "ausgelagert", "ruht"]

VORLAGE = """---
id: {id}
titel: {titel}
reife: keim
tags: {tags}
erstellt: {datum}
---
# {titel}

## Kern
<!-- 1–3 Sätze: Worum geht es? -->

## Gedanken

## Offene Fragen

## Verbindungen
<!-- Links zu anderen Zetteln: [Titel](202612141530-slug.md) – mit einem Wort, warum verwandt. -->
"""


def fm(p):
    text = p.read_text(encoding="utf-8")
    d = {}
    for z in text[4:text.find("\n---", 4)].splitlines():
        if ":" in z:
            k, v = z.split(":", 1)
            d[k.strip()] = v.strip()
    return d, text


def zettel():
    return sorted(p for p in VERZ.glob("*.md") if p.name != "INDEX.md")


def finde(q):
    treffer = [p for p in zettel() if q.casefold() in p.name.casefold()]
    if len(treffer) != 1:
        sys.exit(f"{'Kein' if not treffer else 'Mehrdeutiger'} Zettel für '{q}': {[p.name for p in treffer]}")
    return treffer[0]


def index():
    subprocess.run([sys.executable, str(KASTEN / "scripts" / "index.py"), "ideen"], cwd=KASTEN, check=True,
                   stdout=subprocess.DEVNULL)


def main(a):
    if not a:
        print(__doc__); return 2
    cmd, a = a[0], a[1:]
    if cmd == "neu" and a:
        tags = a[a.index("--tags") + 1] if "--tags" in a else ""
        titel = " ".join(x for i, x in enumerate(a) if x != "--tags" and (i == 0 or a[i - 1] != "--tags"))
        jetzt = datetime.datetime.now()
        zid = jetzt.strftime("%Y%m%d%H%M")
        slug = re.sub(r"[^a-z0-9äöüß]+", "-", titel.lower()).strip("-")[:40]
        VERZ.mkdir(exist_ok=True)
        p = VERZ / f"{zid}-{slug}.md"
        tag_liste = "[" + ", ".join(t.strip() for t in tags.split(",") if t.strip()) + "]"
        p.write_text(VORLAGE.format(id=zid, titel=titel, tags=tag_liste, datum=jetzt.date().isoformat()),
                     encoding="utf-8")
        index()
        print(p.relative_to(KASTEN))
    elif cmd == "liste":
        r = a[a.index("--reife") + 1] if "--reife" in a else None
        t = a[a.index("--tag") + 1] if "--tag" in a else None
        for p in zettel():
            d, _ = fm(p)
            if (r and d.get("reife") != r) or (t and t not in d.get("tags", "")):
                continue
            print(f"{d.get('id', '?'):12} {d.get('reife', '?'):11} {d.get('titel', '')}  {d.get('tags', '')}")
    elif cmd == "reife" and len(a) == 2:
        if a[1] not in STUFEN:
            sys.exit(f"Stufe muss eine von {STUFEN} sein.")
        p = finde(a[0])
        _, text = fm(p)
        p.write_text(re.sub(r"^reife: .*$", f"reife: {a[1]}", text, count=1, flags=re.M), encoding="utf-8")
        index()
        print(f"{p.name}: reife -> {a[1]}")
    elif cmd == "links" and a:
        p = finde(a[0])
        _, text = fm(p)
        print("Ausgehend:")
        for ziel in sorted(set(re.findall(r"\]\(([^)#]+\.md)", re.sub(r"<!--.*?-->", "", text, flags=re.S)))):
            print(f"  -> {ziel}")
        print("Rückverweise:")
        for q in zettel():
            if q != p and p.name in q.read_text(encoding="utf-8"):
                print(f"  <- {q.name}")
    else:
        print(__doc__); return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
