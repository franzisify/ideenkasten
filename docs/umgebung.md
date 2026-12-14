# Arbeitsumgebung

## Rechner der Nutzerin

- Alle Repos liegen unter `~/Claude/` (Ideenkasten und Projekte als Geschwister-Ordner).
  Scripts finden Projekte relativ zum Ideenkasten; anderer Ort per `CLAUDE_REPOS=/pfad`.
- Docker Compose ist installiert. Dev und QA in Projekten laufen deshalb auf diesem Rechner.

## Cloud-Sessions

- Kein Docker-Daemon und kein `~/Claude`. Geeignet für Ideen, Doku, Tickets und Refinement.
- Für Dev/QA/Sync die Session mit dem Rechner der Nutzerin verbinden oder lokal arbeiten.

## Was direkt laufen darf

- Bash mit Standardtools, Python 3 **nur mit Standardbibliothek**, `git`, `gh`.
- Alles andere nur per `docker compose`. Kein `pip install` oder `npm install` auf dem Host.

## Werkzeug-Services

```bash
docker compose run --rm docs-lint
```

Prüft alle Markdown-Dateien mit markdownlint (Regeln in `.markdownlint-cli2.jsonc`).
