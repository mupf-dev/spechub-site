---
title: Features
summary: What SpecHub does and is meant to do – available are specs with immutable revisions, stable IDs, diff, decisions, traceability, search, review and approval, open questions, plans and tasks with coverage, single-user mode, agent access via REST and MCP with context bundle, webhooks, Markdown export/import, audit log and OIDC; compliance catalogs are planned.
toc: ja
de: funktionen
---
> **Status:** December 2026 – early, feature-complete stage, testable self-hosted (`docker compose up`). Sections marked
> **Available** are implemented and tested, **In progress** is being built; everything marked **Planned** is described in the specification
> but not implemented yet. The [roadmap](roadmap.html) shows in which phase it is built.

SpecHub organises content as **workspace → project → specs, decisions and plans**. Every project has a short key,
and all objects get stable, readable IDs that are never reused.

::: html
<div class="shot-grid">
    <figure class="shot">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="../assets/img/ui/projekt-dunkel.webp" width="1200" height="750">
        <img src="../assets/img/ui/projekt-hell.webp" width="1200" height="750" loading="lazy" decoding="async" alt="Project overview with fictional sample data: 2 specs, 28 decisions, 1 plan with one stale task, 1 open question, below the spec list with status.">
      </picture>
      <figcaption>Project overview with key figures and spec list.</figcaption>
    </figure>
    <figure class="shot">
      <picture>
        <img src="../assets/img/ui/plan-hell.webp" width="1200" height="750" loading="lazy" decoding="async" alt="Plan PLAN-1 with fictional sample data: notice that the plan is based on revision 1 and TASK-5 is stale, below tasks in columns open, in progress, blocked, in review and done with linked requirements.">
      </picture>
      <figcaption>Plan with a stale task after a new spec revision.</figcaption>
    </figure>
    <figure class="shot">
      <picture>
        <img src="../assets/img/ui/diff-hell.webp" width="1200" height="750" loading="lazy" decoding="async" alt="Comparison of SPEC-1 revision 1 and 2: REQ-1.12 changed, old and new text side by side.">
      </picture>
      <figcaption>Comparison of two revisions at requirement level.</figcaption>
    </figure>
</div>
:::

## Projects, roles and sign-in {#projects}

**Available (phase 1).**

- Projects with a short key, members and roles (Admin, Maintainer, Contributor, Reader).
- OIDC sign-in (target: Microsoft Entra ID). A development login can only be enabled in development; in production
  configuration the server refuses to start.
- REST API under `/api/v1` with an OpenAPI description – complete since phase 5, see [For agents](agents.html#rest).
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
- Review and approval with named reviewers, comments and approval gate: see [Review](#review).

## Requirements and acceptance criteria {#requirements}

**Available (phase 1).**

- Requirements are objects of their own with a stable ID (`REQ-12.3`), priority Must/Should/Could and Markdown
  text. The ID stays the same across revisions even when the text changes.
- Acceptance criteria (`AC-12.3.1`) belong to exactly one requirement. Given/When/Then is recommended but not
  enforced – the UI only shows a hint.

## Decisions (ADRs) {#decisions}

**Available (phase 2).** Only humans can accept or reject.

- Sequential number per project (`ADR-7`), status `Proposed` → `Accepted` | `Rejected`, later `Superseded` with a
  link to the superseding decision.
- Fields: context, considered options with pros and cons, decision, consequences, decider, date.
- Linked to specs and individual requirements, project-wide or spec-specific.
- Origin is recorded: proposed by a human or an agent; for agents including the task in which the decision arose.

## Traceability and search {#traceability}

**Available (phases 2 and 4).**

- Decision ↔ spec or requirement in both directions; a traceability view per requirement.
- Full-text search across specs, requirements and decisions using PostgreSQL built-in features.
- External references (system, type, URL, external ID) on specs (phase 2) and tasks (phase 4) to prepare later
  integrations.
- The chain requirement → acceptance criterion → task → evidence is complete (phase 4).

## Review, approval and open questions {#review}

**Available (phase 3).**

- Review request on a revision with named reviewers.
- Comments anchored at a section, a requirement or a criterion; can be answered and resolved.
- Configurable per project: number of required approvals and whether the author may approve. Default: one approval,
  not by the author.
- Approval only with no unresolved comments and no open **blocking** questions – and only by humans with the
  Maintainer or Admin role.
- Open questions with answers, optionally blocking; an answer can be turned into an ADR draft or a spec change
  proposal with one action. Questions on tasks: **Available (phase 4).**

## Audit log {#audit}

**Available (phases 1–3):** recording with hash chain, audit view with filters, export, hash-chain verification and
history per object – since phase 4 also for plans and tasks.

- Immutable record of every write: who (human or agent, for agents which token), what, when, before and after.
- Viewable per object in the UI, filterable per project and exportable as CSV or JSON.
- Append-only in the database, with a hash chain so tampering becomes detectable.

## Plans, tasks and coverage {#plans}

**Available (phase 4).**

- A plan belongs to exactly one approved revision: a short implementation approach plus tasks.
- Tasks with linked requirements and criteria, dependencies, status (`Todo`, `In Progress`, `Blocked`,
  `In Review`, `Done`), assignee (human or agent), evidence (PR, commit, test run, other) and notes. Dependencies are
  checked for cycles; “Done” requires evidence.
- **Stale marking:** when a new revision is approved, SpecHub marks the plan and every task whose requirements changed,
  shows what changed and lets you rebase onto the new revision.
- **Coverage view:** which requirements and criteria are not covered, covered, done or backed by evidence?

## Single-user mode {#single-user}

**Available.**

- For solo users: whoever works on a project alone can approve their own specs.
- Open items that would otherwise block an approval can be overridden with a justification; the justification is
  recorded in the audit log.
- Agents can never approve or override – not in single-user mode either.

## Agent access {#agents}

**Available (phase 5).** Agent identities with scope `read` or `propose` per project, tokens stored only as hashes,
with expiry and individually revocable; complete REST API with bearer tokens and OpenAPI; the MCP server with 15
tools and the context bundle, also as “copy context for agents” in the UI. There are deliberately no tools for
approving or accepting. Details on [For agents](agents.html).

## Links at a glance {#links}

**Available.**

- Links appear as chips with title and status, with preview cards.
- A fixed “Links” panel on every requirement, decision and task.
- The ADR page shows what a decision **affects** and what **impact** it has.
- In search, a key such as `REQ-12.3` or `ADR-7` jumps straight to the object.
- *Later:* a matrix view.

## Markdown export and import {#markdown}

**Available (phases 1 and 2)** for specs and decisions.

Every spec and every decision can be exported as a Markdown file with YAML front matter and imported again without
loss. The format is described on the concept page [Markdown exchange format](docs/format.html).

## Integrations and operations {#operations}

**Available (phase 6).**

- **Webhooks** per project, signed with HMAC-SHA256, retried for up to 24 hours. Events: spec approved, revision
  submitted, decision accepted or rejected, task status changed.
- **Adapter interface** for later integrations. There are explicitly no adapters for Azure DevOps, GitHub or Jira yet;
  they are planned for later.
- **Hardening:** content security policy, HSTS, rate limits; webhooks are never delivered into the internal network.
- **Runs as containers:** `docker compose up` starts app, MCP server and database. Configuration via environment
  variables only, health and readiness endpoints, structured JSON logs without spec content or tokens. Operations
  documentation is in the repository.
- **Sample data:** with `SEED_SAMPLE_DATA=true` the first start imports SpecHub's own specs and ADRs into the project
  `SPECHUB`; the acceptance test checks that they are exported again byte for byte.

## Compliance catalogs {#compliance}

*Planned – phase 7 (SPEC-2) is next.*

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
