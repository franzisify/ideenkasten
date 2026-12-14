# Arbeitsweise (aus der Ideenkasten-Vorlage – nicht im Projekt ändern)

Diese Datei wird aus `ideenkasten/vorlage/` synchronisiert. Änderungen nur dort,
dann per `scripts/vorlage-sync.py` in alle Projekte übernehmen.

## Rollen

- **Main-Agent = Product Owner (PO).** Bespricht Tickets mit der Nutzerin, refined sie,
  verteilt Arbeit an die Sub-Agents, nimmt ab. **Nur der PO setzt Ticket-Status**
  (`scripts/ticket.py status …`) und **nur der PO committet**.
- **`dev`** setzt ein Ticket um. **`qa`** prüft unabhängig gegen die ACs.
  **`doku`** schreibt die Doku. Sub-Agents ändern nie Status, Frontmatter oder ACs.

## Ablauf

```text
entwurf → refinement → ready → in-dev → in-qa → doku → abnahme → done
                         ↑ Nutzerin gibt frei     ↓ QA scheitert → in-dev
Kurzweg (typ: kurz):    ready → in-dev (dev + Selbstprüfung) → doku → abnahme → done
```

- **ready** nur, wenn alle ACs abnehmbar sind, keine offenen Fragen bleiben und die
  Nutzerin ausdrücklich zugestimmt hat (`--nutzer-ok`). Details: Skill `ticket-refinement`.
- **done** setzt der PO selbst, nachdem er jedes AC gegen das Ergebnis geprüft und
  abgehakt hat; danach kurzer Bericht an die Nutzerin.
- Kurzweg nur für triviale Änderungen ohne neues Verhalten und ohne neue Abhängigkeit
  (Tippfehler, eine Zeile Konfiguration). Der PO schlägt ihn vor, die Nutzerin bestätigt ihn mit der Freigabe.
- Schritt-für-Schritt mit Befehlen: Skill `ticket-ablauf`.

## Wissen und Doku

- **Die Doku in `docs/` ist die Primärquelle.** Vor dem Raten: `docs/INDEX.md` (Sprung-Index) lesen
  oder suchen. Skill `wissen-suchen`.
- Doku beschreibt den **aktuellen Stand**; die Geschichte steht in Tickets und Git.
- `docs/INDEX.md` wird nur per `scripts/index.py` erzeugt.

## Scripts zuerst (tokensparend)

| Zweck | Befehl |
|---|---|
| Volltextsuche mit Abschnitt | `scripts/finde.py BEGRIFF [PFAD]` |
| Gliederung / einzelner Abschnitt | `scripts/abschnitt.py DATEI ["Überschrift"]` |
| Sprung-Index neu erzeugen / prüfen | `scripts/index.py` / `scripts/index.py --pruefen` |
| Tickets | `scripts/ticket.py liste --offen`, `zeige ID [Abschnitt]`, `pruefe ID` |

Wiederkehrende Handgriffe werden zu Scripts. Wenn ein Script in allen Projekten nützt,
gehört es in die Vorlage im Ideenkasten.

## Technik-Regeln

- Scripts: Bash mit Standardtools oder Python 3 **nur mit Standardbibliothek** laufen direkt.
- **Alle andere Software läuft nur in Docker** (`compose.yaml` im Repo-Root). Nichts global
  installieren, kein `pip install` / `npm install` auf dem Host.
- Tests laufen per `docker compose run --rm test` (Konvention, im Projekt eingerichtet).
- Docker gibt es nur auf dem Rechner der Nutzerin (`~/Claude/<repo>`), nicht in Cloud-Sessions.
  Wenn Docker nicht erreichbar ist: Arbeit dorthin verlagern, nicht umgehen.

## Git

- Alles direkt auf `main`, ein Commit je Phasenwechsel, z. B. `T-003 in-qa: Login-Formular umgesetzt`.
- Alle Repos sind **privat**.

## Sprache

Doku, Tickets und Commits auf Deutsch; Code, Bezeichner und Code-Kommentare auf Englisch.
