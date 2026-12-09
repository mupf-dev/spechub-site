---
title: Roadmap
summary: Stand und Phasen von SpecHub – Phasen 0 bis 6 sind abgeschlossen, als Nächstes folgt Phase 7 mit Compliance-Katalogen; später Matrix-Ansicht, OAuth für MCP und Integrationen.
toc: ja
---
SpecHub entsteht **in Phasen**. Jede Phase soll lauffähig und getestet sein, bevor die nächste beginnt. Das Projekt
arbeitet dabei selbst spec-driven: Spezifikation, Entscheidungen und Plan liegen im
[Repository](https://github.com/mupf-dev/spechub) und werden am Ende als Beispieldaten in SpecHub importiert.

> **Stand:** Dezember 2026. Früher, vollständiger Funktionsstand, selbst gehostet testbar (`docker compose up`). Termine werden
> bewusst nicht genannt.

::: html
<ol class="rm-phases" aria-label="Phasen von SpecHub" style="counter-reset: rmp -1">
<li class="done"><span class="n">Phase</span><strong>Spec, Entscheidungen, Plan</strong><span class="status-ok">Abgeschlossen</span><p>Spezifikation mit 27 Anforderungen, 16 ADRs, Plan mit Tasks je Anforderung.</p></li>
<li class="done"><span class="n">Phase</span><strong>Grundgerüst und Specs</strong><span class="status-ok">Abgeschlossen</span><p>Datenmodell, Anmeldung, Projekte, Specs mit Revisionen, Markdown-Export/-Import, Audit-Log; 173 Tests.</p></li>
<li class="done"><span class="n">Phase</span><strong>Entscheidungen und Rückverfolgbarkeit</strong><span class="status-ok">Abgeschlossen</span><p>ADRs, Verknüpfungen, Suche, externe Verweise.</p></li>
<li class="done"><span class="n">Phase</span><strong>Review und Audit</strong><span class="status-ok">Abgeschlossen</span><p>Review und Freigabe, offene Fragen, Audit-Log.</p></li>
<li class="done"><span class="n">Phase</span><strong>Pläne und Tasks</strong><span class="status-ok">Abgeschlossen</span><p>Tasks, Veraltet-Markierung, Abdeckungsansicht.</p></li>
<li class="done"><span class="n">Phase</span><strong>Agenten-Zugang</strong><span class="status-ok">Abgeschlossen</span><p>Agenten-Identitäten, REST-API mit OpenAPI, MCP-Server, Kontextpaket.</p></li>
<li class="done"><span class="n">Phase</span><strong>Betrieb und Härtung</strong><span class="status-ok">Abgeschlossen</span><p>Webhooks, Adapter-Schnittstelle, Beispieldaten, Härtung, Betriebsdoku.</p></li>
<li class="next"><span class="n">Phase</span><strong>Compliance-Kataloge</strong><span class="status-run">Als Nächstes</span><p>Unternehmensweite Vorgaben, Statement of Applicability, OSCAL (SPEC-2).</p></li>
</ol>
:::

## Phase 0 – Spezifikation, Entscheidungen, Plan {#phase-0}

<span class="status-ok">Abgeschlossen</span>

- Die Spezifikation **SPEC-1** leitet Ziele, Nicht-Ziele, 27 Anforderungen mit Akzeptanzkriterien und
  Randbedingungen aus dem Produktauftrag ab – im selben Markdown-Format, das SpecHub später exportiert.
- **16 Architekturentscheidungen** (ADR-1 bis ADR-16; inzwischen 20) halten offene Technikfragen und Annahmen fest; eine Übersicht
  steht unter [Architekturentscheidungen](doku/architektur.html).
- Der **Plan** ordnet jeder Phase Tasks zu, die auf Anforderungs-IDs verweisen.

## Phase 1 – Grundgerüst, Datenmodell, Anmeldung, Specs {#phase-1}

<span class="status-ok">Abgeschlossen</span>

Alle Tasks der Phase sind erledigt, 173 automatisierte Tests laufen gegen eine echte PostgreSQL-Datenbank.
`docker compose up` startet die Anwendung mit Datenbank. Umgesetzt:

- Repository-Gerüst, Konfiguration über Umgebungsvariablen, JSON-Logs, Health- und Readiness-Endpunkte
- Datenbankschema mit versionierten Migrationen
- Akteurmodell, Rechte-Matrix und einheitliches Fehlermodell
- Anmeldung per OIDC, Sitzungen, abgesicherter Entwicklungs-Login
- Projekte mit Mitgliedern und Rollen
- Specs mit Entwürfen, Revisionen, Status und stabilen IDs; Diff zwischen Revisionen
- Markdown-Format für Specs und ADRs mit Round-Trip-Tests, Export und Import
- Erste Web-Oberfläche: Anmeldung, Projekte, Spec-Liste und -Ansicht, Editor mit Vorschau, Diff-Ansicht
- Audit-Einträge für alle schreibenden Vorgänge dieser Phase, mit Hash-Kette
- REST-API mit OpenAPI-Beschreibung für alle Funktionen dieser Phase

Der MCP-Server war in dieser Phase nur ein Platzhalter; umgesetzt wurde er in Phase 5.

## Phase 2 – Entscheidungen, Verknüpfungen, Rückverfolgbarkeit, Suche {#phase-2}

<span class="status-ok">Abgeschlossen</span>

ADR-Lebenszyklus mit Optionen, Ablösung und Herkunft; Verknüpfungen zwischen Entscheidungen, Specs und Anforderungen
in beide Richtungen; ADR-Export und -Import; Volltextsuche; externe Verweise an Specs.

## Phase 3 – Review und Freigabe, offene Fragen, Audit-Log {#phase-3}

<span class="status-ok">Abgeschlossen</span>

Review-Anfragen mit benannten Reviewern, verankerte Kommentare, Freigabe-Regeln je Projekt, die Freigabesperre
(offene Kommentare, blockierende Fragen, Autorregel, nur Menschen), offene Fragen mit Übernahme in ADR-Entwurf oder
Änderungsvorschlag sowie die Audit-Ansicht mit Filter, Export, Prüfung der Hash-Kette und Historie je Objekt.

Nach Phase 3 laufen 380 automatisierte Tests gegen eine echte PostgreSQL-Datenbank, dazu 40 Tests der Web-Oberfläche.

## Phase 4 – Pläne, Tasks, Veraltet-Markierung, Abdeckung {#phase-4}

<span class="status-ok">Abgeschlossen</span>

Pläne an freigegebenen Revisionen, Tasks mit Verknüpfungen, Abhängigkeiten (mit Zyklusprüfung), Bearbeitern und
Nachweisen („Erledigt“ nur mit Nachweis); Veraltet-Markierung bei neuer Freigabe samt Anzeige der Änderung und
Umstellen auf die neue Revision; Abdeckungsansicht; Fragen und externe Verweise an Tasks; Historie für Pläne und Tasks. Damit ist die Kette Anforderung → Task → Nachweis vollständig.

Nach Phase 4 laufen 478 automatisierte Tests gegen eine echte PostgreSQL-Datenbank, dazu 67 Tests der Web-Oberfläche.

### Einzelmodus {#einzelmodus}

<span class="status-ok">Abgeschlossen</span>

Alleinnutzer geben ihre Specs selbst frei (ADR-20); offene Punkte lassen sich mit Begründung übersteuern, die im Audit-Log
steht. Agenten können das nie.

## Phase 5 – Agenten, REST-API, OpenAPI, MCP, Kontextpaket {#phase-5}

<span class="status-ok">Abgeschlossen</span>

Agenten-Identitäten mit Token und Scopes, vollständige REST-API mit OpenAPI, MCP-Server mit allen Werkzeugen und
hilfreichen Fehlermeldungen (15 Werkzeuge, bewusst keines zum Freigeben), das Kontextpaket in Service, REST, MCP und
Oberfläche. Details: [Für Agenten](agenten.html).

Nach Phase 5 laufen 540 automatisierte Tests, dazu 84 Tests der Web-Oberfläche – darunter ein automatisierter
Abnahmetest mit allen neun Schritten des Auftrags.

### Verknüpfungs-Ansichten {#verknuepfungen}

<span class="status-ok">Abgeschlossen</span>

Chips mit Titel und Status, Vorschaukarten, ein festes Panel „Verknüpfungen“ je Anforderung, ADR und Task, „Betrifft“
und „Auswirkung“ auf der ADR-Seite, Sprung per Kürzel in der Suche.

## Phase 6 – Webhooks, Betrieb, Härtung {#phase-6}

<span class="status-ok">Abgeschlossen</span>

Signierte Webhooks (HMAC-SHA256) mit Wiederholung bis 24 Stunden, je Projekt konfigurierbar; Adapter-Schnittstelle
ohne Adapter; Härtung mit CSP, HSTS, Ratenlimits und Schutz vor Webhook-Aufrufen ins interne Netz;
Betriebsdokumentation; Beispieldaten: Mit `SEED_SAMPLE_DATA=true` importiert der erste Start die eigenen Specs (2) und
Entscheidungen (20 ADRs) ins Projekt `SPECHUB`, und der Abnahmetest prüft, dass sie byte-gleich wieder exportiert
werden.

Nach Phase 6 laufen 586 automatisierte Tests, dazu 101 Tests der Web-Oberfläche. Der neunstufige Abnahmeablauf des
Auftrags läuft automatisiert auf einer frischen `docker compose up`-Installation durch, ergänzt um eine Klickprüfung
der Oberfläche im Browser.

## Phase 7 – Compliance-Kataloge {#phase-7}

<span class="status-run">Als Nächstes</span>

Beschrieben in der zweiten Spezifikation **SPEC-2**:

- Vorgaben auf **Unternehmensebene**, die über Projekte hinweg gelten (Workspace-Ebene, ADR-17).
- Projekte **abonnieren** Kataloge in einer freigegebenen Fassung und ordnen deren Controls ihren Anforderungen zu
  (**Statement of Applicability**).
- Neue Fassungen eines Katalogs führen zum Hinweis **„veraltet“** bei den betroffenen Zuordnungen.
- **OSCAL** als Austauschformat für Import und Export (ADR-18).
- Vorlagen für **EU AI Act**, **BSI Grundschutz++** (CC BY-SA 4.0) und **NIST**. Für **ISO/IEC 27001 und 42001**
  nur ein Gerüst ohne Normtext; den Wortlaut ergänzen Nutzer aus ihrer eigenen lizenzierten Ausgabe (ADR-19).

## Später {#spaeter}

<span class="status-plan">Geplant</span>

- Matrix-Ansicht der Verknüpfungen
- OAuth für den MCP-Server (bisher Bearer-Token)
- Integrationen, zum Beispiel mit Azure DevOps, GitHub und Jira, über die Adapter-Schnittstelle

## Abnahme {#abnahme}

Der folgende Ablauf läuft als automatisierter Test gegen eine frische Installation durch.
Fertig ist SpecHub, wenn ein neunstufiger Ablauf auf einer frischen Installation per `docker compose up` durchläuft:
Spec anlegen und ins Review stellen, kommentieren und freigeben (nicht durch den Autor), Plan mit Abdeckungslücke,
Agent arbeitet per MCP an einer Task, Freigabeversuch des Agenten wird abgelehnt, Mensch nimmt die Entscheidung an,
neue Revision markiert die betroffene Task als veraltet, Audit-Log zeigt alle Schritte richtig zugeordnet, und
Export und Import ergeben inhaltsgleiche Ergebnisse.
