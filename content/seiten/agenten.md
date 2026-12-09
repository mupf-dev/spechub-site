---
title: Für Agenten
summary: Wie KI-Agenten mit SpecHub arbeiten – eigene Identitäten mit Token, Scopes read und propose, REST-API, MCP-Server mit 15 Arbeitsablauf-Werkzeugen und das Kontextpaket. Verfügbar seit Phase 5.
toc: ja
---
> **Stand:** Dezember 2026. Der Agenten-Zugang ist **verfügbar (Phase 5)**: Agenten-Identitäten, vollständige
> REST-API, MCP-Server und Kontextpaket. Früher, vollständiger Funktionsstand, selbst gehostet testbar.

## Grundsatz: Agenten schlagen vor, Menschen geben frei {#grundsatz}

Agenten sind in SpecHub vollwertige Beteiligte – mit klaren Grenzen. Sie dürfen lesen, Tasks bearbeiten,
Entscheidungen und Spec-Änderungen vorschlagen und Fragen stellen. **Freigaben** – eine Spec-Revision freigeben, eine
Entscheidung annehmen – kann ausschließlich ein Mensch erteilen. Das prüft die Service-Schicht bei jedem Aufruf,
gleich ob er über Web-UI, REST oder MCP kommt.

## Einrichten {#einrichten}

Ein Admin legt im Projekt eine Agenten-Identität mit Scope `read` oder `propose` an und erzeugt ein Token. Der
MCP-Server ist unter `/mcp` der eigenen Instanz erreichbar, zum Beispiel für Claude Code:

```sh
claude mcp add --transport http spechub https://<deine-instanz>/mcp --header "Authorization: Bearer <TOKEN>"
```

`<deine-instanz>` und `<TOKEN>` sind Platzhalter: SpecHub läuft selbst gehostet, eine öffentliche Instanz gibt es nicht.

## Identitäten, Token und Scopes {#identitaeten}

- Agenten sind **eigene Identitäten** mit API-Token, nicht verkleidete Benutzerkonten.
- Je Projekt einer von zwei Scopes:

| Scope | Darf |
|---|---|
| `read` | lesen, suchen, Kontextpakete abrufen |
| `propose` | zusätzlich Tasks übernehmen und bearbeiten, Nachweise anhängen, Entscheidungen und Spec-Änderungen vorschlagen, Fragen stellen, eigene Entwürfe bearbeiten, Reviews anfragen |

- Einen Scope mit Freigaberechten gibt es nicht – auch nicht als Konfigurationsoption.
- Token werden nur gehasht gespeichert, haben ein Pflicht-Ablaufdatum und sind einzeln widerrufbar.
- Im Audit-Log steht bei jedem Vorgang, welcher Agent mit welchem Token gehandelt hat.

## MCP-Server {#mcp}

Ein entfernt erreichbarer MCP-Server über **Streamable HTTP**, angemeldet mit demselben Agenten-Token wie die
REST-API, gebaut auf dem offiziellen TypeScript-SDK. Die Werkzeuge sind auf Arbeitsabläufe zugeschnitten und nicht
1:1 die REST-Endpunkte. Die 15 Werkzeuge:

| Werkzeug | Zweck |
|---|---|
| `list_projects` | Projekte auflisten, auf die das Token Zugriff hat |
| `search` | Volltext über Specs, Entscheidungen und Tasks |
| `get_spec` | Spec lesen – standardmäßig die zuletzt **freigegebene** Revision; Entwürfe nur auf ausdrücklichen Parameter und klar als nicht freigegeben gekennzeichnet |
| `list_decisions`, `get_decision` | Entscheidungen (ADRs) auflisten und lesen |
| `get_context_bundle` | das Kontextpaket zu einer Task oder Spec (siehe unten) |
| `list_tasks`, `claim_task` | Tasks finden und übernehmen |
| `update_task`, `add_task_evidence` | Status und Notizen pflegen, Nachweise (PR, Commit, Testlauf) anhängen |
| `propose_decision` | ADR im Status `Proposed` anlegen |
| `propose_spec_change` | Änderungsvorschlag bzw. Draft-Revision anlegen – verändert nie eine freigegebene Revision |
| `ask_question`, `list_open_questions` | Fragen stellen, optional blockierend, und offene Fragen abrufen |
| `request_review` | eine Review-Anfrage stellen – der Weg, wenn eine Freigabe nötig ist |

Werkzeuge zum Freigeben oder Annehmen gibt es **bewusst nicht**.

Jede Werkzeugbeschreibung erklärt, **wann** das Werkzeug zu verwenden ist und **was es nicht tut**. Fehlermeldungen
sagen dem Agenten, was er stattdessen tun kann, zum Beispiel:

```text
HUMAN_APPROVAL_REQUIRED – Freigabe erfordert einen Menschen.
Hinweis: Stelle stattdessen eine Review-Anfrage.
```

## Das Kontextpaket {#kontextpaket}

`get_context_bundle` ist das wichtigste Werkzeug. Es liefert für eine Task oder eine Spec **ein einziges
Markdown-Dokument**, das ein Agent ohne weitere Abfragen als Arbeitsgrundlage nutzen kann:

1. **Kopfzeile** mit Spec-ID, Revision, Freigabedatum – und einem deutlichen Hinweis, falls die Task als veraltet
   markiert ist.
2. **Die Task** mit verknüpften Anforderungen und Akzeptanzkriterien im Wortlaut.
3. **Relevante Abschnitte** der freigegebenen Revision: Kontext, Nicht-Ziele, Randbedingungen.
4. **Alle angenommenen Entscheidungen** mit Bezug zu diesen Anforderungen sowie alle projektweiten Entscheidungen.
5. **Beantwortete Fragen** mit Bezug.

Schematisch:

```text
# Kontext: SPEC-12 Revision 2 (freigegeben 2026-…) · Task T-4
> Hinweis: Task ist veraltet – REQ-12.2 wurde in Revision 2 geändert.

## Task T-4: …
### REQ-12.2 [Must] …
#### AC-12.2.1 Given … When … Then …

## Kontext und Problem · Nicht-Ziele · Randbedingungen
…
## Entscheidungen: ADR-3 (projektweit), ADR-7 (REQ-12.2)
…
## Beantwortete Fragen
…
```

Dasselbe Paket gibt es in der Web-Oberfläche als **„Kontext für Agenten kopieren“** und über die REST-API. Mensch
und Agent sehen also genau dieselbe Arbeitsgrundlage.

## REST-API {#rest}

*Vollständig verfügbar seit Phase 5; Anmeldung für Agenten per Bearer-Token, OpenAPI mit allen Antwortformaten.*

- Versioniert unter `/api/v1`, deckt den gesamten Funktionsumfang der Oberfläche ab.
- OpenAPI-Beschreibung, aus dem Code erzeugt, unter einer festen URL.
- Einheitliches Fehlerformat (RFC 9457 Problem Details mit stabilem `code` und `hint`), Cursor-Paginierung,
  optimistische Sperre über ETag und `If-Match`.
- Lesbare Schlüssel in URLs, zum Beispiel `/api/v1/projects/SPECHUB/specs/SPEC-1`.

## Ein typischer Agenten-Ablauf {#ablauf}

Aus dem Abnahmetest, der automatisiert gegen eine frische Installation läuft:

1. Der Agent verbindet sich per MCP mit einem `propose`-Token.
2. Er holt das Kontextpaket zu einer Task und übernimmt sie.
3. Er schlägt eine Entscheidung vor, stellt eine Frage und hängt einen Nachweis an.
4. Er setzt die Task auf `In Review`.
5. Versucht er, die Spec freizugeben oder die Entscheidung anzunehmen, lehnen MCP und REST ab – mit einer Meldung,
   die den richtigen Weg nennt.
6. Ein Mensch nimmt die Entscheidung an; ab dann erscheint sie im Kontextpaket.
