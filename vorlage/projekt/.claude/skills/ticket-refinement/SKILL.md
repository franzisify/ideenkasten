---
name: ticket-refinement
description: Ticket mit der Nutzerin refinen, bis alle Akzeptanzkriterien abnehmbar sind und es ready ist. Nutzen, wenn ein neues Ticket entsteht, ein Ticket im Status entwurf/refinement besprochen wird oder ein Ticket aus QA/Abnahme zurück ins Refinement geht.
---

# Ticket-Refinement (PO mit Nutzerin)

## Ablauf

1. Anlegen, falls neu: `scripts/ticket.py neu "Titel"` → `scripts/ticket.py status <ID> refinement`.
2. Kontext prüfen, bevor du fragst: `scripts/finde.py <Begriff>` in `docs/` und `tickets/`.
   Gibt es Abhängigkeiten zu offenen Tickets? Widerspricht etwas der Doku?
3. Mit der Nutzerin klären, **wenige gezielte Fragen auf einmal**, jeweils mit eigenem Vorschlag.
   Offene Punkte stehen in `## Offene Fragen`, bis sie beantwortet sind.
4. Ziel, ACs und "Nicht im Umfang" ins Ticket schreiben.
5. Kurzweg vorschlagen, wenn passend (`scripts/ticket.py typ <ID> kurz`).
6. `scripts/ticket.py pruefe <ID> ready`. Erst wenn OK: der Nutzerin die finalen ACs zeigen und
   ausdrücklich fragen "Ist T-xxx so ready?".
7. Erst nach ihrem Ja: `scripts/ticket.py status <ID> ready --nutzer-ok`, dann committen.

## Checkliste: Ist ein AC abnehmbar?

- [ ] Form: `- [ ] ACn: Gegeben <Ausgangslage>, wenn <Aktion>, dann <beobachtbares Ergebnis>`.
- [ ] **Beobachtbar und eindeutig**: QA kann ohne Rückfrage "bestanden/nicht bestanden" sagen.
      Keine Wörter wie "schnell", "intuitiv", "sauber", "etc." ohne Zahl oder Beispiel.
- [ ] **In Docker prüfbar**: ein Befehl oder Testfall ist vorstellbar.
- [ ] Fehlerfälle und Ränder, die der Nutzerin wichtig sind, haben eigene ACs.
- [ ] Ein AC prüft genau eine Sache.
- [ ] Die Summe der ACs erfüllt das Ziel, nicht mehr und nicht weniger.
- [ ] "Nicht im Umfang" grenzt naheliegende Erweiterungen ab.
- [ ] Ticket ist klein genug für einen Dev-Durchlauf (Faustregel: ≤ 5–7 ACs, sonst teilen).

## Kurzweg-Kriterien (`typ: kurz`)

Alle müssen zutreffen: kein neues Verhalten, keine neue Abhängigkeit, kein neuer Service,
Risiko trivial (Tippfehler, Text, eine Konfigurationszeile, Versionsnummer).
