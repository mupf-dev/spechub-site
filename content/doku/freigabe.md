---
title: Rechte, Freigabe und Audit
summary: Rollen für Menschen, Scopes für Agenten, die Freigabesperre und das unveränderliche Audit-Log mit Hash-Kette.
group: konzept
order: 20
quelle: SPEC-1, ADR-6, ADR-8, ADR-9
---
> Stand: Akteure, Rollen, OIDC-Anmeldung, Freigabesperre und das Audit-Log mit Ansicht, Export und Prüfung der
> Hash-Kette sind umgesetzt (Phasen 1 bis 3); Agenten-Token sind geplant (Phase 5).

## Akteure

Jeder Aufruf der Service-Schicht trägt einen **Akteur**: einen Menschen (Benutzer) oder einen Agenten (Agent und
verwendetes Token). Rechte werden ausschließlich in der Service-Schicht geprüft; Web-UI, REST und MCP entscheiden
nichts selbst.

## Rechte-Matrix (je Projekt)

| Aktion | Reader | Contributor | Maintainer | Admin | Agent `read` | Agent `propose` |
|---|---|---|---|---|---|---|
| lesen | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Entwurf anlegen/bearbeiten, kommentieren, Frage stellen | – | ✓ | ✓ | ✓ | – | ✓ (eigene Entwürfe) |
| Review anfragen | – | ✓ | ✓ | ✓ | – | ✓ |
| ADR vorschlagen | – | ✓ | ✓ | ✓ | – | ✓ |
| Revision freigeben, ADR annehmen/ablehnen | – | – | ✓ | ✓ | – | – |

## Freigabesperre

Eine Revision lässt sich nur freigeben, wenn

- der Akteur ein **Mensch** mit Rolle Maintainer oder Admin ist,
- **kein Kommentar** offen ist und **keine blockierende Frage**,
- die Projektregel erfüllt ist (Standard: eine Freigabe, nicht durch den Autor),
- der Entwurf auf der **neuesten freigegebenen Revision** aufbaut.

Scheitert eine Bedingung, nennt die Fehlermeldung einen stabilen Code und den richtigen nächsten Schritt.

Im **Einzelmodus** (in Arbeit) sollen Alleinnutzer selbst freigeben und offene Punkte mit Begründung übersteuern
können; die Begründung landet im Audit-Log. Für Agenten gilt das nie.

## Anmeldung

- Menschen: generisches OIDC mit Authorization Code Flow und PKCE (Zielumgebung Microsoft Entra ID), Sitzungen
  serverseitig mit Leerlauf- und Höchstdauer.
- Ein Entwicklungs-Login lässt sich per Umgebungsvariable einschalten; in Produktionskonfiguration verweigert der
  Server den Start.
- Agenten: Token werden nur als Hash gespeichert, haben ein Pflicht-Ablaufdatum (höchstens 365 Tage) und sind einzeln
  widerrufbar.

## Audit-Log

- Jeder schreibende Vorgang erzeugt in **derselben Transaktion** einen Eintrag: Zeitpunkt, Projekt, Akteur (bei
  Agenten mit Token), Aktion, Objekt, Zustand vorher und nachher.
- Die Tabelle ist **append-only**: Ändern, Löschen und Leeren werden in der Datenbank abgewiesen.
- Jeder Eintrag verweist per SHA-256 auf seinen Vorgänger (**Hash-Kette**); eine Prüffunktion erkennt Manipulationen.
- Ansicht je Objekt, projektweiter Filter, Export als CSV oder JSON.
- Logs enthalten keine Spec-Inhalte und keine Token.
