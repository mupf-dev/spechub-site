---
title: Architekturentscheidungen
summary: Übersicht über die 20 ADRs von SpecHub – Technik-Stack, Datenhaltung, Anmeldung, Revisionen, Rechte, Audit, MCP, Integrationen, API-Konventionen, Compliance-Kataloge und Einzelmodus.
group: technik
order: 10
quelle: ADR-1 bis ADR-20
---
> Die meisten Entscheidungen stehen noch im Status `Proposed`: Es sind begründete Annahmen, die vor bzw. während der
> Umsetzung bestätigt werden. Volltexte: `docs/decisions/` im [Repository](https://github.com/mupf-dev/spechub).

## Architektur in einem Satz

**Eine Fachlogik, drei Zugänge:** Eine Service-Schicht (`core`) enthält Domänenmodell, Rechte, Markdown-Format und
Datenbankzugriff. Darauf setzen die Web-Anwendung mit REST-API und ausgelieferter Oberfläche sowie der MCP-Server als
eigener Einstiegspunkt auf. Ein Container-Image, zwei Befehle; PostgreSQL ist die einzige Datenhaltung.

## Übersicht

| ADR | Thema | Kern der Entscheidung | Status |
|---|---|---|---|
| 1 | Markdown-Austauschformat | strenge Struktur mit festen Überschriften und YAML-Frontmatter | Proposed |
| 2 | Repository und Werkzeuge | ein Repository mit Workspaces, Node.js LTS, TypeScript, Vitest, ESLint, Prettier | Proposed |
| 3 | HTTP und OpenAPI | Fastify mit Zod-Schemas, daraus erzeugte OpenAPI-Beschreibung | Proposed |
| 4 | Datenbank | Kysely, versionierte Migrationen, Volltextsuche mit `tsvector` und GIN | Proposed |
| 5 | Web-Oberfläche | React, Vite, CodeMirror, typisierter Meldungskatalog, hell/dunkel, Tastenkürzel | Proposed |
| 6 | Anmeldung | OIDC mit PKCE, serverseitige Sitzungen, abgesicherter Entwicklungs-Login, gehashte Agenten-Token | Proposed |
| 7 | Revisionsmodell | unveränderliche Schnappschüsse, stabile IDs aus Zählern, parallele Entwürfe | Proposed |
| 8 | Rechte | Akteur-Modell, Rechte-Matrix nur in der Service-Schicht | Proposed |
| 9 | Audit-Log | append-only in derselben Transaktion, Hash-Kette | Proposed |
| 10 | Mandanten | ein Workspace je Installation (Annahme) | Proposed |
| 11 | MCP-Server | offizielles TypeScript-SDK, zustandsloses Streamable HTTP, Bearer-Token | Proposed |
| 12 | Integrationen | Outbox für Domänenereignisse, signierte Webhooks, externe Verweise, Adapter-Schnittstelle ohne Adapter | Proposed |
| 13 | Teststrategie | echte PostgreSQL in Unit- und Integrationstests, Ende-zu-Ende-Test mit Playwright und MCP-Client | Proposed |
| 14 | Eigenständiges Produkt | eigenes Repository; bewährte Ideen werden übernommen, kein fremder Code | Accepted |
| 15 | Veraltet-Regeln | wann Pläne und Tasks veralten und wie sie nachgezogen werden (Annahme) | Proposed |
| 16 | API-Konventionen | RFC 9457 mit `code` und `hint`, Cursor-Paginierung, ETag/`If-Match` | Proposed |
| 17 | Compliance-Kataloge | Kataloge auf Workspace-Ebene, Projekte abonnieren eine freigegebene Fassung und ordnen Controls ihren Anforderungen zu; neue Rolle Compliance-Manager | Proposed |
| 18 | Katalog-Austausch | OSCAL-JSON für Import und Export von Katalogen und Anwendbarkeit, dazu Markdown für Reviews | Proposed |
| 19 | Lizenzen der Kataloginhalte | nur weitergebbare Inhalte (EU AI Act, BSI Grundschutz++ unter CC BY-SA 4.0, NIST) mit Quellenangabe; für ISO/IEC 27001 und 42001 nur Gerüste ohne Normtext | Proposed |
| 20 | Einzelmodus | Projekteinstellung Team oder Einzel (nur Admins, protokolliert); im Einzelmodus darf der Autor freigeben, offene Kommentare und blockierende Fragen werden zu Warnungen, die eine begründete Übersteuerung brauchen; Begründung im Audit-Log; Agenten geben nie frei | Proposed |

## Randbedingungen

- TypeScript durchgängig, ein Repository.
- PostgreSQL als einzige Datenhaltung, Schemaänderungen nur über versionierte Migrationen.
- Betrieb als Container, Konfiguration nur über Umgebungsvariablen, keine Secrets im Repository.
- Tests werden nicht abgeschwächt oder entfernt, um sie grün zu bekommen.
