---
title: Start
summary: SpecHub – ein selbst gehosteter Hub für spec-driven Development. Freigegebene Specs, Entscheidungen, Pläne und Tasks als verbindliche Quelle für Menschen und KI-Agenten. Früher, vollständiger Funktionsstand, selbst gehostet testbar.
hero: ja
---
::: html
<section class="hero" aria-labelledby="hero-titel">
  <div class="wrap hero-grid">
    <div>
      <p class="eyebrow">Self-Hosted · Source Available · Früher, vollständiger Funktionsstand</p>
      <h1 id="hero-titel">Agenten schlagen vor.<br><span class="hl">Menschen geben frei.</span></h1>
      <p class="lead"><strong>SpecHub</strong> soll die verbindliche Quelle für Specs, Architekturentscheidungen, Umsetzungspläne und Tasks werden – gleichwertig für Menschen in der Web-Oberfläche und für KI-Agenten über REST-API und MCP-Server. Jeder Agent bekommt genau den freigegebenen Stand, jede Änderung ist einem Menschen oder Agenten zugeordnet.</p>
      <div class="buttons">
        <a class="btn primary" href="funktionen.html">Funktionen und Stand</a>
        <a class="btn" href="roadmap.html">Roadmap und Stand</a>
        <a class="btn" href="https://github.com/mupf-dev/spechub" rel="noopener">Repository</a>
      </div>
      <ol class="flow" aria-label="Lebenszyklus einer Spec in Kurzform">
        <li><b>Draft</b></li><li>In Review</li><li><b>Approved</b></li><li>Plan &amp; Tasks</li><li>Nachweis</li>
      </ol>
    </div>
    <div class="hero-art">
      <svg class="art" viewBox="0 0 520 400" role="img" aria-labelledby="art-t art-d">
        <title id="art-t">Eine Spec mit Revisionen, Freigabe und Agentenzugang</title>
        <desc id="art-d">Eine Spec-Karte mit Revision 2 im Status Approved, darunter Anforderungen mit stabilen IDs. Links ein Mensch, der freigibt, rechts ein Agent, der über MCP das Kontextpaket liest und eine Entscheidung vorschlägt. Darunter ein Audit-Log.</desc>
        <circle class="ring" cx="220" cy="170" r="130"/>
        <g class="float">
          <rect class="dev" x="60" y="36" width="300" height="200" rx="8"/>
          <rect class="dev-2" x="60" y="36" width="300" height="26" rx="8"/>
          <text class="t-strong" x="76" y="54">SPEC-12 · Revision 2</text>
          <rect class="dev-2" x="262" y="42" width="88" height="16" rx="3"/>
          <text x="306" y="54" text-anchor="middle" style="font-size: 11px">Approved</text>
          <text x="76" y="88" style="font-family: var(--mono); font-size: 12px">REQ-12.1  Must</text>
          <text x="76" y="106" style="font-family: var(--mono); font-size: 12px">  AC-12.1.1  Given … When … Then</text>
          <text x="76" y="130" style="font-family: var(--mono); font-size: 12px">REQ-12.2  Must   geändert</text>
          <text x="76" y="148" style="font-family: var(--mono); font-size: 12px">  AC-12.2.1</text>
          <text x="76" y="172" style="font-family: var(--mono); font-size: 12px">REQ-12.4  Should neu</text>
          <rect class="dev" x="76" y="190" width="268" height="32" rx="5" stroke-dasharray="5 4"/>
          <text x="88" y="211">unveränderlich · Änderung = neue Revision</text>
        </g>
        <path class="wire" d="M360 110 C400 110 400 90 430 90"/>
        <path class="wire" d="M360 150 C400 150 400 180 430 180"/>
        <path class="pulse" d="M360 110 C400 110 400 90 430 90"/>
        <path class="pulse p2" d="M360 150 C400 150 400 180 430 180"/>
        <rect class="dev" x="430" y="70" width="84" height="40" rx="5"/><circle class="led" cx="442" cy="90" r="3"/><text x="452" y="94">Mensch</text>
        <rect class="dev" x="430" y="160" width="84" height="40" rx="5" stroke-dasharray="4 3"/><circle class="led l2" cx="442" cy="180" r="3"/><text x="452" y="184">Agent</text>
        <rect class="dev-2" x="60" y="262" width="454" height="104" rx="6"/>
        <text class="t-strong" x="74" y="284">Audit-Log</text>
        <text x="74" y="304" style="font-family: var(--mono); font-size: 12px">agent:ci-bot   decision.proposed   ADR-7</text>
        <text x="74" y="322" style="font-family: var(--mono); font-size: 12px">agent:ci-bot   spec.approve        abgelehnt: Mensch nötig</text>
        <text x="74" y="340" style="font-family: var(--mono); font-size: 12px">mensch:review  spec.approved       SPEC-12 r2</text>
        <text x="74" y="358" style="font-family: var(--mono); font-size: 12px">vorher/nachher · append-only · Hash-Kette</text>
      </svg>
    </div>
  </div>
</section>

<div class="wrap stats-band">
  <ul class="stats" aria-label="Eckdaten">
    <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M3 12h4l3-8 4 16 3-8h4"/></svg></span><div><b>3 Zugänge</b><span>Web-UI, REST-API und MCP-Server auf einer Service-Schicht</span></div></li>
    <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/></svg></span><div><b>0 Freigaberechte</b><span>für Agenten – serverseitig erzwungen, nicht nur in der Oberfläche</span></div></li>
    <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M5 4h14v16H5z"/><path d="M8 8h8M8 12h8M8 16h5"/></svg></span><div><b>1 Aufruf</b><span>liefert Agenten das vollständige Kontextpaket als Markdown</span></div></li>
    <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="4" y="4" width="16" height="16" rx="2"/><path d="M4 9h16M9 9v11"/></svg></span><div><b>Phasen 1–6 fertig</b><span>früher, vollständiger Funktionsstand, selbst gehostet testbar</span></div></li>
  </ul>
</div>

<section class="section" aria-labelledby="oberflaeche">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Die Oberfläche</p>
      <h2 id="oberflaeche">Jede Anforderung zeigt, wer sie umsetzt und womit sie belegt ist.</h2>
      <p>Spec, Abdeckung, Entscheidungen, Plan und offene Fragen auf einen Blick; ein Klick auf eine Anforderung zeigt Kriterien, Aufgaben und Nachweise.</p>
    </div>
    <figure class="shot">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="assets/img/ui/spec-dunkel.webp" width="1200" height="750">
        <img src="assets/img/ui/spec-hell.webp" width="1200" height="750" decoding="async" alt="Spec-Ansicht in SpecHub mit fiktiven Beispieldaten: SPEC-1 in Revision 2 freigegeben, Revision 3 in Prüfung, Abdeckung 86 Prozent von 29 Anforderungen, 22 Entscheidungen, PLAN-1 als veraltet markiert, rechts die Verknüpfungen von REQ-1.11 mit Akzeptanzkriterien und Aufgabe.">
      </picture>
      <figcaption>Spec-Ansicht – echte Oberfläche, fiktive Beispieldaten. Heller oder dunkler Modus folgt der Systemeinstellung.</figcaption>
    </figure>
  </div>
</section>

<section class="section" aria-labelledby="problem">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Das Problem</p>
      <h2 id="problem">Anforderungen und Entscheidungen liegen verstreut – Agenten arbeiten mit veraltetem Kontext.</h2>
      <p>In agentischer Entwicklung stehen Anforderungen und Entscheidungen heute in Chats, Tickets und Köpfen. Agenten bekommen dadurch veralteten oder unvollständigen Kontext, und später kann niemand nachvollziehen, warum etwas so gebaut wurde. Wer für regulierte Kunden arbeitet – kritische Infrastruktur, Finanzsektor –, braucht Nachvollziehbarkeit, menschliche Freigaben und ein lückenloses Änderungsprotokoll nicht als Beiwerk, sondern als Kern.</p>
    </div>
    <ul class="features">
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="5" y="11" width="14" height="10" rx="1"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg></span><h3>Freigegeben heißt unveränderlich</h3><p>Eine freigegebene Revision wird nie mehr editiert. Jede Änderung erzeugt eine neue Revision, die erneut durchs Review läuft.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><circle cx="9" cy="8" r="3"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><path d="M16 11l2 2 4-4"/></svg></span><h3>Agenten schlagen vor, Menschen geben frei</h3><p>Agenten lesen, bearbeiten Tasks, schlagen Entscheidungen und Spec-Änderungen vor und stellen Fragen. Freigeben kann nur ein Mensch – erzwungen in der Service-Schicht.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M4 6h6v4H4zM14 6h6v4h-6zM9 15h6v4H9z"/><path d="M7 10v2h10v-2M12 12v3"/></svg></span><h3>Alles ist rückverfolgbar</h3><p>Anforderung → Akzeptanzkriterium → Task → Nachweis (PR, Commit, Testlauf) und Entscheidung ↔ betroffene Anforderungen – in beide Richtungen navigierbar.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M8 8l-4 4 4 4M16 8l4 4-4 4M14 5l-4 14"/></svg></span><h3>Markdown ist das Inhaltsformat</h3><p>Specs und Entscheidungen lassen sich verlustfrei als Markdown mit YAML-Frontmatter exportieren und wieder importieren – die Grundlage für einen späteren Git-Sync.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="6" rx="1"/><rect x="3" y="14" width="18" height="6" rx="1"/><path d="M7 7h.01M7 17h.01"/></svg></span><h3>Eine Fachlogik, drei Zugänge</h3><p>Web-UI, REST-API und MCP-Server nutzen dieselbe Service-Schicht mit denselben Rechte- und Validierungsregeln. Keine Logik existiert nur in einem Zugang.</p></li>
      <li><span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M9 3h6l1 4H8z"/><rect x="5" y="7" width="14" height="14" rx="2"/><path d="M9 12h6M9 16h4"/></svg></span><h3>Lückenloses Audit-Log</h3><p>Jeder schreibende Vorgang mit Akteur (Mensch oder Agent samt Token), Zeitpunkt, vorher und nachher – unveränderlich, filter- und exportierbar.</p></li>
    </ul>
  </div>
</section>

<section class="section alt" aria-labelledby="ablauf">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">So soll es funktionieren</p>
      <h2 id="ablauf">Vom Entwurf zum belegten Ergebnis.</h2>
      <p>Der Kernablauf – zugleich der neunstufige Abnahmetest, der inzwischen automatisiert gegen eine frische Installation läuft.</p>
    </div>
    <ol class="steps">
      <li><h3>Spezifizieren</h3><p>Ein Mensch legt eine Spec mit Anforderungen und Akzeptanzkriterien an, jede mit stabiler ID, und stellt sie ins Review.</p></li>
      <li><h3>Prüfen und freigeben</h3><p>Reviewer kommentieren an Abschnitten, Anforderungen oder Kriterien. Sind alle Kommentare erledigt, gibt ein Maintainer frei – nicht der Autor selbst.</p></li>
      <li><h3>Planen</h3><p>Ein Plan mit Tasks hängt an genau der freigegebenen Revision. Die Abdeckungsansicht zeigt Anforderungen ohne Task.</p></li>
      <li><h3>Umsetzen</h3><p>Ein Agent holt per MCP das Kontextpaket, übernimmt eine Task, schlägt Entscheidungen vor, stellt Fragen und hängt Nachweise an.</p></li>
      <li><h3>Ändern</h3><p>Eine neue Revision wird freigegeben; betroffene Tasks werden als veraltet markiert, die Diff-Ansicht zeigt die Änderung.</p></li>
    </ol>
  </div>
</section>

<section class="section" aria-labelledby="zwei-seiten">
  <div class="wrap split">
    <div>
      <p class="eyebrow">Für Menschen</p>
      <h2 id="zwei-seiten" class="h2-plain">Eine sachliche, dichte Oberfläche für Review und Freigabe.</h2>
      <p class="muted-lead">Die Web-Oberfläche ist für Teams gedacht, die Specs schreiben, prüfen und verantworten. Deutsch als UI-Sprache, vorbereitet für weitere Sprachen.</p>
      <ul class="checks">
        <li><strong>Markdown-Editor</strong> mit Vorschau, heller und dunkler Modus, tastaturbedienbar</li>
        <li><strong>Diff</strong> zwischen zwei Revisionen auf Ebene von Abschnitten, Anforderungen und Kriterien</li>
        <li><strong>Verankerte Kommentare</strong> mit Antworten und Erledigt-Status</li>
        <li><strong>Anmeldung per OIDC</strong> (Ziel: Microsoft Entra ID) mit Rollen je Projekt</li>
        <li><strong>„Kontext für Agenten kopieren“</strong> – dasselbe Paket, das Agenten per MCP erhalten</li>
      </ul>
    </div>
    <div>
      <p class="eyebrow">Für Agenten</p>
      <h2 class="h2-plain">Werkzeuge für Arbeitsabläufe, nicht für Tabellen.</h2>
      <p class="muted-lead">Der MCP-Server bietet Werkzeuge, die auf Agenten-Abläufe zugeschnitten sind. Jede Beschreibung sagt, wann das Werkzeug passt und was es nicht tut.</p>
      <ul class="checks">
        <li><strong>get_context_bundle</strong> – Task, Anforderungen, Kriterien, Entscheidungen und Antworten in einem Markdown-Dokument</li>
        <li><strong>get_spec</strong> liefert standardmäßig die zuletzt freigegebene Revision</li>
        <li><strong>propose_decision / propose_spec_change</strong> – Vorschläge, nie Freigaben</li>
        <li><strong>Fehler mit Ausweg</strong>: „Freigabe erfordert einen Menschen; stelle stattdessen eine Review-Anfrage“</li>
      </ul>
      <p class="note">Mehr: <a href="agenten.html">SpecHub für Agenten</a>.</p>
    </div>
  </div>
</section>

<section class="section cta" aria-labelledby="stand-cta">
  <div class="wrap">
    <div>
      <p class="eyebrow">Stand: Dezember 2026</p>
      <h2 id="stand-cta">Früher, vollständiger Funktionsstand – Phasen 1 bis 6 sind abgeschlossen.</h2>
      <p>Per <code>docker compose up</code> laufen bereits: Projekte mit Rollen und OIDC-Anmeldung, Specs mit unveränderlichen Revisionen, stabilen IDs und Diff, Entscheidungen (ADRs) mit Lebenszyklus und Rückverfolgung je Anforderung, Volltextsuche, Review mit benannten Reviewern, verankerten Kommentaren und Freigabesperre, offene Fragen, Pläne und Tasks mit Nachweisen, Veraltet-Markierung und Abdeckungsansicht, Einzelmodus, Agenten-Identitäten mit Token, MCP-Server mit 15 Werkzeugen und Kontextpaket, verlustfreier Markdown-Export/-Import sowie das Audit-Log mit Ansicht, Export und Prüfung der Hash-Kette – signierte Webhooks, Härtung und Betriebsdokumentation – abgesichert durch 586 Tests plus 101 Tests der Web-Oberfläche. Der neunstufige Abnahmeablauf läuft automatisiert auf einer frischen Installation durch, dazu eine Klickprüfung der Oberfläche im Browser. Als Nächstes folgen Compliance-Kataloge. Früher, vollständiger Funktionsstand, selbst gehostet testbar. SpecHub entsteht selbst spec-driven: seine eigene Spec ist der erste Anwendungsfall.</p>
