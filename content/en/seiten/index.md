---
title: Home
summary: SpecHub – a self-hosted hub for spec-driven development. Approved specs, decisions, plans and tasks as the binding source for humans and AI agents. Early, feature-complete stage, testable self-hosted.
hero: ja
de: index
---
::: html
<section class="hero" aria-labelledby="hero-title">
  <div class="wrap hero-grid">
    <div>
      <p class="eyebrow">Self-hosted · Source available · Early, feature-complete stage</p>
      <h1 id="hero-title">Agents propose.<br><span class="hl">Humans approve.</span></h1>
      <p class="lead"><strong>SpecHub</strong> is meant to become the binding source for specs, architecture decisions, implementation plans and tasks – equally for humans in the web UI and for AI agents via REST API and MCP server. Every agent gets exactly the approved state, and every change is attributed to a human or an agent.</p>
      <div class="buttons">
        <a class="btn primary" href="features.html">Features and status</a>
        <a class="btn" href="roadmap.html">Roadmap and status</a>
        <a class="btn" href="https://github.com/mupf-dev/spechub" rel="noopener">Repository</a>
      </div>
      <ol class="flow" aria-label="Life cycle of a spec in short">
        <li><b>Draft</b></li><li>In Review</li><li><b>Approved</b></li><li>Plan &amp; tasks</li><li>Evidence</li>
      </ol>
    </div>
    <div class="hero-art">
      <svg class="art" viewBox="0 0 520 400" role="img" aria-labelledby="art-t art-d">
        <title id="art-t">A spec with revisions, approval and agent access</title>
        <desc id="art-d">A spec card with revision 2 in status Approved, listing requirements with stable IDs. On the right a human who approves and an agent that reads the context bundle via MCP and proposes a decision. Below, an audit log.</desc>
        <circle class="ring" cx="220" cy="170" r="130"/>
        <g class="float">
          <rect class="dev" x="60" y="36" width="300" height="200" rx="8"/>
          <rect class="dev-2" x="60" y="36" width="300" height="26" rx="8"/>
          <text class="t-strong" x="76" y="54">SPEC-12 · Revision 2</text>
          <rect class="dev-2" x="262" y="42" width="88" height="16" rx="3"/>
          <text x="306" y="54" text-anchor="middle" style="font-size: 11px">Approved</text>
          <text x="76" y="88" style="font-family: var(--mono); font-size: 12px">REQ-12.1  Must</text>
          <text x="76" y="106" style="font-family: var(--mono); font-size: 12px">  AC-12.1.1  Given … When … Then</text>
          <text x="76" y="130" style="font-family: var(--mono); font-size: 12px">REQ-12.2  Must   changed</text>
          <text x="76" y="148" style="font-family: var(--mono); font-size: 12px">  AC-12.2.1</text>
          <text x="76" y="172" style="font-family: var(--mono); font-size: 12px">REQ-12.4  Should new</text>
          <rect class="dev" x="76" y="190" width="268" height="32" rx="5" stroke-dasharray="5 4"/>
          <text x="88" y="211">immutable · change = new revision</text>
        </g>
        <path class="wire" d="M360 110 C400 110 400 90 430 90"/>
        <path class="wire" d="M360 150 C400 150 400 180 430 180"/>
        <path class="pulse" d="M360 110 C400 110 400 90 430 90"/>
        <path class="pulse p2" d="M360 150 C400 150 400 180 430 180"/>
        <rect class="dev" x="430" y="70" width="84" height="40" rx="5"/><circle class="led" cx="442" cy="90" r="3"/><text x="452" y="94">Human</text>
        <rect class="dev" x="430" y="160" width="84" height="40" rx="5" stroke-dasharray="4 3"/><circle class="led l2" cx="442" cy="180" r="3"/><text x="452" y="184">Agent</text>
        <rect class="dev-2" x="60" y="262" width="454" height="104" rx="6"/>
        <text class="t-strong" x="74" y="284">Audit-Log</text>
        <text x="74" y="304" style="font-family: var(--mono); font-size: 12px">agent:ci-bot   decision.proposed   ADR-7</text>
        <text x="74" y="322" style="font-family: var(--mono); font-size: 12px">agent:ci-bot   spec.approve        denied: human required</text>
        <text x="74" y="340" style="font-family: var(--mono); font-size: 12px">human:review  spec.approved       SPEC-12 r2</text>
        <text x="74" y="358" style="font-family: var(--mono); font-size: 12px">before/after · append-only · hash chain</text>
      </svg>
    </div>
  </div>
</section>

<div class="wrap stats-band">
  <ul class="stats" aria-label="Key facts">
    <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M3 12h4l3-8 4 16 3-8h4"/></svg></span><div><b>3 entry points</b><span>web UI, REST API and MCP server on one service layer</span></div></li>
    <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/></svg></span><div><b>0 approval rights</b><span>for agents – enforced server-side, not just in the UI</span></div></li>
    <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M5 4h14v16H5z"/><path d="M8 8h8M8 12h8M8 16h5"/></svg></span><div><b>1 call</b><span>gives agents the complete context bundle as Markdown</span></div></li>
    <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="4" y="4" width="16" height="16" rx="2"/><path d="M4 9h16M9 9v11"/></svg></span><div><b>Phases 1–6 done</b><span>early, feature-complete stage, testable self-hosted</span></div></li>
  </ul>
</div>

<section class="section" aria-labelledby="ui">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">The interface</p>
      <h2 id="ui">Every requirement shows who implements it and what proves it.</h2>
      <p>Spec, coverage, decisions, plan and open questions at a glance; clicking a requirement shows its criteria, tasks and evidence.</p>
    </div>
    <figure class="shot">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="../assets/img/ui/spec-dunkel.webp" width="1200" height="750">
        <img src="../assets/img/ui/spec-hell.webp" width="1200" height="750" decoding="async" alt="Spec view in SpecHub with fictional sample data: SPEC-1 approved in revision 2, revision 3 in review, coverage 86 percent of 29 requirements, 22 decisions, PLAN-1 marked stale, on the right the links of REQ-1.11 to acceptance criteria and a task.">
      </picture>
      <figcaption>Spec view – real interface (German UI, English available), fictional sample data. Light or dark follows your system setting.</figcaption>
    </figure>
  </div>
</section>

<section class="section" aria-labelledby="problem">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">The problem</p>
      <h2 id="problem">Requirements and decisions are scattered – agents work with stale context.</h2>
      <p>In agentic development, requirements and decisions live in chats, tickets and people's heads. Agents therefore get outdated or incomplete context, and later nobody can reconstruct why something was built the way it was. Teams working for regulated customers – critical infrastructure, financial sector – need traceability, human approval and a complete change log as the core, not as an add-on.</p>
    </div>
    <ul class="features">
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="5" y="11" width="14" height="10" rx="1"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg></span><h3>Approved means immutable</h3><p>An approved revision is never edited again. Every change creates a new revision that goes through review again.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><circle cx="9" cy="8" r="3"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><path d="M16 11l2 2 4-4"/></svg></span><h3>Agents propose, humans approve</h3><p>Agents read, work on tasks, propose decisions and spec changes and ask questions. Only a human can approve – enforced in the service layer.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M4 6h6v4H4zM14 6h6v4h-6zM9 15h6v4H9z"/><path d="M7 10v2h10v-2M12 12v3"/></svg></span><h3>Everything is traceable</h3><p>Requirement → acceptance criterion → task → evidence (PR, commit, test run) and decision ↔ affected requirements – navigable in both directions.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M8 8l-4 4 4 4M16 8l4 4-4 4M14 5l-4 14"/></svg></span><h3>Markdown is the content format</h3><p>Specs and decisions export losslessly as Markdown with YAML front matter and import again – the foundation for a later Git sync.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="6" rx="1"/><rect x="3" y="14" width="18" height="6" rx="1"/><path d="M7 7h.01M7 17h.01"/></svg></span><h3>One domain logic, three entry points</h3><p>Web UI, REST API and MCP server share one service layer with the same permission and validation rules. No logic exists in only one of them.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M9 3h6l1 4H8z"/><rect x="5" y="7" width="14" height="14" rx="2"/><path d="M9 12h6M9 16h4"/></svg></span><h3>Complete audit log</h3><p>Every write with actor (human, or agent including token), timestamp, before and after – immutable, filterable and exportable.</p></li>
    </ul>
  </div>
</section>

<section class="section alt" aria-labelledby="flow">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">How it is meant to work</p>
      <h2 id="flow">From draft to evidenced result.</h2>
      <p>The core flow – and at the same time the nine-step acceptance test, which now runs automatically against a fresh installation.</p>
    </div>
    <ol class="steps">
      <li><h3>Specify</h3><p>A human creates a spec with requirements and acceptance criteria, each with a stable ID, and submits it for review.</p></li>
      <li><h3>Review and approve</h3><p>Reviewers comment on sections, requirements or criteria. Once all comments are resolved, a maintainer approves – not the author.</p></li>
      <li><h3>Plan</h3><p>A plan with tasks is bound to exactly the approved revision. The coverage view shows requirements without a task.</p></li>
      <li><h3>Implement</h3><p>An agent fetches the context bundle via MCP, claims a task, proposes decisions, asks questions and attaches evidence.</p></li>
      <li><h3>Change</h3><p>A new revision is approved; affected tasks are marked stale and the diff view shows the change.</p></li>
    </ol>
  </div>
</section>

<section class="section" aria-labelledby="two-sides">
  <div class="wrap split">
    <div>
      <p class="eyebrow">For humans</p>
      <h2 id="two-sides" class="h2-plain">A factual, dense UI for review and approval.</h2>
      <p class="muted-lead">The web UI is meant for teams who write, review and own specs. German UI first, prepared for further languages.</p>
      <ul class="checks">
        <li><strong>Markdown editor</strong> with preview, light and dark mode, keyboard-operable</li>
        <li><strong>Diff</strong> between two revisions at the level of sections, requirements and criteria</li>
        <li><strong>Anchored comments</strong> with replies and resolved state</li>
        <li><strong>OIDC sign-in</strong> (target: Microsoft Entra ID) with roles per project</li>
        <li><strong>“Copy context for agents”</strong> – the same bundle agents receive via MCP</li>
      </ul>
    </div>
    <div>
      <p class="eyebrow">For agents</p>
      <h2 class="h2-plain">Tools for workflows, not for tables.</h2>
      <p class="muted-lead">The MCP server offers tools shaped around agent workflows. Every description says when to use the tool and what it does not do.</p>
      <ul class="checks">
        <li><strong>get_context_bundle</strong> – task, requirements, criteria, decisions and answers in one Markdown document</li>
        <li><strong>get_spec</strong> returns the latest approved revision by default</li>
        <li><strong>propose_decision / propose_spec_change</strong> – proposals, never approvals</li>
        <li><strong>Errors with a way out</strong>: “Approval requires a human; request a review instead”</li>
      </ul>
      <p class="note">More: <a href="agents.html">SpecHub for agents</a>.</p>
    </div>
  </div>
</section>

<section class="section cta" aria-labelledby="status-cta">
  <div class="wrap">
    <div>
      <p class="eyebrow">Status: December 2026</p>
      <h2 id="status-cta">Early, feature-complete stage – phases 1 to 6 are complete.</h2>
      <p>With <code>docker compose up</code> you can already run: projects with roles and OIDC sign-in, specs with immutable revisions, stable IDs and diff, decisions (ADRs) with life cycle and per-requirement traceability, full-text search, review with named reviewers, anchored comments and approval gate, open questions, plans and tasks with evidence, stale marking and coverage view, single-user mode, agent identities with tokens, the MCP server with 15 tools and the context bundle, lossless Markdown export/import, and the audit log with view, export and hash-chain verification – signed webhooks, hardening and operations documentation – backed by 586 tests plus 101 web UI tests. The nine-step acceptance flow runs automatically on a fresh installation, plus a click-through check of the UI in a browser. Compliance catalogs come next. Early, feature-complete stage, testable self-hosted. SpecHub is itself built spec-driven: its own spec is the first use case.</p>
