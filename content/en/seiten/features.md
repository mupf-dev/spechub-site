---
title: Features
summary: What SpecHub does and is meant to do – available since phase 1 are specs with immutable revisions, stable IDs, diff, Markdown export/import, audit log, OIDC and REST API; decisions, review, tasks, agent access and compliance catalogs are planned.
toc: ja
de: funktionen
---
> **Status:** December 2026 – early development stage, testable self-hosted (`docker compose up`). Sections marked
> **Available (phase 1)** are implemented and tested; everything marked **Planned** is described in the specification
> but not implemented yet. The [roadmap](roadmap.html) shows in which phase it is built.

SpecHub organises content as **workspace → project → specs, decisions and plans**. Every project has a short key,
and all objects get stable, readable IDs that are never reused.

## Projects, roles and sign-in {#projects}

**Available (phase 1).**

- Projects with a short key, members and roles (Admin, Maintainer, Contributor, Reader).
- OIDC sign-in (target: Microsoft Entra ID). A development login can only be enabled in development; in production
  configuration the server refuses to start.
- REST API under `/api/v1` with an OpenAPI description for all features of this phase.
- German web UI, prepared for further languages.

## Specs with immutable revisions {#specs}

**Available (phase 1).**

- Stable per-project ID (`SPEC-12`), title, owner, tags.
- Fixed sections: context and problem, goals, non-goals, requirements, acceptance criteria, constraints (technical,
  regulatory), open questions.
- Numbered revisions with statuses `Draft` → `In Review` → `Approved` → `Superseded`, plus `Rejected`; the spec
  itself can be `Archived`.
- An approved revision is never modified. Any attempt to change it – via UI, REST or MCP – is rejected with a hint on
  how to create a new revision.
- Diff between any two revisions at the level of sections and of individual requirements and criteria.
- *Planned (phase 3):* review requests with named reviewers, anchored comments and the complete approval gate (see
  [Review](#review)).

## Requirements and acceptance criteria {#requirements}

**Available (phase 1).**

- Requirements are objects of their own with a stable ID (`REQ-12.3`), priority Must/Should/Could and Markdown
  text. The ID stays the same across revisions even when the text changes.
- Acceptance criteria (`AC-12.3.1`) belong to exactly one requirement. Given/When/Then is recommended but not
  enforced – the UI only shows a hint.

## Decisions (ADRs) {#decisions}

*Planned for phase 2.*

- Sequential number per project (`ADR-7`), status `Proposed` → `Accepted` | `Rejected`, later `Superseded` with a
  link to the superseding decision.
- Fields: context, considered options with pros and cons, decision, consequences, decider, date.
- Linked to specs and individual requirements, project-wide or spec-specific.
- Origin is recorded: proposed by a human or an agent; for agents including the task in which the decision arose.

## Traceability and search {#traceability}

*Planned for phase 2.*

- Requirement → acceptance criterion → task → evidence, and decision ↔ requirement, in both directions.
- Full-text search across specs, decisions and tasks using PostgreSQL built-in features.
- External references (system, type, URL, external ID) on specs and tasks to prepare later integrations.

## Review, approval and open questions {#review}

*Planned for phase 3.*

- Review request on a revision with named reviewers.
- Comments anchored at a section, a requirement or a criterion; can be answered and resolved.
- Configurable per project: number of required approvals and whether the author may approve. Default: one approval,
  not by the author.
- Approval only with no unresolved comments and no open **blocking** questions – and only by humans with the
  Maintainer or Admin role.
- Open questions from humans and agents on specs or tasks; an answer can be turned into an ADR draft or a spec change
  proposal with one action.

## Audit log {#audit}

**Available (phase 1):** recording of every write with a hash chain. *Planned (phase 3):* view, filters, export and
verification in the UI.

- Immutable record of every write: who (human or agent, for agents which token), what, when, before and after.
- Viewable per object in the UI, filterable per project and exportable as CSV or JSON.
- Append-only in the database, with a hash chain so tampering becomes detectable.

## Plans, tasks and coverage {#plans}

*Planned for phase 4.*

- A plan belongs to exactly one approved revision: a short implementation approach plus tasks.
- Tasks with linked requirements and criteria, dependencies, status (`Todo`, `In Progress`, `Blocked`,
  `In Review`, `Done`), assignee (human or agent), evidence (PR, commit, test run, other) and notes.
- **Stale marking:** when a new revision is approved, SpecHub marks the plan and every task whose requirements changed,
  and shows what changed.
- **Coverage view:** which requirements and criteria have no task yet, which are done and backed by evidence?

## Agent access {#agents}

*Planned for phase 5.* The MCP server is only a placeholder so far. Separate agent identities with tokens, a REST API with OpenAPI and an MCP server with the
context bundle – described in detail on [For agents](agents.html).

## Markdown export and import {#markdown}

**Available (phase 1) for specs**, *planned (phase 2) for decisions.*

Every spec – and later every decision – can be exported as a Markdown file with YAML front matter and imported again without
loss. The format is described on the concept page [Markdown exchange format](docs/format.html).

## Integrations and operations {#operations}

*Planned for phase 6.*

- **No** integrations with external systems in the first version. Azure DevOps, GitHub and Jira are meant to follow.
- Prepared: signed outgoing webhooks for events (spec approved, decision accepted, task status changed) and a clearly
  separated adapter interface – without half-finished adapters.
- Runs as containers: `docker compose up` is meant to start app, MCP server and database with sample data.
  Configuration via environment variables only, health and readiness endpoints, structured JSON logs without spec
  content or tokens.

## Compliance catalogs {#compliance}

*Planned for phase 7 (SPEC-2), after acceptance of SPEC-1.*

- Requirements at **organisation level** that apply across all projects – for example from regulation or internal
  policies.
- Projects **subscribe** to catalogs and map their controls to their own requirements (**statement of
  applicability**).
- When a new edition of a catalog appears, affected mappings are marked **stale**.
- Import and export in the **OSCAL** exchange format.
- Templates: **EU AI Act**, **BSI Grundschutz++** (CC BY-SA 4.0) and **NIST**. For **ISO/IEC 27001 and 42001** only a
  skeleton with control numbers and neutral short titles, without normative text.

## Deliberately out of scope {#non-goals}

- No agent scope with approval rights – not later either.
- No Git sync and no external integrations in the first version.
- No real-time collaborative editing of the same draft.
- No hosted multi-tenant SaaS operation.
