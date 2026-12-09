---
title: Roadmap
summary: Stand und Phasen von SpecHub – Phase 0 (Spezifikation, Entscheidungen, Plan) ist abgeschlossen, Phase 1 läuft, Phasen 2 bis 6 sind geplant.
toc: ja
---
SpecHub entsteht **in Phasen**. Jede Phase soll lauffähig und getestet sein, bevor die nächste beginnt. Das Projekt
arbeitet dabei selbst spec-driven: Spezifikation, Entscheidungen und Plan liegen im
[Repository](https://github.com/mupf-dev/spechub) und werden am Ende als Beispieldaten in SpecHub importiert.

> **Stand:** Dezember 2026. Es gibt noch **keine nutzbare Version**. Termine werden bewusst nicht genannt.

::: html
<ol class="rm-phases" aria-label="Phasen von SpecHub" style="counter-reset: rmp -1">
<li class="done"><span class="n">Phase</span><strong>Spec, Entscheidungen, Plan</strong><span class="status-ok">Abgeschlossen</span><p>Spezifikation mit 27 Anforderungen, 16 ADRs, Plan mit Tasks je Anforderung.</p></li>
<li class="run"><span class="n">Phase</span><strong>Grundgerüst und Specs</strong><span class="status-run">In Arbeit</span><p>Datenmodell, Anmeldung, Projekte, Specs mit Revisionen, Markdown-Export/-Import.</p></li>
<li><span class="n">Phase</span><strong>Entscheidungen und Rückverfolgbarkeit</strong><span class="status-plan">Geplant</span><p>ADRs, Verknüpfungen, Suche, externe Verweise.</p></li>
<li><span class="n">Phase</span><strong>Review und Audit</strong><span class="status-plan">Geplant</span><p>Review und Freigabe, offene Fragen, Audit-Log.</p></li>
<li><span class="n">Phase</span><strong>Pläne und Tasks</strong><span class="status-plan">Geplant</span><p>Tasks, Veraltet-Markierung, Abdeckungsansicht.</p></li>
<li><span class="n">Phase</span><strong>Agenten-Zugang</strong><span class="status-plan">Geplant</span><p>Agenten-Identitäten, REST-API mit OpenAPI, MCP-Server, Kontextpaket.</p></li>
<li><span class="n">Phase</span><strong>Betrieb und Härtung</strong><span class="status-plan">Geplant</span><p>Webhooks, Betriebsdoku, Beispieldaten, Härtung, Abnahmetest.</p></li>
</ol>
:::

## Phase 0 – Spezifikation, Entscheidungen, Plan {#phase-0}

<span class="status-ok">Abgeschlossen</span>

- Die Spezifikation **SPEC-1** leitet Ziele, Nicht-Ziele, 27 Anforderungen mit Akzeptanzkriterien und
  Randbedingungen aus dem Produktauftrag ab – im selben Markdown-Format, das SpecHub später exportiert.
- **16 Architekturentscheidungen** (ADR-1 bis ADR-16) halten offene Technikfragen und Annahmen fest; eine Übersicht
  steht unter [Architekturentscheidungen](doku/architektur.html).
- Der **Plan** ordnet jeder Phase Tasks zu, die auf Anforderungs-IDs verweisen.

## Phase 1 – Grundgerüst, Datenmodell, Anmeldung, Specs {#phase-1}

<span class="status-run">In Arbeit</span>

- Repository-Gerüst, Konfiguration über Umgebungsvariablen, JSON-Logs, Health- und Readiness-Endpunkte
- Datenbankschema mit versionierten Migrationen
- Akteurmodell, Rechte-Matrix und einheitliches Fehlermodell
- Anmeldung per OIDC, Sitzungen, abgesicherter Entwicklungs-Login
- Projekte mit Mitgliedern und Rollen
- Specs mit Entwürfen, Revisionen, Status und stabilen IDs; Diff zwischen Revisionen
- Markdown-Format für Specs und ADRs mit Round-Trip-Tests, Export und Import
- Erste Web-Oberfläche: Anmeldung, Projekte, Spec-Liste und -Ansicht, Editor mit Vorschau, Diff-Ansicht
- Audit-Einträge für alle schreibenden Vorgänge dieser Phase

## Phase 2 – Entscheidungen, Verknüpfungen, Rückverfolgbarkeit, Suche {#phase-2}

<span class="status-plan">Geplant</span>

ADR-Lebenszyklus mit Optionen, Ablösung und Herkunft; Verknüpfungen zwischen Entscheidungen, Specs und Anforderungen
in beide Richtungen; ADR-Export und -Import; Volltextsuche; externe Verweise an Specs.

## Phase 3 – Review und Freigabe, offene Fragen, Audit-Log {#phase-3}

<span class="status-plan">Geplant</span>

Review-Anfragen mit benannten Reviewern, verankerte Kommentare, Freigabe-Regeln je Projekt, die Freigabesperre
(offene Kommentare, blockierende Fragen, Autorregel, nur Menschen), offene Fragen mit Übernahme in ADR-Entwurf oder
Änderungsvorschlag sowie die Audit-Ansicht mit Filter, Export und Prüfung der Hash-Kette.

## Phase 4 – Pläne, Tasks, Veraltet-Markierung, Abdeckung {#phase-4}

<span class="status-plan">Geplant</span>

Pläne an freigegebenen Revisionen, Tasks mit Verknüpfungen, Abhängigkeiten (mit Zyklusprüfung), Bearbeitern und
Nachweisen; Veraltet-Markierung bei neuer Freigabe samt Ablauf zum Nachziehen auf die neue Revision;
Abdeckungsansicht.

## Phase 5 – Agenten, REST-API, OpenAPI, MCP, Kontextpaket {#phase-5}

<span class="status-plan">Geplant</span>

Agenten-Identitäten mit Token und Scopes, vollständige REST-API mit OpenAPI, MCP-Server mit allen Werkzeugen und
hilfreichen Fehlermeldungen, das Kontextpaket in Service, REST, MCP und Oberfläche. Details: [Für Agenten](agenten.html).

## Phase 6 – Webhooks, Betrieb, Beispieldaten, Härtung {#phase-6}

<span class="status-plan">Geplant</span>

Signierte Webhooks mit Wiederholung und Zustellprotokoll, Adapter-Schnittstelle, Betriebsdokumentation (Konfiguration,
OIDC mit Entra ID, Backup, Rollen), Import der eigenen Spec und ADRs als Beispieldaten, Härtung (Rate Limits,
Security-Header, Log-Schwärzung, Abhängigkeitsprüfung) und ein automatisierter Abnahmetest auf einer frischen
Installation.

## Abnahme {#abnahme}

Fertig ist SpecHub, wenn ein neunstufiger Ablauf auf einer frischen Installation per `docker compose up` durchläuft:
Spec anlegen und ins Review stellen, kommentieren und freigeben (nicht durch den Autor), Plan mit Abdeckungslücke,
Agent arbeitet per MCP an einer Task, Freigabeversuch des Agenten wird abgelehnt, Mensch nimmt die Entscheidung an,
neue Revision markiert die betroffene Task als veraltet, Audit-Log zeigt alle Schritte richtig zugeordnet, und
Export und Import ergeben inhaltsgleiche Ergebnisse.
