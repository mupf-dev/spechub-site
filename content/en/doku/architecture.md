---
title: Architecture decisions
summary: Overview of SpecHub's 20 ADRs – stack, data storage, sign-in, revisions, permissions, audit, MCP, integrations, API conventions, compliance catalogs and single-user mode.
group: technik
order: 10
quelle: ADR-1 to ADR-20
de: architektur
---
> Most decisions are still `Proposed`: reasoned assumptions that will be confirmed before or during implementation.
> Full texts: `docs/decisions/` in the [repository](https://github.com/mupf-dev/spechub).

## Architecture in one sentence

**One domain logic, three entry points:** a service layer (`core`) holds the domain model, permissions, Markdown
format and database access. On top sit the web application with REST API and the served UI, and the MCP server as a
separate entry point. One container image, two commands; PostgreSQL is the only data store.

## Overview

| ADR | Topic | Gist of the decision | Status |
|---|---|---|---|
| 1 | Markdown exchange format | strict structure with fixed headings and YAML front matter | Proposed |
| 2 | Repository and tooling | one repository with workspaces, Node.js LTS, TypeScript, Vitest, ESLint, Prettier | Proposed |
| 3 | HTTP and OpenAPI | Fastify with Zod schemas, OpenAPI generated from them | Proposed |
| 4 | Database | Kysely, versioned migrations, full-text search with `tsvector` and GIN | Proposed |
| 5 | Web UI | React, Vite, CodeMirror, typed message catalogue, light/dark, keyboard shortcuts | Proposed |
| 6 | Sign-in | OIDC with PKCE, server-side sessions, guarded development login, hashed agent tokens | Proposed |
| 7 | Revision model | immutable snapshots, stable IDs from counters, parallel drafts | Proposed |
| 8 | Permissions | actor model, permission matrix in the service layer only | Proposed |
| 9 | Audit log | append-only in the same transaction, hash chain | Proposed |
| 10 | Tenancy | one workspace per installation (assumption) | Proposed |
| 11 | MCP server | official TypeScript SDK, stateless Streamable HTTP, bearer tokens | Proposed |
| 12 | Integrations | outbox for domain events, signed webhooks, external references, adapter interface without adapters | Proposed |
| 13 | Test strategy | real PostgreSQL in unit and integration tests, end-to-end test with Playwright and an MCP client | Proposed |
| 14 | Standalone product | own repository; proven ideas are adopted, no foreign code | Accepted |
| 15 | Stale rules | when plans and tasks become stale and how they are rebased (assumption) | Proposed |
| 16 | API conventions | RFC 9457 with `code` and `hint`, cursor pagination, ETag/`If-Match` | Proposed |
| 17 | Compliance catalogs | catalogs at workspace level; projects subscribe to an approved edition and map controls to their requirements; new compliance manager role | Proposed |
| 18 | Catalog exchange | OSCAL JSON for importing and exporting catalogs and applicability, plus Markdown for reviews | Proposed |
| 19 | Licensing of catalog content | only redistributable content (EU AI Act, BSI Grundschutz++ under CC BY-SA 4.0, NIST) with attribution; for ISO/IEC 27001 and 42001 skeletons only, without normative text | Proposed |
| 20 | Single-user mode | project setting team or solo (admins only, audited); in solo mode the author may approve, unresolved comments and blocking questions become warnings that need a justified override; justification in the audit log; agents never approve | Proposed |

## Constraints

- TypeScript throughout, one repository.
- PostgreSQL as the only data store, schema changes only via versioned migrations.
- Runs as containers, configuration via environment variables only, no secrets in the repository.
- Tests are not weakened or removed to make them pass.
