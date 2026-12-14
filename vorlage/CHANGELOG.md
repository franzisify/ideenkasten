# Vorlage – Änderungen

Jede Änderung an verwalteten Dateien erhöht `projekt/.claude/vorlage/VERSION` und bekommt hier einen Eintrag.
Format: was ändert sich für die Arbeit in den Projekten (nicht nur welche Datei).

## 1.0.0 – 2026-12-14

- Erste Fassung: PO-Ablauf mit Sub-Agents `dev`, `qa`, `doku`; Kurzweg für triviale Tickets.
- Tickets als Markdown mit Status-Gates (`scripts/ticket.py`), `ready` nur mit `--nutzer-ok`.
- Wissens-Scripts: `finde.py`, `abschnitt.py`, `index.py` (Sprung-Index).
- Skills: `ticket-refinement`, `ticket-ablauf`, `wissen-suchen`.
