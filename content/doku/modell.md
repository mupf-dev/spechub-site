---
title: Datenmodell und Revisionen
summary: Wie SpecHub Specs, Anforderungen und Kriterien mit stabilen IDs versioniert – unveränderliche Revisionen, parallele Entwürfe, Diff und Veraltet-Markierung.
group: konzept
order: 10
quelle: SPEC-1, ADR-7, ADR-10, ADR-15
---
> Stand: IDs, Revisionen und Diff sind seit Phase 1 umgesetzt; die Veraltet-Markierung ist geplant (Phase 4).

## Aufbau

**Workspace → Projekt → Specs, Entscheidungen, Pläne.** Ein Projekt hat einen kurzen, im Workspace eindeutigen
Schlüssel (zum Beispiel `SPECHUB`). Das Datenmodell kennt mehrere Workspaces; Oberfläche und API arbeiten zunächst mit
einem Standard-Workspace je Installation (Annahme, ADR-10).

## Stabile IDs

| Objekt | Format | Regel |
|---|---|---|
| Spec | `SPEC-<n>` | je Projekt fortlaufend, nie wiederverwendet – auch nicht nach Archivierung |
| Anforderung | `REQ-<spec>.<n>` | bleibt über Revisionen gleich, auch wenn sich der Text ändert |
| Akzeptanzkriterium | `AC-<spec>.<req>.<n>` | gehört zu genau einer Anforderung |
| Entscheidung | `ADR-<n>` | je Projekt fortlaufend |

Nummern kommen aus Zählern je Spec und werden nie wiederverwendet, auch nicht über parallele Entwürfe hinweg.
Beispiel: Revision 2 löscht `REQ-12.3` und fügt eine Anforderung hinzu – die neue heißt `REQ-12.4`.

## Revisionen

- Eine Revision ist ein **vollständiger Schnappschuss**: Abschnitte plus alle Anforderungen und Kriterien. Die
  Identität über Revisionen hinweg ist die ID, nicht die Datenbankzeile.
- Nur Revisionen im Status `Draft` sind bearbeitbar. `In Review` ist eingefroren; Zurückziehen führt zurück zu
  `Draft` und macht bereits erteilte Freigaben ungültig.
- Wird Revision N freigegeben, wird die bisher freigegebene Revision in derselben Transaktion `Superseded`. Andere
  offene Entwürfe behalten ihren Status und werden als „Basis veraltet“ markiert; freigeben lässt sich nur ein
  Entwurf auf Basis der neuesten Freigabe.

## Diff

Zwischen zwei beliebigen Revisionen zeigt SpecHub, was hinzugekommen, entfernt, geändert oder gleich geblieben ist –
je Abschnitt und je Anforderung und Kriterium. Verglichen werden normalisierter Text und Priorität je ID.

## Veraltet-Markierung

Wird eine neue Revision freigegeben, gilt (Annahme, ADR-15):

- Jeder Plan, der an einer früheren Revision der Spec hängt, wird als veraltet markiert.
- Eine Task ist veraltet, wenn sich eine verknüpfte Anforderung oder ein Kriterium geändert hat (Text oder Priorität)
  oder entfernt wurde. Die Änderungen werden gespeichert und angezeigt.
- Ein Mensch oder ein Agent mit `propose`-Scope zieht die Task auf die neue Revision nach; entfernte IDs müssen dabei
  entknüpft werden. Auch erledigte Tasks werden veraltet, ihre Nachweise bleiben erhalten.
