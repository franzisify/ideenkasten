# Projektvorlage und Synchronisation

Alle Projekte arbeiten nach demselben Ablauf. Quelle der Wahrheit ist `vorlage/` im Ideenkasten.

## Aufbau der Vorlage

- `vorlage/projekt/`: Dateien, die ein neues Projekt bekommt.
- `vorlage/verwaltet.txt`: welche davon **verwaltet** sind. Diese werden bei jedem Sync in allen
  Projekten überschrieben (Agents, Skills, Scripts, `.claude/vorlage/ARBEITSWEISE.md`).
- Alles andere (`CLAUDE.md`, `README.md`, `compose.yaml`, `docs/`, `tickets/`) wird nur beim Anlegen
  kopiert und gehört danach dem Projekt.
- Die Projekt-`CLAUDE.md` bindet die verwaltete Arbeitsweise per `@.claude/vorlage/ARBEITSWEISE.md` ein
  und enthält darunter nur Projektspezifisches.
- Version: `vorlage/projekt/.claude/vorlage/VERSION`, Änderungen: `vorlage/CHANGELOG.md`.

## Agile Rollen in Projekten

| Rolle | Wo definiert | Aufgabe |
|---|---|---|
| PO (Main-Agent) | `.claude/vorlage/ARBEITSWEISE.md` | Refinement mit der Nutzerin, steuert Agents, setzt Status, committet, nimmt ab |
| `dev` | `.claude/agents/dev.md` | setzt ein Ticket um, Tests in Docker |
| `qa` | `.claude/agents/qa.md` | prüft unabhängig je AC, ändert keinen Code |
| `doku` | `.claude/agents/doku.md` | pflegt `docs/` und den Sprung-Index |

Status: `entwurf → refinement → ready → in-dev → in-qa → doku → abnahme → done`, Kurzweg für triviale
Tickets ohne QA-Agent (Dev prüft selbst). `ready` nur mit ausdrücklicher Freigabe der Nutzerin.
`scripts/ticket.py` prüft die Übergänge (Gates).

## Vorlage ändern

1. Änderung in `vorlage/projekt/` machen. Gemeinsame Scripts sind in den Ideenkasten verlinkt
   (`scripts/*.py` → `vorlage/projekt/scripts/`), Änderungen wirken also auch hier.
2. `VERSION` erhöhen (Patch: Formulierung, Minor: neue Fähigkeit, Major: Ablauf ändert sich).
3. `vorlage/CHANGELOG.md`: was ändert sich für die Arbeit.
4. Der Nutzerin erklären, was sich in allen Projekten ändert.
5. Lokal: `scripts/vorlage-sync.py --alle --trocken`, dann `scripts/vorlage-sync.py --alle --commit`.
   Danach in den Projekten pushen.

## Neues Projekt anlegen

`scripts/projekt-anlegen.py NAME "Beschreibung" ideen/ZETTEL.md`. Siehe Skill `projekt-auslagern`.
