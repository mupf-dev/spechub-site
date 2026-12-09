---
title: Roadmap
summary: Status and phases of SpecHub – phases 0 to 6 are done, phase 7 with compliance catalogs is next; later a matrix view, OAuth for MCP and integrations.
toc: ja
de: roadmap
---
SpecHub is built **in phases**. Each phase is meant to run and be tested before the next one starts. The project
works spec-driven itself: specification, decisions and plan live in the
[repository](https://github.com/mupf-dev/spechub) and will finally be imported into SpecHub as sample data.

> **Status:** December 2026. Early, feature-complete stage, testable self-hosted (`docker compose up`). No dates are
> given on purpose.

::: html
<ol class="rm-phases" aria-label="Phases of SpecHub" style="counter-reset: rmp -1">
<li class="done"><span class="n">Phase</span><strong>Spec, decisions, plan</strong><span class="status-ok">Done</span><p>Specification with 27 requirements, 16 ADRs, plan with tasks per requirement.</p></li>
<li class="done"><span class="n">Phase</span><strong>Skeleton and specs</strong><span class="status-ok">Done</span><p>Data model, sign-in, projects, specs with revisions, Markdown export/import, audit log; 173 tests.</p></li>
<li class="done"><span class="n">Phase</span><strong>Decisions and traceability</strong><span class="status-ok">Done</span><p>ADRs, links, search, external references.</p></li>
<li class="done"><span class="n">Phase</span><strong>Review and audit</strong><span class="status-ok">Done</span><p>Review and approval, open questions, audit log.</p></li>
<li class="done"><span class="n">Phase</span><strong>Plans and tasks</strong><span class="status-ok">Done</span><p>Tasks, stale marking, coverage view.</p></li>
<li class="done"><span class="n">Phase</span><strong>Agent access</strong><span class="status-ok">Done</span><p>Agent identities, REST API with OpenAPI, MCP server, context bundle.</p></li>
<li class="done"><span class="n">Phase</span><strong>Operations and hardening</strong><span class="status-ok">Done</span><p>Webhooks, adapter interface, sample data, hardening, operations docs.</p></li>
<li class="next"><span class="n">Phase</span><strong>Compliance catalogs</strong><span class="status-run">Next</span><p>Organisation-wide requirements, statement of applicability, OSCAL (SPEC-2).</p></li>
</ol>
:::

## Phase 0 – specification, decisions, plan {#phase-0}

<span class="status-ok">Done</span>

- The specification **SPEC-1** derives goals, non-goals, 27 requirements with acceptance criteria and constraints from
  the product brief – in the same Markdown format SpecHub will later export.
- **16 architecture decisions** (ADR-1 to ADR-16; now 20) record open technical questions and assumptions; an overview is on
  [Architecture decisions](docs/architecture.html).
- The **plan** assigns tasks to each phase, each referencing requirement IDs.

## Phase 1 – skeleton, data model, sign-in, specs {#phase-1}

<span class="status-ok">Done</span>

All tasks of the phase are done; 173 automated tests run against a real PostgreSQL database. `docker compose up`
starts the application with its database. Implemented:

- Repository skeleton, configuration via environment variables, JSON logs, health and readiness endpoints
- Database schema with versioned migrations
- Actor model, permission matrix and a uniform error model
- OIDC sign-in, sessions, a guarded development login
- Projects with members and roles
- Specs with drafts, revisions, statuses and stable IDs; diff between revisions
- Markdown format for specs and ADRs with round-trip tests, export and import
- First web UI: sign-in, projects, spec list and detail, editor with preview, diff view
- Audit entries for all writes of this phase, with hash chain
- REST API with OpenAPI description for all features of this phase

The MCP server was only a placeholder in this phase; it was built in phase 5.

## Phase 2 – decisions, links, traceability, search {#phase-2}

<span class="status-ok">Done</span>

ADR life cycle with options, superseding and origin; links between decisions, specs and requirements in both
directions; ADR export and import; full-text search; external references on specs.

## Phase 3 – review and approval, questions, audit log {#phase-3}

<span class="status-ok">Done</span>

Review requests with named reviewers, anchored comments, per-project approval rules, the approval gate (open comments,
blocking questions, author rule, humans only), questions that can become an ADR draft or change proposal, and the
audit view with filters, export, hash-chain verification and history per object.

After phase 3, 380 automated tests run against a real PostgreSQL database, plus 40 web UI tests.

## Phase 4 – plans, tasks, stale marking, coverage {#phase-4}

<span class="status-ok">Done</span>

Plans bound to approved revisions, tasks with links, dependencies (with cycle check), assignees and evidence (“done”
only with evidence); stale marking on a new approval, showing the change and rebasing onto the new revision; coverage
view; questions and external references on tasks; history for plans and tasks. This completes the chain requirement → task → evidence.

After phase 4, 478 automated tests run against a real PostgreSQL database, plus 67 web UI tests.

### Single-user mode {#single-user}

<span class="status-ok">Done</span>

Solo users approve their own specs (ADR-20); open items can be overridden with a justification that is recorded in the audit
log. Agents never can.

## Phase 5 – agents, REST API, OpenAPI, MCP, context bundle {#phase-5}

<span class="status-ok">Done</span>

Agent identities with tokens and scopes, a complete REST API with OpenAPI, the MCP server with all tools and helpful
error messages (15 tools, deliberately none for approving), and the context bundle in service, REST, MCP and UI.
Details: [For agents](agents.html).

After phase 5, 540 automated tests run, plus 84 web UI tests – including an automated acceptance test covering all
nine steps of the brief.

### Link views {#link-views}

<span class="status-ok">Done</span>

Chips with title and status, preview cards, a fixed “Links” panel per requirement, ADR and task, “affects” and
“impact” on the ADR page, jump by key in search.

## Phase 6 – webhooks, operations, hardening {#phase-6}

<span class="status-ok">Done</span>

Signed webhooks (HMAC-SHA256) with retries for up to 24 hours, configurable per project; adapter interface without
adapters; hardening with CSP, HSTS, rate limits and protection against webhook calls into the internal network;
operations documentation; sample data: with `SEED_SAMPLE_DATA=true` the first start imports SpecHub's own specs (2) and
decisions (20 ADRs) into the project `SPECHUB`, and the acceptance test checks that they are exported again
byte for byte.

After phase 6, 586 automated tests run, plus 101 web UI tests. The nine-step acceptance flow of the brief runs
automatically on a fresh `docker compose up` installation, complemented by a click-through check of the UI in a
browser.

## Phase 7 – compliance catalogs {#phase-7}

<span class="status-run">Next</span>

Described in the second specification **SPEC-2**:

- Requirements at **organisation level** that apply across projects (workspace level, ADR-17).
- Projects **subscribe** to catalogs in an approved edition and map their controls to their requirements
  (**statement of applicability**).
- New editions of a catalog lead to a **“stale”** notice on the affected mappings.
- **OSCAL** as exchange format for import and export (ADR-18).
- Templates for the **EU AI Act**, **BSI Grundschutz++** (CC BY-SA 4.0) and **NIST**. For **ISO/IEC 27001 and
  42001** only a skeleton without normative text; users add the wording from their own licensed copy (ADR-19).

## Later {#later}

<span class="status-plan">Planned</span>

- Matrix view of links
- OAuth for the MCP server (bearer tokens so far)
- Integrations, for example with Azure DevOps, GitHub and Jira, via the adapter interface

## Acceptance {#acceptance}

The following flow runs as an automated test against a fresh installation.
SpecHub is done when a nine-step flow runs on a fresh installation with `docker compose up`: create a spec and submit
it for review, comment and approve (not by the author), a plan with a coverage gap, an agent works on a task via MCP,
the agent's approval attempt is refused, a human accepts the decision, a new revision marks the affected task stale,
the audit log shows every step with the right actor, and export plus import yield identical content.
