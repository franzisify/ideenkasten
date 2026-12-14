---
name: ticket-ablauf
description: PO-Leitfaden, um ein ready-Ticket durch dev, qa, doku und Abnahme bis done zu steuern, mit Befehlen für jeden Schritt. Nutzen, sobald ein Ticket ready ist oder die Nutzerin sagt, es soll umgesetzt werden.
---

# Ticket-Ablauf (PO steuert, Sub-Agents arbeiten)

Grundsatz: Nur der PO setzt Status und committet. Sub-Agents bekommen **die Ticket-ID und
nur den nötigen Kontext** im Prompt, nicht den ganzen Chatverlauf.

Vor jedem Übergang: `scripts/ticket.py pruefe <ID>`.

## 1. ready → in-dev

```bash
scripts/ticket.py status <ID> in-dev && git add -A && git commit -m "<ID> in-dev: Start"
```

Agent `dev` beauftragen: "Setze <ID> um. Relevante Doku: <Dateien/Abschnitte>. Hinweise: …"

## 2. in-dev → in-qa (Standard) oder → doku (Kurzweg)

- Dev blockiert → Ursache klären; bei unklaren ACs `status <ID> refinement --grund "…"` und mit der Nutzerin klären.
- Standard: `status <ID> in-qa`, committen, Agent `qa` beauftragen: "Prüfe <ID>."
  QA bekommt **keine** Dev-Erklärungen über die Dev-Notizen hinaus, damit sie unabhängig prüft.
- Kurzweg: Selbstprüfung im QA-Bericht lesen, dann `status <ID> doku`.

## 3. in-qa → doku oder zurück

- `Ergebnis: NICHT BESTANDEN` → `status <ID> in-dev --grund "QA: <Kurzfassung>"`, committen,
  `dev` mit den QA-Befunden erneut beauftragen. Nach dem 3. gescheiterten Durchlauf die Nutzerin einbeziehen.
- `Ergebnis: BESTANDEN` → `status <ID> doku`, committen, Agent `doku` beauftragen: "Dokumentiere <ID>."

## 4. doku → abnahme

`status <ID> abnahme`, committen.

## 5. Abnahme durch den PO

Für **jedes** AC selbst nachvollziehen: Ergebnis passt zum AC, der QA-Beleg ist plausibel, die Doku ist
korrekt und über `scripts/finde.py` auffindbar. `scripts/index.py --pruefen` muss OK sein.

- Erfüllt → AC im Ticket abhaken `- [x]`.
- Nicht erfüllt → zurück nach `in-dev` / `doku` / `refinement` mit `--grund`.
- Alle abgehakt → `scripts/ticket.py status <ID> done`, committen (`<ID> done: <Titel>`), pushen.

## 6. Bericht an die Nutzerin

2–4 Zeilen: was ist jetzt möglich, wo steht die Doku, Auffälligkeiten/Folgetickets.
Folgetickets als `entwurf` anlegen, nicht eigenmächtig refinen.
