# Zettelkasten

Wie Ideen im Ideenkasten abgelegt, verknüpft und weiterentwickelt werden.

## Zettel-Aufbau

Ein Zettel = ein Gedanke = eine Datei `ideen/<JJJJMMTThhmm>-<slug>.md`, angelegt mit
`scripts/idee.py neu "Titel" --tags a,b`. Frontmatter: `id`, `titel`, `reife`, `tags`, `erstellt`.
Abschnitte: `Kern` (1–3 Sätze), `Gedanken`, `Offene Fragen`, `Verbindungen`.

## Reifestufen

| Stufe | Bedeutung |
|---|---|
| `keim` | reingeworfen, unbewertet |
| `wächst` | wird gerade durchdacht |
| `reif` | Kern, Nutzen und erster Umfang klar → Claude fragt, ob es sich als Projekt lohnt |
| `ausgelagert` | ist ein eigenes Projekt, Zettel bleibt als Herkunft |
| `ruht` | geparkt oder verworfen, Grund steht im Zettel |

Setzen: `scripts/idee.py reife <id> <stufe>`. Den Übergang zu `ausgelagert` entscheidet nur die Nutzerin.

## Verknüpfen

Links als normale Markdown-Links zwischen Zetteln (`[Titel](datei.md)`) unter `Verbindungen`,
jeweils mit kurzem Grund. `scripts/idee.py links <id>` zeigt ausgehende Links und Rückverweise.
Tags: klein, Einzahl, bestehende wiederverwenden.

## Kein agiler Ablauf

Im Kasten gibt es keine Tickets. Tickets entstehen erst beim Auslagern im Projekt-Repo
(Skill `projekt-auslagern`).
