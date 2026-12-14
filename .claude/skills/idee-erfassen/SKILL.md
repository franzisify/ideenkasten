---
name: idee-erfassen
description: Eine neue Idee als Zettel in den Ideenkasten werfen, schnell und ohne Bewertung. Nutzen, wenn die Nutzerin eine Idee, einen Gedanken, ein Problem oder eine Beobachtung loswerden will ("schreib auf", "neue Idee", "mir kam gerade …").
---

# Idee erfassen

Erst einfangen, später denken. Kein Refinement, keine Bewertung beim Erfassen.

1. Kurz prüfen, ob es das schon gibt: `scripts/finde.py "<Stichwort>" ideen`.
   - Gibt es einen passenden Zettel: Gedanken dort unter `## Gedanken` ergänzen, statt einen neuen anzulegen,
     oder nachfragen, ob es eine eigene Idee ist.
2. Neu: `scripts/idee.py neu "<prägnanter Titel>" --tags <2–4 Tags>`.
   Tags klein, Einzahl, bestehende wiederverwenden (`scripts/idee.py liste` zeigt sie).
3. `## Kern` in 1–3 Sätzen in den Worten der Nutzerin. Alles Weitere stichpunktartig unter `## Gedanken`.
   Fragen, die auftauchen, unter `## Offene Fragen`.
4. Verwandte Zettel unter `## Verbindungen` verlinken, mit einem Wort, warum.
   Ein Zettel = ein Gedanke. Stecken zwei Ideen drin: zwei Zettel, gegenseitig verlinkt.
5. Committen (`Idee: <Titel>`) und der Nutzerin mit einer Zeile bestätigen.
   Höchstens eine Rückfrage, wenn der Kern sonst unverständlich bliebe.
