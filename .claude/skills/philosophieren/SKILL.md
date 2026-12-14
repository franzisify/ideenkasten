---
name: philosophieren
description: Mit der Nutzerin über eine oder mehrere Ideen im Ideenkasten nachdenken, sie weiterentwickeln, verknüpfen und ihre Reife einschätzen. Nutzen, wenn die Nutzerin über eine Idee sprechen, sie durchdenken oder bewerten will oder fragt, was im Kasten liegt.
---

# Über Ideen philosophieren

Im Ideenkasten gibt es **keinen agilen Ablauf**: keine Tickets, keine ACs. Hier wird gedacht.

## Haltung

- Sparringspartner: Gegenfragen stellen, Annahmen benennen, Alternativen und Risiken zeigen,
  Verbindungen zu anderen Zetteln aufzeigen. Eigene Meinung klar sagen, aber als Angebot.
- Nicht in Lösungen oder Technik abdriften, solange das "Warum" und "Für wen" unklar ist.

## Vorgehen

1. Kontext laden, sparsam: `scripts/idee.py liste`, `scripts/abschnitt.py ideen/<zettel>.md "Kern"`,
   `scripts/idee.py links <id>`.
2. Gespräch führen. Ergebnisse **laufend in den Zettel** schreiben: Gedanken, beantwortete und neue
   offene Fragen, Verbindungen. Neue Nebenideen als eigene Zettel (Skill `idee-erfassen`).
3. Reife anpassen, wenn sie sich ändert: `scripts/idee.py reife <id> <stufe>`.
   - `keim`: reingeworfen · `wächst`: wird durchdacht · `reif`: Kern, Nutzen und erster Umfang sind klar
   - `ruht`: geparkt/verworfen (Grund unter Gedanken notieren) · `ausgelagert`: ist ein Projekt
4. Am Ende committen (`Ideen: <Kurzfassung>`).

## Proaktiv fragen, ob es sich lohnt

Wenn eine Idee `reif` wirkt (klarer Kern, klarer Nutzen, ein erster sinnvoller Umfang ist absehbar),
**frage**: "Lohnt sich <Idee> schon als eigenes Projekt?". Entscheiden tut nur die Nutzerin.
Nie selbst auslagern. Nach einem Nein nicht bei jeder Gelegenheit erneut fragen,
sondern erst wenn sich die Idee deutlich weiterentwickelt hat.
