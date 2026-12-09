---
title: Data model and revisions
summary: How SpecHub versions specs, requirements and criteria with stable IDs – immutable revisions, parallel drafts, diff and stale marking.
group: konzept
order: 10
quelle: SPEC-1, ADR-7, ADR-10, ADR-15
de: modell
---
> Status: IDs, revisions and diff are implemented since phase 1; stale marking is planned (phase 4).

## Structure

**Workspace → project → specs, decisions, plans.** A project has a short key that is unique within the workspace (for
example `SPECHUB`). The data model supports several workspaces; UI and API initially work with one default workspace
per installation (assumption, ADR-10).

## Stable IDs

| Object | Format | Rule |
|---|---|---|
| Spec | `SPEC-<n>` | sequential per project, never reused – not even after archiving |
| Requirement | `REQ-<spec>.<n>` | stays the same across revisions even when the text changes |
| Acceptance criterion | `AC-<spec>.<req>.<n>` | belongs to exactly one requirement |
| Decision | `ADR-<n>` | sequential per project |

Numbers come from per-spec counters and are never reused, also not across parallel drafts. Example: revision 2
deletes `REQ-12.3` and adds a requirement – the new one is `REQ-12.4`.

## Revisions

- A revision is a **full snapshot**: sections plus all requirements and criteria. Identity across revisions is the ID,
  not the database row.
- Only revisions in status `Draft` are editable. `In Review` is frozen; withdrawing returns it to `Draft` and
  invalidates approvals already given.
- When revision N is approved, the previously approved revision becomes `Superseded` in the same transaction. Other
  open drafts keep their status and are flagged “base outdated”; only a draft based on the latest approval can be
  approved.

## Diff

Between any two revisions SpecHub shows what was added, removed, changed or left unchanged – per section and per
requirement and criterion. It compares normalised text and priority per ID.

## Stale marking

When a new revision is approved (assumption, ADR-15):

- Every plan bound to an earlier revision of the spec is marked stale.
- A task is stale if a linked requirement or criterion changed (text or priority) or was removed. The changes are
  stored and shown.
- A human or a `propose` agent rebases the task onto the new revision; removed IDs must be unlinked. Done tasks also
  become stale; their evidence is kept.
