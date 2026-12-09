#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 SpecHub contributors
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Website von SpecHub – Angaben der Website; der Generator ist der gemeinsame Kern site-kit (kit/sitekit.py).

Aufruf:  python3 build.py            # baut nach docs/
         python3 build.py --out DIR  # anderes Zielverzeichnis
Aufbau der Inhalte, Kopffelder und Prüfungen: README.md und tools/INHALTSREGELN.md.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "kit"))
import sitekit  # noqa: E402  (Kopie aus site-kit, siehe kit/README.md)

SITE_NAME = "SpecHub"
SITE_SHORT = "Spec-Driven Development"
# Öffentliche Adresse (nur für Open-Graph-Angaben; alle Links der Seiten bleiben relativ)
SITE_URL = "https://mupf-dev.github.io/spechub-site/"
REPO_URL = "https://github.com/mupf-dev/spechub"
# Pfad der Website auf dem Server (nur für die 404-Seite, die GitHub Pages unter beliebigen Pfaden ausliefert).
BASE_PATH = "/spechub-site/"

LANGS = {
    "de": {
        "dir": "",
        "docs": "doku",
        "search": "suche.html",
        "index_json": "suche-index.json",
        "nav": [
            ("index.html", "Start"),
            ("funktionen.html", "Funktionen"),
            ("agenten.html", "Für Agenten"),
            ("roadmap.html", "Roadmap"),
            ("doku/index.html", "Konzepte"),
            ("mitmachen.html", "Mitmachen"),
        ],
        "groups": [("konzept", "Konzepte"), ("technik", "Technische Entscheidungen")],
        "t": {
            "skip": "Zum Inhalt springen", "menu": "Menü", "mainnav": "Hauptnavigation",
            "search": "Suche", "search_ph": "Suchen …", "home_label": "Startseite",
            "toc_label": "Inhalt dieser Seite", "toc_title": "Auf dieser Seite",
            "anchor": "Link zu diesem Abschnitt", "crumbs": "Brotkrumen", "start": "Start",
            "docs": "Dokumentation", "pager": "Weitere Seiten", "source": "Aufbereitet aus",
            "switch": "English", "switch_short": "EN", "switch_label": "English version of this page",
            "tagline": "Selbst gehosteter Hub für spec-driven Development: freigegebene Specs, Entscheidungen und Tasks für Menschen und KI-Agenten – in Entwicklung.",
            "og_title": "SpecHub – Specs, Entscheidungen und Freigaben für Menschen und KI-Agenten",
            "foot_license": 'Dokumentation unter <a href="https://creativecommons.org/licenses/by/4.0/deed.de" rel="license noopener">CC BY 4.0</a>, Code unter FSL-1.1-ALv2. Keine Cookies, kein Tracking, keine externen Ressourcen.',
            "foot_links": [("mitmachen.html#lizenz", "Lizenz"), ("mitmachen.html#sicherheit", "Sicherheitslücke melden"), (REPO_URL, "Quellcode"),
                           ("suche.html", "Suche"), ("impressum.html", "Impressum"), ("datenschutz.html", "Datenschutz")],
            "foot_nav": "Rechtliches und Service",
            "prefix_note": "",
            "docs_lead": "Konzepte und Architekturentscheidungen von SpecHub, aufbereitet aus Spezifikation und ADRs. Alles hier ist geplant, nicht fertig.",
            "docs_desc": "Konzepte und technische Entscheidungen von SpecHub.",
            "docs_index_s": "Übersicht über Konzepte und technische Entscheidungen",
            "pages": "Seiten",
            "search_label": "Suchbegriff", "search_btn": "Suchen", "search_desc": "Volltextsuche",
            "search_noscript": 'Die Suche benötigt JavaScript. Alternativ: <a href="doku/index.html">Dokumentationsübersicht</a>.',
            "nf_title": "Seite nicht gefunden",
        },
    },
    "en": {
        "dir": "en/",
        "docs": "docs",
        "search": "search.html",
        "index_json": "search-index.json",
        "nav": [
            ("index.html", "Home"),
            ("features.html", "Features"),
            ("agents.html", "For agents"),
            ("roadmap.html", "Roadmap"),
            ("docs/index.html", "Concepts"),
            ("contribute.html", "Contribute"),
        ],
        "groups": [("konzept", "Concepts"), ("technik", "Technical decisions")],
        "t": {
            "skip": "Skip to content", "menu": "Menu", "mainnav": "Main navigation",
            "search": "Search", "search_ph": "Search …", "home_label": "Home",
            "toc_label": "Contents of this page", "toc_title": "On this page",
            "anchor": "Link to this section", "crumbs": "Breadcrumb", "start": "Home",
            "docs": "Docs", "pager": "More pages", "source": "Adapted from",
            "switch": "Deutsch", "switch_short": "DE", "switch_label": "Deutsche Fassung dieser Seite",
            "tagline": "Self-hosted hub for spec-driven development: approved specs, decisions and tasks for humans and AI agents – in development.",
            "og_title": "SpecHub – specs, decisions and approvals for humans and AI agents",
            "foot_license": 'Documentation under <a href="https://creativecommons.org/licenses/by/4.0/deed.en" rel="license noopener">CC BY 4.0</a>, code under FSL-1.1-ALv2. No cookies, no tracking, no third-party resources.',
            "foot_links": [("contribute.html#license", "License"), ("contribute.html#security", "Report a vulnerability"), (REPO_URL, "Source code"),
                           ("search.html", "Search"), ("legal-notice.html", "Legal notice"), ("privacy.html", "Privacy policy")],
            "foot_nav": "Legal and service",
            "prefix_note": "",
            "docs_lead": "Concepts and architecture decisions of SpecHub, adapted from the specification and ADRs. Everything here is planned, not finished.",
            "docs_desc": "Concepts and technical decisions of SpecHub.",
            "docs_index_s": "Overview of concepts and technical decisions",
            "pages": "Pages",
            "search_label": "Search term", "search_btn": "Search", "search_desc": "Full-text search",
            "search_noscript": 'Search needs JavaScript. Alternatively, browse the <a href="docs/index.html">documentation overview</a>.',
            "nf_title": "Page not found",
        },
    },
}

# Logo (Inline-SVG, 32×32): Klassen logo-bg (Akzentfläche), logo-cloud (Kontur), logo-wire (Linien), logo-dots (Punkte)
LOGO_SVG = (
    '<svg class="logo" viewBox="0 0 32 32" width="28" height="28" aria-hidden="true" focusable="false">'
    '<rect width="32" height="32" rx="6" class="logo-bg"/>'
    '<path d="M9 9h10M9 14h14M9 19h6" class="logo-wire" stroke-linecap="round" stroke-width="2.4"/>'
    '<path d="M17 21.5l2.6 2.6L25 18.5" class="logo-wire" fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-width="2.4"/></svg>'
)

# Umbruchstellen der Kopfzeile (px): kompakt, enger, Menü-Schalter – abhängig von der Länge der Navigation.
# Werte so wählen, dass die Kopfzeile bis zur dritten Stelle einzeilig bleibt (im Browser schmaler ziehen).
NAV_BREAKPOINTS = (1120, 1020, 960)

sitekit.configure(
    root=ROOT, site_name=SITE_NAME, site_short=SITE_SHORT, base_path=BASE_PATH,
    site_url=SITE_URL, og_image="",  # z. B. "assets/img/vorschau.webp" (1200×630)
    nav_breakpoints=NAV_BREAKPOINTS, langs=LANGS, logo_svg=LOGO_SVG,
)

if __name__ == "__main__":
    sys.exit(sitekit.run())
