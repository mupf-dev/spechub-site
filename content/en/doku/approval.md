---
title: Permissions, approval and audit
summary: Roles for humans, scopes for agents, the approval gate and the immutable audit log with hash chain.
group: konzept
order: 20
quelle: SPEC-1, ADR-6, ADR-8, ADR-9
de: freigabe
---
> Status: actors, roles, OIDC sign-in, the approval gate and the audit log with view, export and hash-chain
> verification are implemented (phases 1 to 3); agent tokens are planned (phase 5).

## Actors

Every call into the service layer carries an **actor**: a human (user) or an agent (agent plus the token used).
Permissions are checked in the service layer only; web UI, REST and MCP decide nothing on their own.

## Permission matrix (per project)

| Action | Reader | Contributor | Maintainer | Admin | Agent `read` | Agent `propose` |
|---|---|---|---|---|---|---|
| read | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| create/edit draft, comment, ask question | – | ✓ | ✓ | ✓ | – | ✓ (own drafts) |
| request review | – | ✓ | ✓ | ✓ | – | ✓ |
| propose ADR | – | ✓ | ✓ | ✓ | – | ✓ |
| approve revision, accept/reject ADR | – | – | ✓ | ✓ | – | – |

## Approval gate

A revision can only be approved if

- the actor is a **human** with the Maintainer or Admin role,
- **no comment** is unresolved and **no blocking question** is open,
- the project rule is met (default: one approval, not by the author),
- the draft is based on the **latest approved revision**.

If a condition fails, the error carries a stable code and the right next step.

In **single-user mode** (in progress) solo users will be able to approve their own work and override open items with
a justification that is recorded in the audit log. This never applies to agents.

## Sign-in

- Humans: generic OIDC with authorization code flow and PKCE (target environment Microsoft Entra ID), server-side
  sessions with idle and absolute timeouts.
- A development login can be enabled via environment variable; in production configuration the server refuses to
  start.
- Agents: tokens are stored only as hashes, have a mandatory expiry (at most 365 days) and can be revoked
  individually.

## Audit log

- Every write creates an entry in the **same transaction**: timestamp, project, actor (for agents with token), action,
  object, state before and after.
- The table is **append-only**: updates, deletes and truncation are refused by the database.
- Each entry references its predecessor via SHA-256 (**hash chain**); a verify function detects tampering.
- View per object, project-wide filter, export as CSV or JSON.
- Logs contain neither spec content nor tokens.
