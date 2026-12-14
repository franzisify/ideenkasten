#!/usr/bin/env python3
"""ticket.py – Tickets als Markdown-Dateien in tickets/ verwalten.

  scripts/ticket.py neu "Titel" [--kurz]        neues Ticket (Status: entwurf)
  scripts/ticket.py liste [--status S] [--offen] kompakte Übersicht
  scripts/ticket.py zeige ID [ABSCHNITT]        ganzes Ticket oder nur einen Abschnitt
  scripts/ticket.py pruefe ID [ZIELSTATUS]      prüft die Gates für den nächsten/angegebenen Status
  scripts/ticket.py status ID ZIEL [--nutzer-ok] [--grund "..."]   Status setzen (NUR der PO!)
  scripts/ticket.py typ ID kurz|standard        Ablauf-Typ ändern (nur vor in-dev)

ID darf abgekürzt werden: 7, T-7, T-007.
Nur Python-Standardbibliothek.
"""
import datetime
import re
import sys
from pathlib import Path

from _md import zum_repo_root

VERZ = Path("tickets")
STATUS = ["entwurf", "refinement", "ready", "in-dev", "in-qa", "doku", "abnahme", "done", "verworfen"]
UEBERGAENGE = {
    "entwurf": {"refinement", "verworfen"},
    "refinement": {"ready", "entwurf", "verworfen"},
    "ready": {"in-dev", "refinement", "verworfen"},
    "in-dev": {"in-qa", "doku", "refinement", "verworfen"},  # doku nur im Kurzweg
    "in-qa": {"doku", "in-dev"},
    "doku": {"abnahme"},
    "abnahme": {"done", "in-dev", "doku", "refinement"},
    "done": set(),
    "verworfen": set(),
}

VORLAGE = """---
id: {id}
titel: {titel}
status: entwurf
typ: {typ}
erstellt: {datum}
---
# {id}: {titel}

## Ziel
<!-- Warum? Welcher Nutzen? 1–3 Sätze. -->

## Akzeptanzkriterien
<!-- Je AC: "- [ ] AC1: Gegeben … wenn … dann …" – messbar, in Docker prüfbar. -->

## Nicht im Umfang

## Offene Fragen
<!-- Muss vor "ready" leer sein oder "keine" enthalten. -->

## Dev-Notizen
<!-- Dev: Was wurde geändert, wie testen, welcher Test deckt welches AC. -->

## QA-Bericht
<!-- QA (oder Dev-Selbstprüfung im Kurzweg): je AC bestanden/nicht bestanden + Beleg.
     Letzte Zeile: "Ergebnis: BESTANDEN" oder "Ergebnis: NICHT BESTANDEN". -->

## Doku
<!-- Doku-Agent: geänderte/neue Doku-Dateien. -->

## Verlauf
- {datum}: angelegt (entwurf)
"""


def heute():
    return datetime.date.today().isoformat()


def fehler(msg, code=1):
    print(msg, file=sys.stderr)
    sys.exit(code)


def finde(id_roh):
    m = re.search(r"(\d+)", id_roh)
    if not m:
        fehler(f"Ungültige ID: {id_roh}")
    nr = int(m.group(1))
    for p in VERZ.glob("T-*.md"):
        m2 = re.match(r"T-(\d+)", p.name)
        if m2 and int(m2.group(1)) == nr:
            return p
    fehler(f"Ticket nicht gefunden: {id_roh}")


def lies(p):
    text = p.read_text(encoding="utf-8")
    ende = text.find("\n---", 4)
    fm = {}
    for z in text[4:ende].splitlines():
        if ":" in z:
            k, v = z.split(":", 1)
            fm[k.strip()] = v.strip()
    return fm, text


def abschnitt(text, name):
    m = re.search(rf"^## {re.escape(name)}\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not m:
        return ""
    return re.sub(r"<!--.*?-->", "", m.group(1), flags=re.S).strip()


def setze_fm(text, key, wert):
    return re.sub(rf"^{key}: .*$", f"{key}: {wert}", text, count=1, flags=re.M)


def verlauf(text, eintrag):
    return text.rstrip("\n") + f"\n- {heute()}: {eintrag}\n"


def gates(fm, text, ziel):
    """Liefert Liste nicht erfüllter Bedingungen für den Übergang nach `ziel`."""
    probleme = []
    acs = re.findall(r"^- \[( |x|X)\] ", abschnitt(text, "Akzeptanzkriterien"), re.M)
    if ziel == "ready":
        if not abschnitt(text, "Ziel"):
            probleme.append("Abschnitt 'Ziel' ist leer")
        if not acs:
            probleme.append("keine Akzeptanzkriterien ('- [ ] AC…')")
        offen = abschnitt(text, "Offene Fragen")
        if offen and offen.lower().strip(" .-") != "keine":
            probleme.append("'Offene Fragen' ist nicht leer/'keine'")
    if ziel == "in-qa" and not abschnitt(text, "Dev-Notizen"):
        probleme.append("Dev-Notizen fehlen")
    if ziel == "doku":
        if fm.get("status") == "in-dev" and fm.get("typ") != "kurz":
            probleme.append("direkt in-dev -> doku nur im Kurzweg (typ: kurz)")
        if not abschnitt(text, "Dev-Notizen"):
            probleme.append("Dev-Notizen fehlen")
        if not re.search(r"Ergebnis:\s*BESTANDEN\b", abschnitt(text, "QA-Bericht")):
            probleme.append("QA-Bericht endet nicht mit 'Ergebnis: BESTANDEN'")
    if ziel == "abnahme" and not abschnitt(text, "Doku"):
        probleme.append("Abschnitt 'Doku' ist leer")
    if ziel == "done":
        if not acs:
            probleme.append("keine Akzeptanzkriterien")
        elif any(a == " " for a in acs):
            probleme.append(f"{sum(a == ' ' for a in acs)} AC(s) nicht abgehakt – PO-Abnahme unvollständig")
    return probleme


def naechster(fm):
    s = fm.get("status")
    return {"entwurf": "refinement", "refinement": "ready", "ready": "in-dev",
            "in-dev": "doku" if fm.get("typ") == "kurz" else "in-qa",
            "in-qa": "doku", "doku": "abnahme", "abnahme": "done"}.get(s)


def cmd_neu(args):
    if not args:
        fehler("Nutzung: ticket.py neu \"Titel\" [--kurz]", 2)
    kurz = "--kurz" in args
    titel = " ".join(a for a in args if a != "--kurz")
    VERZ.mkdir(exist_ok=True)
    nrn = [int(m.group(1)) for p in VERZ.glob("T-*.md") if (m := re.match(r"T-(\d+)", p.name))]
    tid = f"T-{(max(nrn) + 1 if nrn else 1):03d}"
    slug = re.sub(r"[^a-z0-9äöüß]+", "-", titel.lower()).strip("-")[:40]
    p = VERZ / f"{tid}-{slug}.md"
    p.write_text(VORLAGE.format(id=tid, titel=titel, typ="kurz" if kurz else "standard", datum=heute()),
                 encoding="utf-8")
    print(p)


def cmd_liste(args):
    filt = args[args.index("--status") + 1] if "--status" in args else None
    offen = "--offen" in args
    zeilen = []
    for p in sorted(VERZ.glob("T-*.md")):
        fm, _ = lies(p)
        if filt and fm.get("status") != filt:
            continue
        if offen and fm.get("status") in ("done", "verworfen"):
            continue
        zeilen.append(f"{fm.get('id', '?'):7} {fm.get('status', '?'):11} {fm.get('typ', '?'):9} {fm.get('titel', '')}")
    print("\n".join(zeilen) if zeilen else "Keine Tickets.")


def cmd_zeige(args):
    if not args:
        fehler("Nutzung: ticket.py zeige ID [ABSCHNITT]", 2)
    fm, text = lies(finde(args[0]))
    if len(args) > 1:
        name = " ".join(args[1:])
        print(f"## {name}\n{abschnitt(text, name) or '(leer)'}")
    else:
        print(text)


def cmd_pruefe(args):
    if not args:
        fehler("Nutzung: ticket.py pruefe ID [ZIEL]", 2)
    fm, text = lies(finde(args[0]))
    ziel = args[1] if len(args) > 1 else naechster(fm)
    if not ziel:
        print(f"{fm['id']} ist {fm['status']} – kein weiterer Schritt.")
        return
    p = gates(fm, text, ziel)
    print(f"{fm['id']} {fm['status']} -> {ziel}: " + ("OK" if not p else "BLOCKIERT"))
    for x in p:
        print(f"  - {x}")
    sys.exit(1 if p else 0)


def cmd_status(args):
    if len(args) < 2:
        fehler("Nutzung: ticket.py status ID ZIEL [--nutzer-ok] [--grund \"...\"]", 2)
    pfad = finde(args[0])
    ziel = args[1]
    grund = args[args.index("--grund") + 1] if "--grund" in args else ""
    fm, text = lies(pfad)
    alt = fm.get("status")
    if ziel not in STATUS:
        fehler(f"Unbekannter Status: {ziel}. Erlaubt: {', '.join(STATUS)}")
    if ziel not in UEBERGAENGE.get(alt, set()):
        fehler(f"Übergang {alt} -> {ziel} nicht erlaubt. Möglich: {', '.join(sorted(UEBERGAENGE[alt])) or '–'}")
    if ziel == "ready" and "--nutzer-ok" not in args:
        fehler("'ready' braucht die ausdrückliche Freigabe der Nutzerin: --nutzer-ok")
    rueck = STATUS.index(ziel) < STATUS.index(alt) or ziel == "verworfen"
    if rueck and not grund:
        fehler("Rückschritt/Verwerfen braucht --grund \"...\"")
    if not rueck:
        p = gates(fm, text, ziel)
        if p:
            fehler("Gates nicht erfüllt:\n  - " + "\n  - ".join(p))
    text = setze_fm(text, "status", ziel)
    eintrag = f"{alt} -> {ziel}" + (" (Nutzerin hat freigegeben)" if ziel == "ready" else "") + (f" – {grund}" if grund else "")
    pfad.write_text(verlauf(text, eintrag), encoding="utf-8")
    print(f"{fm['id']}: {eintrag}")


def cmd_typ(args):
    if len(args) < 2 or args[1] not in ("kurz", "standard"):
        fehler("Nutzung: ticket.py typ ID kurz|standard", 2)
    pfad = finde(args[0])
    fm, text = lies(pfad)
    if fm.get("status") not in ("entwurf", "refinement", "ready"):
        fehler("Typ nur vor in-dev änderbar.")
    text = setze_fm(text, "typ", args[1])
    pfad.write_text(verlauf(text, f"typ -> {args[1]}"), encoding="utf-8")
    print(f"{fm['id']}: typ -> {args[1]}")


def main():
    befehle = {"neu": cmd_neu, "liste": cmd_liste, "zeige": cmd_zeige,
               "pruefe": cmd_pruefe, "status": cmd_status, "typ": cmd_typ}
    if len(sys.argv) < 2 or sys.argv[1] not in befehle:
        print(__doc__)
        sys.exit(2)
    befehle[sys.argv[1]](sys.argv[2:])


if __name__ == "__main__":
    zum_repo_root()
    main()
