---
title: Markdown exchange format
summary: Specs and decisions as Markdown files with YAML front matter – fixed sections, lossless export and import.
group: konzept
order: 30
quelle: SPEC-1, ADR-1
de: format
---
> Status: export and import of specs are implemented since phase 1; decisions follow in phase 2. SpecHub's own specification is already written in this format.

## Principle

All free text is Markdown. Every spec and every decision can be exported as a file with YAML front matter and imported
again **without loss**. The format is deliberately strict – fixed headings instead of free structure – so that import
stays unambiguous and a later Git sync becomes possible.

## Spec

Front matter: `id`, `title`, `revision`, `status`, `owner`, `tags`, `based_on`, `approved_at`, `approved_by`.

Sections in fixed order with canonical English headings: `Context and Problem`, `Goals`, `Non-Goals`,
`Requirements`, `Constraints`, `Open Questions`. Acceptance criteria sit under their requirement inside
`Requirements`; the UI still shows them as their own section.

```text
---
id: SPEC-12
title: Example
revision: 2
status: Approved
---

## Requirements

### REQ-12.1 [Must]

Requirement text.

#### AC-12.1.1

Given … when … then …
```

## Decision (ADR)

Front matter: `id`, `title`, `status`, `scope`, `specs`, `requirements`, `decider`, `date`, `origin`, `supersedes`,
`superseded_by`.

Sections: `Context`, `Options` (each option under its own heading with an optional description and lists of pros and
cons), `Decision`, `Consequences`.

## Round trip

Export, import into an empty project and export again are meant to yield identical content. This is part of the
acceptance test: if SpecHub's own specification and ADRs cannot be imported without loss, that counts as a bug in the
tool.
