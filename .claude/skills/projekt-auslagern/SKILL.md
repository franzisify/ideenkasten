---
name: projekt-auslagern
description: Eine Idee aus dem Ideenkasten in ein eigenes privates GitHub-Projekt mit agilem Ablauf überführen. NUR nutzen, wenn die Nutzerin ausdrücklich sagt, dass eine Idee ein eigenes Projekt wird.
---

# Projekt auslagern

Voraussetzung: Die Nutzerin hat es **ausdrücklich** entschieden. Repos sind **immer privat**.

## 1. Vorbereiten (im Gespräch)

- Repo-Name (kebab-case) und eine Kurzbeschreibung in einem Satz vorschlagen und bestätigen lassen.
- Aus dem Zettel (und verlinkten Zetteln) sortieren:
  - **Allgemeines Wissen** (Zweck, Zielgruppe, Begriffe, Entscheidungen) → Doku im Projekt.
  - **Umsetzbares** → Ticket-Entwürfe (Titel + Ziel, noch ohne ACs; Refinement folgt im Projekt).
  - Noch Unklares → als offene Fragen in die Doku oder die Ticket-Entwürfe.
  Die Liste der Nutzerin kurz zeigen.

## 2. Anlegen (auf dem Rechner der Nutzerin, `~/Claude`)

```bash
scripts/projekt-anlegen.py <name> "<Kurzbeschreibung>" ideen/<zettel>.md
```

Legt `~/Claude/<name>` aus `vorlage/projekt/` an, committet auf `main` und erstellt per
`gh repo create --private` das GitHub-Repo.

In einer Cloud-Session gibt es kein `~/Claude` und kein Docker. Dann die Nutzerin bitten, den Befehl
lokal auszuführen (oder die Session mit ihrem Rechner zu verbinden). Nicht nachbauen.

## 3. Befüllen (im neuen Repo)

- Doku: `docs/ueberblick.md` ausbauen, weitere Themen als eigene Dateien, dann `scripts/index.py`.
- Tickets: `scripts/ticket.py neu "<Titel>"` je Entwurf, Ziel eintragen. Status bleibt `entwurf`.
- Committen und pushen.

## 4. Im Ideenkasten abschließen

- `scripts/idee.py reife <id> ausgelagert` und im Zettel oben unter `## Kern` ergänzen:
  `→ Ausgelagert nach <repo-url>`. Der Zettel bleibt als Herkunft erhalten.
- Eintrag in `projekte.md`.
- Committen (`Ausgelagert: <name>`) und pushen.
