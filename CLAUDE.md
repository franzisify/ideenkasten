# Ideenkasten

Sammelstelle für Ideen nach dem **Zettelkasten-Prinzip**: erst reinwerfen, dann gemeinsam
durchdenken. Hier gibt es **keinen agilen Ablauf** (keine Tickets, keine ACs).
Reife Ideen werden – nur auf ausdrücklichen Wunsch der Nutzerin – zu eigenen privaten Projekten.

## Wichtigste Regeln

- **Auslagern entscheidet nur die Nutzerin.** Du darfst proaktiv fragen, ob sich eine Idee schon lohnt
  (Skill `philosophieren`), aber nie selbst auslagern. Repos sind **immer privat**.
- **Wissen steht in Markdown und ist die Primärquelle.** Erst suchen, dann lesen, dann fragen
  (Skill `wissen-suchen`). Ganze Dateien nur, wenn Suche und Abschnitt nicht reichen.
- **Scripts zuerst.** Wiederkehrende Handgriffe als Script (Bash/Python nur mit Standardbibliothek).
  Alle andere Software nur in Docker (`compose.yaml`). Docker gibt es nur lokal unter `~/Claude`.
- Git: alles direkt auf `main`. Sprache: Deutsch; Code und Bezeichner Englisch.

## Aufbau

| Pfad | Inhalt |
|---|---|
| `ideen/` | Zettel, ein Gedanke pro Datei; `ideen/INDEX.md` (erzeugt) |
| `docs/` | Wissen über den Kasten und die Arbeitsweise; `docs/INDEX.md` (erzeugt) |
| `projekte.md` | Ausgelagerte Projekte mit Repo und Herkunfts-Zettel |
| `vorlage/` | Projektvorlage = **Quelle der Wahrheit** für Agents, Skills und Scripts aller Projekte |
| `scripts/` | Werkzeuge (siehe unten) |

## Scripts

| Zweck | Befehl |
|---|---|
| Suchen | `scripts/finde.py BEGRIFF [PFAD]` |
| Gliederung / Abschnitt | `scripts/abschnitt.py DATEI ["Überschrift"]` |
| Zettel | `scripts/idee.py neu\|liste\|reife\|links` |
| Indizes neu erzeugen | `scripts/index.py` |
| Projekt anlegen | `scripts/projekt-anlegen.py NAME "Beschreibung" ideen/ZETTEL.md` |
| Vorlage in Projekte übernehmen | `scripts/vorlage-sync.py --alle [--trocken] [--commit]` |

## Vorlage ändern

Änderungen an Agents, Skills, Scripts oder Ablauf für Projekte immer in `vorlage/projekt/`.
Danach: Version in `vorlage/projekt/.claude/vorlage/VERSION` erhöhen, `vorlage/CHANGELOG.md` ergänzen und
**der Nutzerin erklären, was sich dadurch in der Arbeit aller Projekte ändert**. Anschließend lokal
`scripts/vorlage-sync.py --alle --commit`. Alle Projekte entwickeln sich gleich. Details: `docs/vorlage.md`.
