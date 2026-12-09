---
title: Funktionen
summary: Was SpecHub kann und können soll – verfügbar seit Phase 1 sind Specs mit unveränderlichen Revisionen, stabile IDs, Diff, Markdown-Export/-Import, Audit-Log, OIDC und REST-API; Entscheidungen, Review, Tasks, Agenten-Zugang und Compliance-Kataloge sind geplant.
toc: ja
---
> **Stand:** Dezember 2026 – früher Entwicklungsstand, selbst gehostet testbar (`docker compose up`).
> Abschnitte mit **Verfügbar (Phase 1)** sind umgesetzt und getestet; alles mit **Geplant** ist in der Spezifikation
> beschrieben, aber noch nicht umgesetzt. In welcher Phase es entsteht, zeigt die [Roadmap](roadmap.html).

SpecHub ordnet Inhalte als **Workspace → Projekt → Specs, Entscheidungen und Pläne**. Jedes Projekt hat einen
kurzen Schlüssel, alle Objekte bekommen stabile, lesbare IDs, die nie wiederverwendet werden.

## Projekte, Rollen und Anmeldung {#projekte}

**Verfügbar (Phase 1).**

- Projekte mit kurzem Schlüssel, Mitgliedern und Rollen (Admin, Maintainer, Contributor, Reader).
- Anmeldung per OIDC (Ziel: Microsoft Entra ID). Ein Entwicklungs-Login lässt sich nur in der Entwicklung
  einschalten; in Produktionskonfiguration verweigert der Server den Start.
- REST-API unter `/api/v1` mit OpenAPI-Beschreibung für alle Funktionen dieser Phase.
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
- *Geplant (Phase 3):* Review-Anfragen mit benannten Reviewern, verankerte Kommentare und die vollständige
  Freigabesperre (siehe [Review](#review)).

## Anforderungen und Akzeptanzkriterien {#anforderungen}

**Verfügbar (Phase 1).**

- Anforderungen sind eigene Objekte mit stabiler ID (`REQ-12.3`), Priorität Must/Should/Could und Markdown-Text.
  Die ID bleibt über Revisionen gleich, auch wenn sich der Text ändert.
- Akzeptanzkriterien (`AC-12.3.1`) hängen an genau einer Anforderung. Given/When/Then wird empfohlen, aber nicht
  erzwungen – die Oberfläche zeigt nur einen Hinweis.

## Entscheidungen (ADRs) {#entscheidungen}

*Geplant für Phase 2.*

- Fortlaufende Nummer je Projekt (`ADR-7`), Status `Proposed` → `Accepted` | `Rejected`, später `Superseded` mit
  Verweis auf die ablösende Entscheidung.
- Felder: Kontext, betrachtete Optionen mit Vor- und Nachteilen, Entscheidung, Konsequenzen, Entscheider, Datum.
- Verknüpft mit Specs und einzelnen Anforderungen, projektweit oder spec-bezogen.
- Herkunft wird festgehalten: von Mensch oder Agent vorgeschlagen, bei Agenten mit der Task, in der die Entscheidung
  entstand.

## Rückverfolgbarkeit und Suche {#rueckverfolgbarkeit}

*Geplant für Phase 2.*

- Anforderung → Akzeptanzkriterium → Task → Nachweis und Entscheidung ↔ Anforderung, in beide Richtungen.
- Volltextsuche über Specs, Entscheidungen und Tasks mit PostgreSQL-Bordmitteln.
- Externe Verweise (System, Typ, URL, externe ID) an Specs und Tasks als Vorbereitung für spätere Integrationen.

## Review, Freigabe und offene Fragen {#review}

*Geplant für Phase 3.*

- Review-Anfrage auf eine Revision mit benannten Reviewern.
- Kommentare verankert an einem Abschnitt, einer Anforderung oder einem Kriterium; beantwortbar und als erledigt
  markierbar.
- Je Projekt einstellbar: Anzahl nötiger Freigaben und ob der Autor selbst freigeben darf. Standard: eine Freigabe,
  nicht durch den Autor.
- Freigabe nur ohne offene Kommentare und ohne offene **blockierende** Fragen – und nur durch Menschen mit der Rolle
  Maintainer oder Admin.
- Offene Fragen von Menschen und Agenten zu Specs oder Tasks; aus einer Antwort entsteht mit einer Aktion ein
  ADR-Entwurf oder ein Spec-Änderungsvorschlag.

## Audit-Log {#audit}

**Verfügbar (Phase 1):** Protokollierung aller schreibenden Vorgänge mit Hash-Kette. *Geplant (Phase 3):* Ansicht,
Filter, Export und Prüffunktion in der Oberfläche.

- Unveränderliches Protokoll aller schreibenden Vorgänge: wer (Mensch oder Agent, bei Agenten welches Token), was,
  wann, vorher und nachher.
- Je Objekt in der Oberfläche einsehbar, projektweit filterbar und als CSV oder JSON exportierbar.
- Append-only in der Datenbank, mit Hash-Kette, damit Manipulationen erkennbar werden.

## Pläne, Tasks und Abdeckung {#plaene}

*Geplant für Phase 4.*

- Ein Plan gehört zu genau einer freigegebenen Revision: kurzer Umsetzungsansatz plus Tasks.
- Tasks mit verknüpften Anforderungen und Kriterien, Abhängigkeiten, Status (`Todo`, `In Progress`, `Blocked`,
  `In Review`, `Done`), Bearbeiter (Mensch oder Agent), Nachweisen (PR, Commit, Testlauf, Sonstiges) und Notizen.
- **Veraltet-Markierung:** Wird eine neue Revision freigegeben, markiert SpecHub Plan und Tasks, deren Anforderungen
  sich geändert haben, und zeigt, was sich geändert hat.
- **Abdeckungsansicht:** Welche Anforderungen und Kriterien haben noch keine Task, welche sind erledigt und belegt?

## Agenten-Zugang {#agenten}

*Geplant für Phase 5.* Der MCP-Server ist bisher nur ein Platzhalter. Eigene Agenten-Identitäten mit Token, REST-API mit OpenAPI und MCP-Server mit
Kontextpaket – ausführlich auf der Seite [Für Agenten](agenten.html).

## Markdown-Export und -Import {#markdown}

**Verfügbar (Phase 1) für Specs**, *geplant (Phase 2) für Entscheidungen.*

Jede Spec – und künftig jede Entscheidung – lässt sich als Markdown-Datei mit YAML-Frontmatter exportieren und verlustfrei
wieder importieren. Das Format beschreibt die Konzeptseite [Markdown-Austauschformat](doku/format.html).

## Integrationen und Betrieb {#betrieb}

*Geplant für Phase 6.*

- In der ersten Version **keine** Anbindung an Fremdsysteme. Azure DevOps, GitHub und Jira sollen später folgen.
- Vorbereitet werden signierte ausgehende Webhooks für Ereignisse (Spec freigegeben, Entscheidung angenommen,
  Task-Status geändert) und eine klar abgegrenzte Adapter-Schnittstelle – ohne halbfertige Adapter.
- Betrieb als Container: `docker compose up` soll App, MCP-Server und Datenbank mit Beispieldaten starten.
  Konfiguration nur über Umgebungsvariablen, Health- und Readiness-Endpunkte, strukturierte JSON-Logs ohne
  Spec-Inhalte und ohne Token.

## Compliance-Kataloge {#compliance}

*Geplant für Phase 7 (SPEC-2), nach der Abnahme von SPEC-1.*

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
