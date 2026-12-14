---
name: wissen-suchen
description: Wissen im Repo tokensparsam finden (Doku, Ideen, Tickets) über Sprung-Index und Such-Scripts, statt ganze Dateien zu lesen. Nutzen bei jeder Frage zum Projekt, vor dem Lesen von Code und bevor etwas angenommen wird.
---

# Wissen suchen

Reihenfolge, von billig zu teuer:

1. **Sprung-Index**: `scripts/abschnitt.py docs/INDEX.md` zeigt die Gliederung, dann gezielt
   `scripts/abschnitt.py docs/INDEX.md "<Datei-Titel>"`.
2. **Volltextsuche**: `scripts/finde.py "<begriff>"` liefert `datei:zeile [Abschnitt] Auszug`.
   Mehrere Wörter = alle in derselben Zeile. Pfad einschränken: `scripts/finde.py "<begriff>" docs`.
   Bei zu vielen Treffern den Begriff schärfen, statt `--max` hochzusetzen.
3. **Einzelnen Abschnitt lesen**: `scripts/abschnitt.py <datei> "<Überschrift>"`.
4. Erst danach ganze Dateien oder Code lesen.

Tickets: `scripts/ticket.py liste --offen`, `scripts/ticket.py zeige <ID> <Abschnitt>`.

Findest du etwas Wichtiges nicht in der Doku, obwohl es dort hingehört, dann ist das eine Doku-Lücke.
Melde sie dem PO bzw. der Nutzerin. Das kann ein Ticket werden.
