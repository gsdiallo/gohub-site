# -*- coding: utf-8 -*-
"""Bibliothèque de composants et de rendu du site GoHUB."""

import html
import json
import os
import re

from content import BRAND, SERVICES, SECTORS, FAMILIES
from content2 import FAQ_HOME

BASE_URL = "https://www.gohub.com"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")

NAV = [
    ("À propos", "a-propos/index.html", [
        ("Le cabinet", "a-propos/index.html", "Histoire, vision, mission, valeurs"),
        ("Le fondateur", "a-propos/fondateur.html", "Parcours et preuves"),
        ("L'équipe", "a-propos/equipe.html", "Quatre profils, une exigence"),
        ("Déontologie & qualité", "a-propos/deontologie.html", "Nos garde-fous"),
        ("Médias & recherche", "medias.html", "Publication et film"),
    ]),
    ("Services", "services/index.html", [("Tous les services", "services/index.html", "Neuf expertises, trois familles")] + [
        (s["title"], f"services/{s['slug']}.html", s["promise"]) for s in SERVICES
    ]),
    ("Secteurs", "secteurs/index.html", [("Tous les secteurs", "secteurs/index.html", "Huit terrains d'intervention")] + [
        (s["title"], f"secteurs/{s['slug']}.html", s["short"]) for s in SECTORS
    ]),
    ("Méthodologie", "methodologie.html", None),
    ("Réalisations", "realisations/index.html", None),
    ("Ressources", "ressources/index.html", None),
    ("Contact", "contact.html", None),
]

ICONS = {
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "arrow-up-right": '<path d="M7 17 17 7M8 7h9v9"/>',
    "arrow-left": '<path d="M19 12H5M11 18l-6-6 6-6"/>',
    "check": '<path d="m20 6-11 11-5-5"/>',
    "chevron-down": '<path d="m6 9 6 6 6-6"/>',
    "menu": '<path d="M3 6h18M3 12h18M3 18h18"/>',
    "close": '<path d="M18 6 6 18M6 6l12 12"/>',
    "compass": '<circle cx="12" cy="12" r="9"/><path d="m16 8-2.5 6.5L7 17l2.5-6.5z"/>',
    "network": '<circle cx="12" cy="5" r="2.3"/><circle cx="5" cy="18" r="2.3"/><circle cx="19" cy="18" r="2.3"/><path d="M12 7.5v3.8M10.6 13 6.4 16M13.4 13l4.2 3"/>',
    "scale": '<path d="M12 3v18M5 7h14M7 7l-3 7h6zM17 7l-3 7h6zM8 21h8"/>',
    "building": '<path d="M4 21V5l8-3v19M12 21h8V9l-8-4"/><path d="M7 7h2M7 11h2M7 15h2M16 12h1M16 16h1"/>',
    "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
    "file-text": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M16 13H8M16 17H8M10 9H8"/>',
    "chart": '<path d="M3 3v18h18"/><path d="M7 15l4-5 3 3 5-7"/>',
    "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
    "layers": '<path d="m12 2 9 5-9 5-9-5z"/><path d="m3 12 9 5 9-5M3 17l9 5 9-5"/>',
    "sprout": '<path d="M7 20h10M12 20V8"/><path d="M12 8c0-3 2.5-5 6-5 0 3.5-2.5 6-6 6z"/><path d="M12 12c0-2.8-2.2-5-5-5 0 2.8 2.2 5 5 5z"/>',
    "map": '<path d="m9 3-6 3v15l6-3 6 3 6-3V3l-6 3z"/><path d="M9 3v15M15 6v15"/>',
    "heart": '<path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1.1-1.1a5.5 5.5 0 0 0-7.8 7.8l1.1 1.1L12 21l7.8-7.5 1.1-1.1a5.5 5.5 0 0 0-.1-7.8z"/>',
    "book": '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/>',
    "spark": '<path d="m12 3 1.9 5.6L20 10.5l-6.1 1.9L12 18l-1.9-5.6L4 10.5l6.1-1.9z"/>',
    "handshake": '<path d="m11 17 2 2a2 2 0 0 0 2.8 0l4.2-4.2a2 2 0 0 0 0-2.8L15 7l-3 3"/><path d="m7 11 4-4 3 3"/><path d="M3 13l3 3 2-2"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a15 15 0 0 1 0 18M12 3a15 15 0 0 0 0 18"/>',
    "shield": '<path d="M12 22s8-3.5 8-10V5l-8-3-8 3v7c0 6.5 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',
    "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/>',
    "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 2 .7 2.9a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.2-1.2a2 2 0 0 1 2.1-.5c.9.3 1.9.6 2.9.7a2 2 0 0 1 1.7 2z"/>',
    "linkedin": '<path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-4 0v7h-4V9h4v1.5A6 6 0 0 1 16 8z"/><rect x="2" y="9" width="4" height="12"/><circle cx="4" cy="4" r="2"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "calendar": '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
    "pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
    "download": '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><path d="M7 10l5 5 5-5M12 15V3"/>',
    "briefcase": '<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/>',
    "trending-up": '<path d="m3 17 6-6 4 4 8-8"/><path d="M14 7h7v7"/>',
    "route": '<circle cx="6" cy="19" r="3"/><circle cx="18" cy="5" r="3"/><path d="M8.5 17.5 15.5 6.5"/>',
    "graduation": '<path d="M22 10 12 5 2 10l10 5z"/><path d="M6 12v5c0 1.7 2.7 3 6 3s6-1.3 6-3v-5"/>',
    "gauge": '<path d="M12 14l4-4"/><path d="M3.3 18a9 9 0 1 1 17.4 0"/>',
    "settings": '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.9l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.9-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1-1.5 1.7 1.7 0 0 0-1.9.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.9 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1 1.7 1.7 0 0 0-.3-1.9l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.9.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.9-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.9V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>',
    "tag": '<path d="M20.6 13.4 12 22l-9-9V3h10l7.6 7.6a2 2 0 0 1 0 2.8z"/><circle cx="7.5" cy="7.5" r="1.2"/>',
    "alert": '<path d="M12 9v4M12 17h.01"/><path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"/>',
    "quote": '<path d="M9 11H5a4 4 0 0 1 0-8h1v8zm0 0v3a6 6 0 0 1-6 6M22 11h-4a4 4 0 0 1 0-8h1v8zm0 0v3a6 6 0 0 1-6 6"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "external": '<path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><path d="M15 3h6v6M10 14 21 3"/>',
}

SPRITE = '<svg xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false" style="position:absolute;width:0;height:0;overflow:hidden">' + "".join(
    f'<symbol id="i-{k}" viewBox="0 0 24 24">{v}</symbol>' for k, v in ICONS.items()
) + "</svg>"


def icon(name, cls="icon"):
    return f'<svg class="{cls}" aria-hidden="true" focusable="false"><use href="#i-{name}"></use></svg>'


def e(text):
    return html.escape(str(text), quote=True)


def btn(label, href, kind="primary", *, arrow=True, cls="", attrs=""):
    a = icon("arrow") if arrow else ""
    return f'<a class="btn btn--{kind} {cls}" href="{href}" {attrs}>{label}{a}</a>'


def eyebrow(text):
    return f'<p class="eyebrow">{e(text)}</p>'


def section_head(title, kicker=None, lead=None, *, center=False, split=False, id_=None):
    cls = "section-head"
    if center:
        cls += " section-head--center"
    if split:
        cls += " section-head--split"
    inner = ""
    if kicker:
        inner += eyebrow(kicker)
    inner += f"<h2>{title}</h2>"
    if lead:
        inner += f'<p class="lead">{lead}</p>'
    if split:
        return f'<div class="{cls}" id="{id_ or ""}"><div>{inner}</div></div>'
    return f'<div class="{cls}" id="{id_ or ""}">{inner}</div>'


def breadcrumb(items, base):
    parts = []
    for i, (label, href) in enumerate(items):
        if href:
            parts.append(f'<a href="{base}{href}">{e(label)}</a>')
        else:
            parts.append(f'<span aria-current="page">{e(label)}</span>')
        if i < len(items) - 1:
            parts.append('<span aria-hidden="true">/</span>')
    return f'<nav class="breadcrumb" aria-label="Fil d\'Ariane">{"".join(parts)}</nav>'


def header(base, path):
    links = []
    for label, target, children in NAV:
        href = base + target
        prefix = target[:-10] if target.endswith("index.html") else target
        active = path.startswith(prefix) if target.endswith("index.html") else path == target
        cur = ' aria-current="page"' if active else ""
        if children:
            extra = ""
            if target.startswith(("services/", "secteurs/")):
                extra = " nav__panel--wide"
            elif target.startswith("a-propos/"):
                extra = " nav__panel--sm"

            if target.startswith("services/"):
                items = ""
                for fam in FAMILIES:
                    items += f'<p class="nav__group">{e(fam["name"].replace("&", "et"))}</p>'
                    for s in SERVICES:
                        if s["family"] == fam["id"]:
                            items += f'<a href="{base}services/{s["slug"]}.html"><strong>{e(s["title"])}</strong><span>{e(s["promise"])}</span></a>'
                items += f'<a class="nav__all" href="{base}services/index.html">Tous les services {icon("arrow")}</a>'
                panel = f'<div class="nav__links">{items}</div>'
                promo = ("community.webp", "Nos expertises", "Neuf expertises,<br>une exigence", "Du diagnostic à l'installation", f"{base}services/index.html")
            elif target.startswith("secteurs/"):
                items = "".join(
                    f'<a href="{base}{c[1]}"><strong>{e(c[0])}</strong><span>{e(c[2])}</span></a>' for c in children
                )
                panel = f'<div class="nav__links">{items}</div>'
                promo = ("market.webp", "Nos terrains", "Huit secteurs,<br>une mécanique", "Décider, structurer, prouver", f"{base}secteurs/index.html")
            else:
                items = "".join(
                    f'<a href="{base}{c[1]}"><strong>{e(c[0])}</strong><span>{e(c[2])}</span></a>' for c in children
                )
                panel = f'<div class="nav__links nav__links--one">{items}</div>'
                promo = ("rice_casamance.webp", "Le cabinet", "Un parcours<br>de terrain", "Dakar · Sénégal", f"{base}a-propos/index.html")

            promo_html = (
                f'<a class="nav__promo" href="{promo[4]}">'
                f'<img src="{base}assets/img/photos/{promo[0]}" alt="" loading="lazy">'
                f'<span class="nav__promo-body"><em>{promo[1]}</em><strong>{promo[2]}</strong><span>{promo[3]}</span></span>'
                f'</a>'
            )
            links.append(
                f'<div class="nav__item has-panel"><a class="nav__link" href="{href}" aria-expanded="false"{cur}>{e(label)}{icon("chevron-down", "chev")}</a>'
                f'<div class="nav__panel{extra}">{panel}{promo_html}</div></div>'
            )
        else:
            links.append(f'<div class="nav__item"><a class="nav__link" href="{href}"{cur}>{e(label)}</a></div>')

    mobile_links = []
    for label, target, children in NAV:
        if children and target.startswith(("services/", "secteurs/", "a-propos/")):
            subs = "".join(f'<a href="{base}{c[1]}">{e(c[0])}</a>' for c in children)
            mobile_links.append(
                f'<details class="mobile-group"><summary>{e(label)}</summary>'
                f'<div class="mobile-sub">{subs}</div></details>'
            )
        else:
            mobile_links.append(f'<a class="mobile-link" href="{base}{target}">{e(label)}{icon("arrow", "icon")}</a>')
    mobile = "".join(mobile_links)

    return f'''
<header class="site-header" data-header>
  <div class="shell header__inner">
    <a class="brand" href="{base}index.html" aria-label="GoHUB — accueil">
      <img class="brand__logo" src="{base}assets/img/logo-2026.png" alt="GoHUB — Conseil en stratégie d'organisation" width="700" height="170">
    </a>
    <nav class="nav" aria-label="Navigation principale">{"".join(links)}</nav>
    <div class="header__actions">
      <a class="btn btn--primary btn--sm" href="{base}diagnostic-flash.html">Diagnostic flash {icon("arrow")}</a>
      <button class="menu-toggle" type="button" data-menu-toggle aria-expanded="false" aria-controls="mobile-nav" aria-label="Ouvrir le menu">
        {icon("menu", "icon icon-menu")}{icon("close", "icon icon-close")}
      </button>
    </div>
  </div>
</header>
<div class="mobile-nav" id="mobile-nav" data-mobile-nav>
  <nav aria-label="Navigation mobile">
    <a class="mobile-link" href="{base}index.html">Accueil {icon("arrow", "icon")}</a>
    {mobile}
  </nav>
  <a class="btn btn--primary" href="{base}diagnostic-flash.html">Demander un diagnostic flash {icon("arrow")}</a>
  <div class="mobile-nav__meta">
    <a href="mailto:{BRAND['email']}">{BRAND['email']}</a>
    <a href="tel:{BRAND['phone'].replace(' ', '')}">{BRAND['phone']}</a>
    <a href="tel:{BRAND['phone2'].replace(' ', '')}">{BRAND['phone2']}</a>
    <span>{BRAND['address']}</span>
  </div>
</div>
'''


def footer(base):
    services = "".join(f'<li><a href="{base}services/{s["slug"]}.html">{e(s["title"])}</a></li>' for s in SERVICES[:6])
    sectors = "".join(f'<li><a href="{base}secteurs/{s["slug"]}.html">{e(s["title"])}</a></li>' for s in SECTORS[:6])
    return f'''
<footer class="site-footer footer">
  <div class="shell">
    <div class="footer__top">
      <div class="footer__brand">
        <a class="brand" href="{base}index.html" aria-label="GoHUB — accueil">
          <img class="brand__logo" src="{base}assets/img/logo-2026-light.png" alt="GoHUB — Conseil en stratégie d'organisation" width="700" height="170">
        </a>
        <p class="footer__pitch">Nous installons la gouvernance, le financement et la preuve qui rendent les organisations africaines finançables, auditables et pilotables.</p>
        <p class="footer__sig">De l'intention à la preuve.</p>
      </div>
      <div>
        <h4>Services</h4>
        <ul>{services}<li><a href="{base}services/index.html">Tous les services</a></li></ul>
      </div>
      <div>
        <h4>Secteurs</h4>
        <ul>{sectors}<li><a href="{base}secteurs/index.html">Tous les secteurs</a></li></ul>
      </div>
      <div>
        <h4>Le cabinet</h4>
        <ul>
          <li><a href="{base}a-propos/index.html">À propos</a></li>
          <li><a href="{base}a-propos/fondateur.html">Le fondateur</a></li>
          <li><a href="{base}a-propos/equipe.html">L'équipe</a></li>
          <li><a href="{base}methodologie.html">Méthodologie</a></li>
          <li><a href="{base}realisations/index.html">Réalisations</a></li>
          <li><a href="{base}medias.html">Médias & recherche</a></li>
          <li><a href="{base}ressources/index.html">Ressources</a></li>
          <li><a href="{base}contact.html">Contact</a></li>
        </ul>
        <div style="margin-top:26px">
          <h4>Contact</h4>
          <div class="footer__contact">
            <a href="mailto:{BRAND['email']}">{BRAND['email']}</a>
            <a href="tel:{BRAND['phone'].replace(' ', '')}">{BRAND['phone']}</a>
            <a href="tel:{BRAND['phone2'].replace(' ', '')}">{BRAND['phone2']}</a>
            <span class="footer__address">{BRAND['address']}</span>
            <a href="{BRAND['linkedin']}" rel="noopener" target="_blank">LinkedIn {icon("arrow-up-right")}</a>
          </div>
        </div>
      </div>
    </div>
    <div class="footer__bottom">
      <p>© <span data-year>2026</span> GoHUB — {BRAND['city']}. Tous droits réservés.</p>
      <div class="footer__legal">
        <a href="{base}mentions-legales.html">Mentions légales</a>
        <a href="{base}politique-confidentialite.html">Confidentialité</a>
        <a href="{base}ressources/guide-localisation-ready.html">Grille Localisation Ready</a>
      </div>
    </div>
    <div class="footer__word" aria-hidden="true">GoHUB</div>
  </div>
</footer>
<button class="to-top" type="button" data-to-top aria-label="Revenir en haut de la page">{icon("arrow")}</button>
'''


def page(path, title, description, body, *, base_url=BASE_URL, schema=None, og_image="assets/img/og-gohub.jpg", noindex=False, body_class=""):
    depth = path.count("/")
    base = "../" * depth
    canonical = f"{base_url}/{path}" if path != "index.html" else f"{base_url}/"
    og = f"{base_url}/{og_image}"
    schema_html = ""
    if schema:
        data = schema if isinstance(schema, list) else [schema]
        schema_html = "\n".join(
            f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in data
        )
    robots = '<meta name="robots" content="noindex, follow">' if noindex else '<meta name="robots" content="index, follow, max-image-preview:large">'
    if depth:
        def _fix(m):
            attr, url = m.group(1), m.group(2)
            if url.startswith(("http", "mailto:", "tel:", "#", "../", "/", "data:", "javascript:")):
                return m.group(0)
            return f'{attr}="{base}{url}"'
        body = re.sub(r'(href|src)="([^"]+)"', _fix, body)

    html_doc = f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
{robots}
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="GoHUB">
<meta property="og:locale" content="fr_FR">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(description)}">
<meta name="twitter:image" content="{og}">
<meta name="theme-color" content="#0F172A">
<meta name="color-scheme" content="light">
<link rel="icon" type="image/png" sizes="32x32" href="{base}assets/img/favicon-32.png">
<link rel="apple-touch-icon" sizes="180x180" href="{base}assets/img/favicon-180.png">
<link rel="preload" href="{base}assets/fonts/Fraunces-normal-300_700-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{base}assets/fonts/Inter-normal-300_700-latin.woff2" as="font" type="font/woff2" crossorigin>
<script>document.documentElement.classList.add("js");</script>
<link rel="stylesheet" href="{base}assets/css/styles.css?v=3.6">
{schema_html}
</head>
<body class="{body_class}">
<a class="skip-link" href="#main">Aller au contenu</a>
{SPRITE}
{header(base, path)}
<main id="main">
{body}
</main>
{footer(base)}
<script src="{base}assets/js/main.js?v=3.6" defer></script>
</body>
</html>'''
    out = os.path.join(SITE, path.replace("/", os.sep))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(html_doc)
    return out


def page_hero(kicker, title, lead, *, crumbs=None, aside=None, base="", image=None, subtitle=None):
    cr = breadcrumb(crumbs, base) if crumbs else ""
    aside_html = ""
    if aside:
        aside_html = f'<div class="page-hero__aside">{aside}</div>'
    return f'''
<section class="page-hero">
  <div class="shell">
    {cr}
    <div class="page-hero__grid">
      <div>
        {eyebrow(kicker)}
        <h1>{title}</h1>
        {f'<p class="page-hero__sub">{subtitle}</p>' if subtitle else ''}
        <p class="lead">{lead}</p>
      </div>
      {aside_html}
    </div>
  </div>
</section>
'''


def cta_band(base, title="La prochaine décision n'attend pas.", text="Une heure et demie suffit pour savoir si nous sommes le bon cabinet. Sans engagement, avec un avis clair à la fin.", primary="Demander un diagnostic flash", secondary="Voir nos services", secondary_href="services/index.html"):
    return f'''
<section class="section">
  <div class="shell">
    <div class="cta-band reveal">
      <div class="cta-band__grid">
        <div>
          {eyebrow("Prochaine étape")}
          <h2>{title}</h2>
          <p>{text}</p>
        </div>
        <div class="btn-row" style="justify-content:flex-end">
          {btn(primary, base + "diagnostic-flash.html", "ochre")}
          {btn(secondary, base + secondary_href, "outline-light", arrow=False)}
        </div>
      </div>
    </div>
  </div>
</section>
'''


def service_card(s, base):
    return f'''
<a class="card-link reveal" href="{base}services/{s['slug']}.html">
  <article class="card svc-card">
    <div class="svc-card__top">
      <span class="svc-card__idx">{s['num']}</span>
      <span class="svc-card__arrow">{icon("arrow")}</span>
    </div>
    <h3>{e(s['title'])}</h3>
    <p>{e(s['card'])}</p>
  </article>
</a>'''


def sector_tile(s, base):
    return f'''<a class="sector-tile" href="{base}secteurs/{s['slug']}.html">
  {icon(s['icon'], "sector-tile__icon")}
  <div><h3>{e(s['title'])}</h3><span>{e(s['short'].split(',')[0])}</span></div>
</a>'''


def quote_card(text, source):
    return f'''<figure class="quote-card reveal">
  {icon("quote", "quote-card__mark")}
  <p>{e(text)}</p>
  <footer>{e(source)}</footer>
</figure>'''


def accordion(items, *, prefix="faq"):
    rows = []
    for i, (q, a) in enumerate(items):
        pid = f"{prefix}-{i}"
        rows.append(f'''<div class="accordion__item">
  <h3 style="margin:0"><button class="accordion__btn" type="button" aria-expanded="false" aria-controls="{pid}">{e(q)}<span class="accordion__icon" aria-hidden="true"></span></button></h3>
  <div class="accordion__panel" id="{pid}" role="region"><div class="accordion__panel-inner">{a}</div></div>
</div>''')
    return f'<div class="accordion" data-accordion>{"".join(rows)}</div>'


def form_contact(base, compact=False):
    return f'''
<form class="form" data-form action="#" method="post" novalidate>
  <div class="form-row">
    <div class="field">
      <label for="name">Nom et prénom <span class="req">*</span></label>
      <input id="name" name="name" type="text" autocomplete="name" required placeholder="Votre nom">
      <span class="field__error">Merci d'indiquer votre nom.</span>
    </div>
    <div class="field">
      <label for="org">Organisation <span class="req">*</span></label>
      <input id="org" name="org" type="text" autocomplete="organization" required placeholder="Nom de votre organisation">
      <span class="field__error">Merci d'indiquer votre organisation.</span>
    </div>
  </div>
  <div class="form-row">
    <div class="field">
      <label for="email">Adresse e-mail <span class="req">*</span></label>
      <input id="email" name="email" type="email" autocomplete="email" required placeholder="prenom@organisation.org">
      <span class="field__error">Merci d'indiquer une adresse valide.</span>
    </div>
    <div class="field">
      <label for="phone">Téléphone</label>
      <input id="phone" name="phone" type="tel" autocomplete="tel" placeholder="+221 ...">
    </div>
  </div>
  <div class="form-row">
    <div class="field">
      <label for="type">Type d'organisation</label>
      <select id="type" name="type">
        <option value="">Sélectionner</option>
        <option>ONG nationale</option>
        <option>ONG internationale</option>
        <option>Association / fondation</option>
        <option>Réseau / faîtière</option>
        <option>Coopérative</option>
        <option>Programme / projet</option>
        <option>Bailleur / partenaire technique</option>
        <option>Institution publique</option>
        <option>Entreprise / entreprise sociale</option>
      </select>
    </div>
    <div class="field">
      <label for="need">Votre besoin</label>
      <select id="need" name="need">
        <option value="">Sélectionner</option>
        <option>Diagnostic flash</option>
        <option>Stratégie et cap</option>
        <option>Gouvernance et organisation</option>
        <option>Localisation / financement direct</option>
        <option>Suivi-évaluation et preuve</option>
        <option>Ressources humaines</option>
        <option>Procédures et conformité</option>
        <option>Autre</option>
      </select>
    </div>
  </div>
  <div class="field">
    <label for="message">Ce qui bloque, en quelques lignes <span class="req">*</span></label>
    <textarea id="message" name="message" required placeholder="Contexte, échéance, décision à prendre..."></textarea>
    <span class="field__hint">Pas besoin d'un brief complet. Trois phrases suffisent pour préparer l'échange.</span>
    <span class="field__error">Merci de décrire brièvement votre situation.</span>
  </div>
  <label class="check">
    <input type="checkbox" name="consent" required>
    <span>J'accepte que GoHUB utilise ces informations pour répondre à ma demande, conformément à la <a href="{base}politique-confidentialite.html" style="text-decoration:underline">politique de confidentialité</a>. <span class="req">*</span></span>
  </label>
  <div class="form__success" role="status">Merci. Votre message est enregistré. Nous revenons vers vous sous deux jours ouvrés.</div>
  <button class="btn btn--primary btn--lg" type="submit" data-label="Envoyer ma demande">Envoyer ma demande {icon("arrow")}</button>
  <p class="field__hint">Réponse sous deux jours ouvrés. Aucune newsletter automatique.</p>
</form>'''
