---
title: For agents
summary: How AI agents work with SpecHub – separate identities with tokens, scopes read and propose, REST API, an MCP server with 15 workflow tools and the context bundle. Available since phase 5.
toc: ja
de: agenten
---
> **Status:** December 2026. Agent access is **available (phase 5)**: agent identities, the complete REST API,
> the MCP server and the context bundle. Early, feature-complete stage, testable self-hosted.

## Principle: agents propose, humans approve {#principle}

In SpecHub, agents are full participants – with clear limits. They may read, work on tasks, propose decisions and
spec changes and ask questions. **Approvals** – approving a spec revision, accepting a decision – can only be given by
a human. The service layer checks this on every call, whether it comes via web UI, REST or MCP.

## Setup {#setup}

An admin creates an agent identity with scope `read` or `propose` in the project and issues a token. The MCP server
is reachable at `/mcp` on your own instance, for example for Claude Code:

```sh
claude mcp add --transport http spechub https://<your-instance>/mcp --header "Authorization: Bearer <TOKEN>"
```

`<your-instance>` and `<TOKEN>` are placeholders: SpecHub is self-hosted, there is no public instance.

## Identities, tokens and scopes {#identities}

- Agents are **separate identities** with API tokens, not disguised user accounts.
- Per project, one of two scopes:

| Scope | May |
|---|---|
| `read` | read, search, fetch context bundles |
| `propose` | additionally claim and update tasks, attach evidence, propose decisions and spec changes, ask questions, edit own drafts, request reviews |

- There is no scope with approval rights – not even as a configuration option.
- Tokens are stored hashed only, have a mandatory expiry and can be revoked individually.
- The audit log records for every action which agent acted with which token.

## MCP server {#mcp}

A remote MCP server over **Streamable HTTP**, authenticated with the same agent token as the REST API. The tools are
built on the official TypeScript SDK and shaped around workflows rather than mirroring REST endpoints one to one. The 15 tools:

| Tool | Purpose |
|---|---|
| `list_projects` | list projects the token can access |
| `search` | full-text search across specs, decisions and tasks |
| `get_spec` | read a spec – by default the latest **approved** revision; drafts only on explicit request and clearly marked as not approved |
| `list_decisions`, `get_decision` | list and read decisions (ADRs) |
| `get_context_bundle` | the context bundle for a task or spec (see below) |
| `list_tasks`, `claim_task` | find and claim tasks |
| `update_task`, `add_task_evidence` | maintain status and notes, attach evidence (PR, commit, test run) |
| `propose_decision` | create an ADR in status `Proposed` |
| `propose_spec_change` | create a change proposal or draft revision – never changes an approved revision |
| `ask_question`, `list_open_questions` | ask questions, optionally blocking, and list open ones |
| `request_review` | request a review – the way to go when an approval is needed |

There are **deliberately no** tools for approving or accepting.

Every tool description explains **when** to use the tool and **what it does not do**. Error messages tell the agent
what to do instead, for example:

```text
HUMAN_APPROVAL_REQUIRED – approval requires a human.
Hint: request a review instead.
```

## The context bundle {#context-bundle}

`get_context_bundle` is the most important tool. For a task or a spec it returns **a single Markdown document** that
an agent can use as its working basis without further calls:

1. **Header** with spec ID, revision, approval date – and a clear warning if the task is marked stale.
2. **The task** with its linked requirements and acceptance criteria verbatim.
3. **Relevant sections** of the approved revision: context, non-goals, constraints.
4. **All accepted decisions** related to these requirements, plus all project-wide decisions.
5. **Answered questions** related to them.

Schematically:

```text
# Context: SPEC-12 revision 2 (approved 2026-…) · task T-4
> Warning: task is stale – REQ-12.2 changed in revision 2.

## Task T-4: …
### REQ-12.2 [Must] …
#### AC-12.2.1 Given … When … Then …

## Context and Problem · Non-Goals · Constraints
…
## Decisions: ADR-3 (project-wide), ADR-7 (REQ-12.2)
…
## Answered questions
…
```

The same bundle is available in the web UI as **“Copy context for agents”** and via the REST API, so humans and
agents see exactly the same working basis.

## REST API {#rest}

*Fully available since phase 5; agents authenticate with bearer tokens, OpenAPI covers all response formats.*

- Versioned under `/api/v1`, covering the full functionality of the UI.
- OpenAPI description generated from code, served at a fixed URL.
- Uniform error format (RFC 9457 problem details with a stable `code` and a `hint`), cursor pagination, optimistic
  locking via ETag and `If-Match`.
- Readable keys in URLs, for example `/api/v1/projects/SPECHUB/specs/SPEC-1`.

## A typical agent flow {#flow}

From the acceptance test, which runs automatically against a fresh installation:

1. The agent connects via MCP with a `propose` token.
2. It fetches the context bundle for a task and claims it.
3. It proposes a decision, asks a question and attaches evidence.
4. It sets the task to `In Review`.
5. If it tries to approve the spec or accept the decision, MCP and REST refuse – with a message naming the right way.
6. A human accepts the decision; from then on it appears in the context bundle.
