---
title: Markdown-Austauschformat
summary: Specs und Entscheidungen als Markdown-Dateien mit YAML-Frontmatter – feste Abschnitte, verlustfreier Export und Import.
group: konzept
order: 30
quelle: SPEC-1, ADR-1
---
> Stand: Export und Import von Specs sind seit Phase 1 umgesetzt; Entscheidungen folgen in Phase 2. Die Spezifikation von SpecHub selbst ist bereits in diesem Format
> geschrieben.

## Grundsatz

Alle Freitexte sind Markdown. Jede Spec und jede Entscheidung lässt sich als Datei mit YAML-Frontmatter exportieren
und **verlustfrei** wieder importieren. Das Format ist bewusst streng – feste Überschriften statt freier Gliederung –,
damit der Import eindeutig bleibt und ein späterer Git-Sync möglich wird.

## Spec

Frontmatter: `id`, `title`, `revision`, `status`, `owner`, `tags`, `based_on`, `approved_at`, `approved_by`.

Abschnitte in fester Reihenfolge mit englischen Standard-Überschriften: `Context and Problem`, `Goals`,
`Non-Goals`, `Requirements`, `Constraints`, `Open Questions`. Akzeptanzkriterien stehen unter ihrer Anforderung im
Abschnitt `Requirements`; die Oberfläche zeigt sie trotzdem als eigenen Abschnitt.

```text
---
id: SPEC-12
title: Beispiel
revision: 2
status: Approved
---

## Requirements

### REQ-12.1 [Must]

Text der Anforderung.

#### AC-12.1.1

Given … when … then …
```

## Entscheidung (ADR)

Frontmatter: `id`, `title`, `status`, `scope`, `specs`, `requirements`, `decider`, `date`, `origin`, `supersedes`,
`superseded_by`.

Abschnitte: `Context`, `Options` (jede Option als eigene Überschrift mit optionaler Beschreibung und Listen für Vor-
und Nachteile), `Decision`, `Consequences`.

## Round-Trip

Export, Import in ein leeres Projekt und erneuter Export sollen inhaltsgleiche Ergebnisse liefern. Das ist Teil des
Abnahmetests: Gelingt der Import der eigenen Spezifikation und ADRs nicht verlustfrei, gilt das als Fehler im Tool.
