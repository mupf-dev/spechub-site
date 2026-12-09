---
title: Features
summary: What SpecHub is meant to do – specs with revisions, requirements with stable IDs, decisions, plans and tasks, review and approval, audit log, traceability and Markdown exchange. All planned, not yet available.
toc: ja
de: funktionen
---
> **Status:** December 2026. Every feature on this page is **planned** and described in the specification, but
> **not yet available**. The [roadmap](roadmap.html) shows in which phase it is built.

SpecHub organises content as **workspace → project → specs, decisions and plans**. Every project has a short key,
and all objects get stable, readable IDs that are never reused.

## Specs with immutable revisions {#specs}

*Planned for phase 1.*

- Stable per-project ID (`SPEC-12`), title, owner, tags.
- Fixed sections: context and problem, goals, non-goals, requirements, acceptance criteria, constraints (technical,
  regulatory), open questions.
- Numbered revisions with statuses `Draft` → `In Review` → `Approved` → `Superseded`, plus `Rejected`; the spec
  itself can be `Archived`.
- An approved revision is never modified. Any attempt to change it – via UI, REST or MCP – is rejected with a hint on
  how to create a new revision.
- Diff between any two revisions at the level of sections and of individual requirements and criteria.

## Requirements and acceptance criteria {#requirements}

*Planned for phase 1.*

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

*Planned for phase 3 (foundation from phase 1).*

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

*Planned for phase 5.* Separate agent identities with tokens, a REST API with OpenAPI and an MCP server with the
context bundle – described in detail on [For agents](agents.html).

## Markdown export and import {#markdown}

*Planned for phase 1 (specs) and phase 2 (decisions).*

Every spec and every decision can be exported as a Markdown file with YAML front matter and imported again without
loss. The format is described on the concept page [Markdown exchange format](docs/format.html).

## Integrations and operations {#operations}

*Planned for phase 6.*

- **No** integrations with external systems in the first version. Azure DevOps, GitHub and Jira are meant to follow.
- Prepared: signed outgoing webhooks for events (spec approved, decision accepted, task status changed) and a clearly
  separated adapter interface – without half-finished adapters.
- Runs as containers: `docker compose up` is meant to start app, MCP server and database with sample data.
  Configuration via environment variables only, health and readiness endpoints, structured JSON logs without spec
  content or tokens.

## Deliberately out of scope {#non-goals}

- No agent scope with approval rights – not later either.
- No Git sync and no external integrations in the first version.
- No real-time collaborative editing of the same draft.
- No hosted multi-tenant SaaS operation.
