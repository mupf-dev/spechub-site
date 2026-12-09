---
title: Roadmap
summary: Status and phases of SpecHub – phase 0 (specification, decisions, plan) is done, phase 1 is in progress, phases 2 to 6 are planned.
toc: ja
de: roadmap
---
SpecHub is built **in phases**. Each phase is meant to run and be tested before the next one starts. The project
works spec-driven itself: specification, decisions and plan live in the
[repository](https://github.com/mupf-dev/spechub) and will finally be imported into SpecHub as sample data.

> **Status:** December 2026. There is **no usable release yet**. No dates are given on purpose.

::: html
<ol class="rm-phases" aria-label="Phases of SpecHub" style="counter-reset: rmp -1">
<li class="done"><span class="n">Phase</span><strong>Spec, decisions, plan</strong><span class="status-ok">Done</span><p>Specification with 27 requirements, 16 ADRs, plan with tasks per requirement.</p></li>
<li class="run"><span class="n">Phase</span><strong>Skeleton and specs</strong><span class="status-run">In progress</span><p>Data model, sign-in, projects, specs with revisions, Markdown export/import.</p></li>
<li><span class="n">Phase</span><strong>Decisions and traceability</strong><span class="status-plan">Planned</span><p>ADRs, links, search, external references.</p></li>
<li><span class="n">Phase</span><strong>Review and audit</strong><span class="status-plan">Planned</span><p>Review and approval, open questions, audit log.</p></li>
<li><span class="n">Phase</span><strong>Plans and tasks</strong><span class="status-plan">Planned</span><p>Tasks, stale marking, coverage view.</p></li>
<li><span class="n">Phase</span><strong>Agent access</strong><span class="status-plan">Planned</span><p>Agent identities, REST API with OpenAPI, MCP server, context bundle.</p></li>
<li><span class="n">Phase</span><strong>Operations and hardening</strong><span class="status-plan">Planned</span><p>Webhooks, operations docs, sample data, hardening, acceptance test.</p></li>
</ol>
:::

## Phase 0 – specification, decisions, plan {#phase-0}

<span class="status-ok">Done</span>

- The specification **SPEC-1** derives goals, non-goals, 27 requirements with acceptance criteria and constraints from
  the product brief – in the same Markdown format SpecHub will later export.
- **16 architecture decisions** (ADR-1 to ADR-16) record open technical questions and assumptions; an overview is on
  [Architecture decisions](docs/architecture.html).
- The **plan** assigns tasks to each phase, each referencing requirement IDs.

## Phase 1 – skeleton, data model, sign-in, specs {#phase-1}

<span class="status-run">In progress</span>

- Repository skeleton, configuration via environment variables, JSON logs, health and readiness endpoints
- Database schema with versioned migrations
- Actor model, permission matrix and a uniform error model
- OIDC sign-in, sessions, a guarded development login
- Projects with members and roles
- Specs with drafts, revisions, statuses and stable IDs; diff between revisions
- Markdown format for specs and ADRs with round-trip tests, export and import
- First web UI: sign-in, projects, spec list and detail, editor with preview, diff view
- Audit entries for all writes of this phase

## Phase 2 – decisions, links, traceability, search {#phase-2}

<span class="status-plan">Planned</span>

ADR life cycle with options, superseding and origin; links between decisions, specs and requirements in both
directions; ADR export and import; full-text search; external references on specs.

## Phase 3 – review and approval, questions, audit log {#phase-3}

<span class="status-plan">Planned</span>

Review requests with named reviewers, anchored comments, per-project approval rules, the approval gate (open comments,
blocking questions, author rule, humans only), questions that can become an ADR draft or change proposal, and the
audit view with filters, export and hash-chain verification.

## Phase 4 – plans, tasks, stale marking, coverage {#phase-4}

<span class="status-plan">Planned</span>

Plans bound to approved revisions, tasks with links, dependencies (with cycle check), assignees and evidence; stale
marking on a new approval including a flow to rebase onto the new revision; coverage view.

## Phase 5 – agents, REST API, OpenAPI, MCP, context bundle {#phase-5}

<span class="status-plan">Planned</span>

Agent identities with tokens and scopes, a complete REST API with OpenAPI, the MCP server with all tools and helpful
error messages, and the context bundle in service, REST, MCP and UI. Details: [For agents](agents.html).

## Phase 6 – webhooks, operations, sample data, hardening {#phase-6}

<span class="status-plan">Planned</span>

Signed webhooks with retry and delivery log, adapter interface, operations documentation (configuration, OIDC with
Entra ID, backup, roles), import of SpecHub's own spec and ADRs as sample data, hardening (rate limits, security
headers, log redaction, dependency audit) and an automated acceptance test on a fresh installation.

## Acceptance {#acceptance}

SpecHub is done when a nine-step flow runs on a fresh installation with `docker compose up`: create a spec and submit
it for review, comment and approve (not by the author), a plan with a coverage gap, an agent works on a task via MCP,
the agent's approval attempt is refused, a human accepts the decision, a new revision marks the affected task stale,
the audit log shows every step with the right actor, and export plus import yield identical content.
