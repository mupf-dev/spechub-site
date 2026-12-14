---
title: Funktionen
summary: Was SpecHub kann und können soll – verfügbar sind Specs mit unveränderlichen Revisionen, stabile IDs, Diff, Entscheidungen, Rückverfolgung, Suche, Review und Freigabe, offene Fragen, Pläne und Tasks mit Abdeckung, Einzelmodus, Agenten-Zugang per REST und MCP mit Kontextpaket, Webhooks, Markdown-Export/-Import, Audit-Log und OIDC; Compliance-Kataloge sind geplant.
toc: ja
---
> **Stand:** Dezember 2026 – früher, vollständiger Funktionsstand, selbst gehostet testbar (`docker compose up`).
> Abschnitte mit **Verfügbar** sind umgesetzt und getestet, **In Arbeit** wird gerade gebaut; alles mit **Geplant** ist in der Spezifikation
> beschrieben, aber noch nicht umgesetzt. In welcher Phase es entsteht, zeigt die [Roadmap](roadmap.html).

SpecHub ordnet Inhalte als **Workspace → Projekt → Specs, Entscheidungen und Pläne**. Jedes Projekt hat einen
kurzen Schlüssel, alle Objekte bekommen stabile, lesbare IDs, die nie wiederverwendet werden.

::: html
<div class="shot-grid">
    <figure class="shot">
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="assets/img/ui/projekt-dunkel.webp" width="1200" height="750">
        <img src="assets/img/ui/projekt-hell.webp" width="1200" height="750" loading="lazy" decoding="async" alt="Projektübersicht mit fiktiven Beispieldaten: 2 Specs, 28 Entscheidungen, 1 Plan mit einer veralteten Aufgabe, 1 offene Frage, darunter die Spec-Liste mit Status.">
      </picture>
      <figcaption>Projektübersicht mit Kennzahlen und Spec-Liste.</figcaption>
    </figure>
    <figure class="shot">
      <picture>
        <img src="assets/img/ui/plan-hell.webp" width="1200" height="750" loading="lazy" decoding="async" alt="Plan PLAN-1 mit fiktiven Beispieldaten: Hinweis, dass der Plan auf Revision 1 beruht und TASK-5 veraltet ist, darunter Aufgaben in Spalten Offen, In Arbeit, Blockiert, In Prüfung und Erledigt mit verknüpften Anforderungen.">
      </picture>
      <figcaption>Plan mit veralteter Aufgabe nach einer neuen Spec-Revision.</figcaption>
    </figure>
    <figure class="shot">
      <picture>
        <img src="assets/img/ui/diff-hell.webp" width="1200" height="750" loading="lazy" decoding="async" alt="Vergleich von SPEC-1 Revision 1 und 2: REQ-1.12 geändert, alter und neuer Text nebeneinander.">
      </picture>
      <figcaption>Vergleich zweier Revisionen auf Ebene der Anforderungen.</figcaption>
    </figure>
</div>
:::

## Projekte, Rollen und Anmeldung {#projekte}

**Verfügbar (Phase 1).**

- Projekte mit kurzem Schlüssel, Mitgliedern und Rollen (Admin, Maintainer, Contributor, Reader).
- Anmeldung per OIDC (Ziel: Microsoft Entra ID). Ein Entwicklungs-Login lässt sich nur in der Entwicklung
  einschalten; in Produktionskonfiguration verweigert der Server den Start.
- REST-API unter `/api/v1` mit OpenAPI-Beschreibung – seit Phase 5 vollständig, siehe [Für Agenten](agenten.html#rest).
- Deutsche Web-Oberfläche, vorbereitet für weitere Sprachen.

## Specs mit unveränderlichen Revisionen {#specs}

**Verfügbar (Phase 1).**

- Stabile ID je Projekt (`SPEC-12`), Titel, Owner, Tags.
- Feste Abschnitte: Kontext und Problem, Ziele, Nicht-Ziele, Anforderungen, Akzeptanzkriterien,
  Randbedingungen (technisch, regulatorisch), offene Fragen.
- Nummerierte Revisionen mit den Status `Draft` → `In Review` → `Approved` → `Superseded`, dazu `Rejected`;
  die Spec selbst kann `Archived` werden.
- Eine freigegebene Revision wird nie verändert. Jeder Änderungsversuch – egal ob über UI, REST oder MCP – wird
  abgelehnt, mit dem Hinweis, wie man eine neue Revision anlegt.
- Diff zwischen zwei beliebigen Revisionen auf Ebene der Abschnitte und der einzelnen Anforderungen und Kriterien.
- Review und Freigabe mit benannten Reviewern, Kommentaren und Freigabesperre: siehe [Review](#review).

## Anforderungen und Akzeptanzkriterien {#anforderungen}

**Verfügbar (Phase 1).**

- Anforderungen sind eigene Objekte mit stabiler ID (`REQ-12.3`), Priorität Must/Should/Could und Markdown-Text.
  Die ID bleibt über Revisionen gleich, auch wenn sich der Text ändert.
- Akzeptanzkriterien (`AC-12.3.1`) hängen an genau einer Anforderung. Given/When/Then wird empfohlen, aber nicht
  erzwungen – die Oberfläche zeigt nur einen Hinweis.

## Entscheidungen (ADRs) {#entscheidungen}

**Verfügbar (Phase 2).** Annehmen und Ablehnen können nur Menschen.

- Fortlaufende Nummer je Projekt (`ADR-7`), Status `Proposed` → `Accepted` | `Rejected`, später `Superseded` mit
  Verweis auf die ablösende Entscheidung.
- Felder: Kontext, betrachtete Optionen mit Vor- und Nachteilen, Entscheidung, Konsequenzen, Entscheider, Datum.
- Verknüpft mit Specs und einzelnen Anforderungen, projektweit oder spec-bezogen.
- Herkunft wird festgehalten: von Mensch oder Agent vorgeschlagen, bei Agenten mit der Task, in der die Entscheidung
  entstand.

## Rückverfolgbarkeit und Suche {#rueckverfolgbarkeit}

**Verfügbar (Phasen 2 und 4).**

- Entscheidung ↔ Spec bzw. Anforderung in beide Richtungen; je Anforderung eine Rückverfolgungsansicht.
- Volltextsuche über Specs, Anforderungen und Entscheidungen mit PostgreSQL-Bordmitteln.
- Externe Verweise (System, Typ, URL, externe ID) an Specs (Phase 2) und Tasks (Phase 4) als Vorbereitung für
  spätere Integrationen.
- Die Kette Anforderung → Akzeptanzkriterium → Task → Nachweis ist vollständig (Phase 4).

## Review, Freigabe und offene Fragen {#review}

**Verfügbar (Phase 3).**

- Review-Anfrage auf eine Revision mit benannten Reviewern.
- Kommentare verankert an einem Abschnitt, einer Anforderung oder einem Kriterium; beantwortbar und als erledigt
  markierbar.
- Je Projekt einstellbar: Anzahl nötiger Freigaben und ob der Autor selbst freigeben darf. Standard: eine Freigabe,
  nicht durch den Autor.
- Freigabe nur ohne offene Kommentare und ohne offene **blockierende** Fragen – und nur durch Menschen mit der Rolle
  Maintainer oder Admin.
- Offene Fragen mit Antwort, optional blockierend; aus einer Antwort entsteht mit einer Aktion ein ADR-Entwurf oder
  ein Spec-Änderungsvorschlag. Fragen zu Tasks: **Verfügbar (Phase 4).**

## Audit-Log {#audit}

**Verfügbar (Phase 1–3):** Protokollierung mit Hash-Kette, Audit-Ansicht mit Filtern, Export, Prüfung der Hash-Kette
und Historie je Objekt – seit Phase 4 auch für Pläne und Tasks.

- Unveränderliches Protokoll aller schreibenden Vorgänge: wer (Mensch oder Agent, bei Agenten welches Token), was,
  wann, vorher und nachher.
- Je Objekt in der Oberfläche einsehbar, projektweit filterbar und als CSV oder JSON exportierbar.
- Append-only in der Datenbank, mit Hash-Kette, damit Manipulationen erkennbar werden.

## Pläne, Tasks und Abdeckung {#plaene}

**Verfügbar (Phase 4).**

- Ein Plan gehört zu genau einer freigegebenen Revision: kurzer Umsetzungsansatz plus Tasks.
- Tasks mit verknüpften Anforderungen und Kriterien, Abhängigkeiten, Status (`Todo`, `In Progress`, `Blocked`,
  `In Review`, `Done`), Bearbeiter (Mensch oder Agent), Nachweisen (PR, Commit, Testlauf, Sonstiges) und Notizen.
  Abhängigkeiten werden auf Zyklen geprüft; „Erledigt“ geht nur mit Nachweis.
- **Veraltet-Markierung:** Wird eine neue Revision freigegeben, markiert SpecHub Plan und Tasks, deren Anforderungen
  sich geändert haben, zeigt, was sich geändert hat, und erlaubt das Umstellen auf die neue Revision.
- **Abdeckungsansicht:** Welche Anforderungen und Kriterien sind nicht abgedeckt, abgedeckt, erledigt oder belegt?

## Einzelmodus {#einzelmodus}

**Verfügbar.**

- Für Alleinnutzer: Wer allein an einem Projekt arbeitet, kann seine Specs selbst freigeben.
- Offene Punkte, die eine Freigabe sonst sperren, lassen sich mit einer Begründung übersteuern; die Begründung landet
  im Audit-Log.
- Agenten können nie freigeben und nie übersteuern – auch nicht im Einzelmodus.

## Agenten-Zugang {#agenten}

**Verfügbar (Phase 5).** Agenten-Identitäten mit Scope `read` oder `propose` je Projekt, Token nur als Hash
gespeichert, mit Ablaufdatum und einzeln widerrufbar; vollständige REST-API mit Bearer-Token und OpenAPI; MCP-Server
mit 15 Werkzeugen und das Kontextpaket, auch als „Kontext für Agenten kopieren“ in der Oberfläche. Werkzeuge zum
Freigeben oder Annehmen gibt es bewusst nicht. Ausführlich auf der Seite [Für Agenten](agenten.html).

## Verknüpfungen im Blick {#verknuepfungen}

**Verfügbar.**

- Verknüpfungen erscheinen als Chips mit Titel und Status, mit Vorschaukarten.
- Ein festes Panel „Verknüpfungen“ an jeder Anforderung, jeder Entscheidung und jeder Task.
- Die ADR-Seite zeigt, was eine Entscheidung **betrifft** und welche **Auswirkung** sie hat.
- In der Suche führt ein Kürzel wie `REQ-12.3` oder `ADR-7` direkt zum Objekt.
- *Später:* eine Matrix-Ansicht.

## Markdown-Export und -Import {#markdown}

**Verfügbar (Phase 1 und 2)** für Specs und Entscheidungen.

Jede Spec und jede Entscheidung lässt sich als Markdown-Datei mit YAML-Frontmatter exportieren und verlustfrei
wieder importieren. Das Format beschreibt die Konzeptseite [Markdown-Austauschformat](doku/format.html).

## Integrationen und Betrieb {#betrieb}

**Verfügbar (Phase 6).**

- **Webhooks** je Projekt, signiert mit HMAC-SHA256, mit Wiederholung bis zu 24 Stunden. Ereignisse: Spec
  freigegeben, Revision eingereicht, Entscheidung angenommen oder abgelehnt, Task-Status geändert.
- **Adapter-Schnittstelle** für spätere Integrationen. Adapter für Azure DevOps, GitHub oder Jira gibt es
  ausdrücklich noch nicht; sie sind für später geplant.
- **Härtung:** Content Security Policy, HSTS, Ratenlimits; Webhooks werden nicht ins interne Netz zugestellt.
- **Betrieb als Container:** `docker compose up` startet App, MCP-Server und Datenbank. Konfiguration nur über
  Umgebungsvariablen, Health- und Readiness-Endpunkte, strukturierte JSON-Logs ohne Spec-Inhalte und ohne Token.
  Eine Betriebsdokumentation liegt im Repository.
- **Beispieldaten:** Mit `SEED_SAMPLE_DATA=true` importiert der erste Start die eigenen Specs und ADRs von SpecHub ins
  Projekt `SPECHUB`; der Abnahmetest prüft, dass sie byte-gleich wieder exportiert werden.

## Compliance-Kataloge {#compliance}

*Geplant – Phase 7 (SPEC-2) ist als Nächstes an der Reihe.*

- Vorgaben auf **Unternehmensebene**, die über alle Projekte hinweg gelten – zum Beispiel aus Regulierung oder
  internen Richtlinien.
- Projekte **abonnieren** Kataloge und ordnen deren Controls ihren eigenen Anforderungen zu
  (**Statement of Applicability**).
- Erscheint eine neue Fassung eines Katalogs, werden betroffene Zuordnungen als **veraltet** markiert.
- Import und Export im Austauschformat **OSCAL**.
- Vorlagen: **EU AI Act**, **BSI Grundschutz++** (CC BY-SA 4.0) und **NIST**. Für **ISO/IEC 27001 und 42001** nur
  ein Gerüst mit Control-Nummern und neutralen Kurztiteln, ohne Normtext.

## Bewusst nicht vorgesehen {#nicht-ziele}

- Kein Agenten-Scope mit Freigaberechten – auch nicht später.
- Kein Git-Sync und keine Fremdsystem-Integrationen in der ersten Version.
- Keine gleichzeitige Echtzeit-Bearbeitung desselben Entwurfs.
- Kein gehosteter Multi-Tenant-SaaS-Betrieb.
