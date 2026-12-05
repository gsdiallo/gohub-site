# -*- coding: utf-8 -*-
"""Pages secondaires : réalisations, ressources, contact, pages légales."""

import re
import unicodedata

from content import BRAND, SERVICES, SECTORS
from content2 import CASES, RESOURCES, VERBATIMS, FAQ_HOME
from site_lib import (
    BASE_URL, btn, icon, e, eyebrow, section_head, page, page_hero,
    cta_band, accordion, form_contact, breadcrumb,
)

from pages_core import crumb_schema


def slugify(text):
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    text = re.sub(r"[^a-zA-Z0-9]+", "-", text).strip("-").lower()
    return text


def render_blocks(blocks, toc=None):
    out = []
    for kind, val in blocks:
        if kind == "p":
            out.append(f"<p>{e(val)}</p>")
        elif kind == "h2":
            sid = slugify(val)
            if toc is not None:
                toc.append((sid, val))
            out.append(f'<h2 id="{sid}">{e(val)}</h2>')
        elif kind == "h3":
            out.append(f"<h3>{e(val)}</h3>")
        elif kind == "ul":
            items = "".join(f"<li>{e(x)}</li>" for x in val)
            out.append(f'<ul class="article-list">{items}</ul>')
        elif kind == "quote":
            out.append(f'<blockquote class="quote">{e(val)}</blockquote>')
        elif kind == "callout":
            title, text = val
            out.append(f'<div class="callout"><strong>{e(title)}</strong>{e(text)}</div>')
        elif kind == "table":
            head = "".join(f"<th>{e(h)}</th>" for h in val["headers"])
            rows = "".join("<tr>" + "".join(f"<td>{e(c)}</td>" for c in row) + "</tr>" for row in val["rows"])
            out.append(f'<div class="table-wrap"><table><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>')
    return "\n".join(out)


# ---------------------------------------------------------------------------
# RÉALISATIONS
# ---------------------------------------------------------------------------

def build_cases_index():
    cards = ""
    for c in CASES:
        cards += f'''<article class="case-card reveal">
  <div class="case-card__media"><img src="assets/img/photos/{c['image']}" alt="" loading="lazy"></div>
  <div class="case-card__body">
    <div class="case-card__kicker">{e(c['kicker'])} · {e(c['year'])}</div>
    <h3>{e(c['title'])}</h3>
    <p>{e(c['excerpt'])}</p>
    <div class="mt-6" style="margin-top:22px"><a class="link-arrow" href="realisations/{c['slug']}.html">Lire l'étude de cas {icon("arrow")}</a></div>
  </div>
</article>'''

    quotes = "".join(f'''<figure class="quote-card reveal">
  {icon("quote", "quote-card__mark")}
  <p>{e(t)}</p>
  <footer>{e(s)}</footer>
</figure>''' for t, s in VERBATIMS)

    body = f'''
{page_hero(
    "Réalisations",
    "Des cas, pas des logos.",
    "Des situations réelles, documentées avec le problème, l'action et le résultat. Nous publions avec l'accord des organisations et nous anonymisons lorsque ce n'est pas possible.",
    crumbs=[("Accueil", "index.html"), ("Réalisations", None)],
    aside='<span class="k">Notre règle</span><p>Nous ne dirons pas qu’un résultat obtenu dans une organisation est automatiquement reproductible chez un client. Nous décrivons ce qui a été fait, et ce que cela enseigne.</p>',
)}

<section class="section section--paper section--flush-top" style="padding-top:0">
  <div class="shell">
    <div class="notice" style="margin-bottom:48px">
      {icon("alert")}
      <div><strong>Sur la nature de ces cas.</strong> Le cabinet a été créé en 2026. Les cas présentés sont issus du parcours du fondateur, avant la création de GoHUB, et sont identifiés comme tels. Les organisations sont citées avec leur accord ou anonymisées.</div>
    </div>
    <div class="stack" style="display:grid;gap:24px">{cards}</div>
  </div>
</section>

<section class="section section--ink">
  <div class="shell">
    {section_head("Ce que ces parcours démontrent.", "Résultats obtenus", "Chaque cas renvoie à une situation documentée, avec son contexte et ses limites.", split=True)}
    <div class="grid grid--3">
      <div class="card card--ink"><div class="card__icon">{icon("route")}</div><h3>Conduire</h3><p>Une transformation institutionnelle menée de bout en bout, du cadrage à la bascule.</p></div>
      <div class="card card--ink"><div class="card__icon">{icon("trending-up")}</div><h3>Faire croître</h3><p>Une croissance du portefeuille pays obtenue par la discipline, pas par un contrat unique.</p></div>
      <div class="card card--ink"><div class="card__icon">{icon("shield")}</div><h3>Prouver</h3><p>Des résultats documentés, des limites explicites, des leçons transférables.</p></div>
    </div>
  </div>
</section>

<section class="section section--paper">
  <div class="shell">
    <div class="grid grid--2" style="gap:56px;align-items:start">
      <div>
        {eyebrow("Notre règle de preuve")}
        <h2 style="font-size:2.2rem">Pourquoi vous ne verrez pas un mur de logos.</h2>
      </div>
      <div>
        <p>Un cabinet naissant n'a pas de références clients. Il a un parcours. La crédibilité se construit en racontant ce parcours avec précision, chiffres et responsabilités — et en s'interdisant tout ce qui n'est pas démontrable.</p>
        <p>Nous pouvons citer les montants de portefeuilles dirigés, les effectifs supervisés, les pays d'implantation, les bailleurs négociés, les publications. Nous ne citerons pas un bailleur comme « client » si le contrat était porté par une autre structure. Nous demanderons l'autorisation écrite avant toute étude de cas nominative.</p>
        <div class="callout mt-6" style="margin-top:24px"><strong>La conséquence pratique</strong>Nos études de cas sont plus longues à produire et plus utiles en rendez-vous. Elles disent ce qui a été fait, dans quel contexte, avec quel résultat — et ce que cela ne prouve pas.</div>
        <div class="mt-6" style="margin-top:24px"><a class="link-arrow" href="a-propos/deontologie.html">Lire notre charte déontologique {icon("arrow")}</a></div>
      </div>
    </div>
  </div>
</section>

<section class="section section--sand">
  <div class="shell">
    <div class="section-head">
      {eyebrow("Témoignages")}
      <h2>Les mots que nous entendons.</h2>
      <p class="lead">Verbatims recueillis en diagnostic, anonymisés. Les témoignages nominatifs seront publiés au fur et à mesure des accords écrits — pas avant.</p>
    </div>
    <div class="quote-grid">{quotes}</div>
  </div>
</section>

{cta_band("")}
'''
    schema = [
        {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Réalisations — GoHUB", "url": f"{BASE_URL}/realisations/"},
        crumb_schema([("Accueil", "index.html"), ("Réalisations", "realisations/index.html")]),
    ]
    return page(
        "realisations/index.html",
        "Réalisations & études de cas — GoHUB",
        "Quatre études de cas documentées : localisation d'une ONG, croissance de 46 %, innovation en santé communautaire, modernisation de l'administration.",
        body,
        schema=schema,
    )


def build_case(c):
    actions = "".join(
        f'<li><div><h3>{e(t)}</h3><p>{e(d)}</p></div></li>' for t, d in c["action"]
    )
    results = "".join(f"<li>{icon('check')}{e(l)}</li>" for n, l in c["results"])
    publication_html = ""
    if c["slug"] == "sante-communautaire-mhealth":
        publication_html = (
            '<div class="callout" style="margin-top:36px"><strong>Publication scientifique</strong>'
            'MacDonald M. E., Diallo G. S. — « Socio-cultural contextual factors that contribute to the uptake of a mobile health intervention to enhance maternal health care in rural Senegal », 2019. '
            '<a href="https://pubmed.ncbi.nlm.nih.gov/31511028/" target="_blank" rel="noopener" style="text-decoration:underline">Lire sur PubMed</a> · <a href="../medias.html" style="text-decoration:underline">Voir la recherche et le film</a>.'
            '</div>'
        )
    service = next(s for s in SERVICES if s["slug"] == c["service"])

    crumbs = [("Accueil", "index.html"), ("Réalisations", "realisations/index.html"), (c["title"], None)]
    body = f'''
{page_hero(
    c["kicker"],
    c["title"],
    c["excerpt"],
    crumbs=crumbs,
    aside=f'<span class="k">Repères</span><p><strong>{e(c["year"])}</strong><br>{e(next(s["title"] for s in SECTORS if s["slug"] == c["sector"]))}</p>',
)}

<section class="section section--paper section--flush-top" style="padding-top:0">
  <div class="shell">
    <div class="image-band">
      <img src="assets/img/photos/{c['image']}" alt="{e(c['title'])}" loading="lazy">
      <div class="image-band__body">
        <p style="font-family:var(--font-display);font-size:clamp(1.4rem,2.6vw,2.1rem);line-height:1.3;color:var(--sand);margin:0">{e(c['excerpt'])}</p>
      </div>
    </div>
    <div class="article mt-14" style="margin:56px auto 0">
      <div class="article-meta">
        <span>{e(c['year'])}</span><span>{e(next(s['title'] for s in SECTORS if s['slug'] == c['sector']))}</span>
      </div>
      <h2>Le contexte</h2>
      <p>{e(c['context'])}</p>
      <h2>Le problème</h2>
      <p>{e(c['problem'])}</p>
      <h2>Ce que nous avons fait</h2>
      <ol class="num-list" style="list-style:none;padding:0">{actions}</ol>
      <h2>Ce que cela a changé</h2>
      <ul class="check-list">{results}</ul>
      <h2>Ce que cela enseigne</h2>
      <p>{e(c['lesson'])}</p>
      <blockquote class="quote">{e(c['quote'])}<cite>{e(BRAND['founder'])}</cite></blockquote>
      {publication_html}
      <div class="callout" style="margin-top:36px"><strong>Nature du cas</strong>{e(c['disclaimer'])}</div>
    </div>
  </div>
</section>

<section class="section section--sand">
  <div class="shell">
    <div class="grid grid--2" style="gap:48px;align-items:center">
      <div>
        {eyebrow("Le service mobilisé")}
        <h2 style="font-size:2rem">{e(service['title'])}</h2>
        <p style="color:var(--muted)">{e(service['promise'])}</p>
        <div class="mt-6" style="margin-top:22px"><a class="link-arrow" href="../services/{service['slug']}.html">Voir le service {icon("arrow")}</a></div>
      </div>
      <div class="card" style="padding:32px">
        <h3 style="font-size:1.2rem">Un contexte comparable ?</h3>
        <p>Le diagnostic flash permet de qualifier votre situation et de savoir si ce type de mission a du sens.</p>
        <div class="mt-6" style="margin-top:22px">{btn("Réserver un créneau", "../diagnostic-flash.html", "primary")}</div>
      </div>
    </div>
  </div>
</section>

{cta_band("../")}
'''
    schema = [
        {"@context": "https://schema.org", "@type": "Article", "headline": c["title"], "description": c["excerpt"],
         "author": {"@type": "Person", "name": BRAND["founder"]},
         "publisher": {"@type": "Organization", "name": "GoHUB"},
         "url": f"{BASE_URL}/realisations/{c['slug']}.html"},
        crumb_schema([("Accueil", "index.html"), ("Réalisations", "realisations/index.html"), (c["title"], f"realisations/{c['slug']}.html")]),
    ]
    return page(
        f"realisations/{c['slug']}.html",
        f"{c['title']} — étude de cas | GoHUB",
        c["excerpt"],
        body,
        schema=schema,
        og_image=f"assets/img/photos/{c['image']}",
    )


# ---------------------------------------------------------------------------
# RESSOURCES
# ---------------------------------------------------------------------------

def build_resources_index():
    featured = next(r for r in RESOURCES if r["featured"])
    cards = ""
    for r in RESOURCES:
        cards += f'''<a class="card-link reveal" href="ressources/{r['slug']}.html" data-type="{r['type']}">
  <article class="card res-card" style="padding:0;overflow:hidden">
    <div class="res-card__img" style="margin:0;border-radius:0"><img src="assets/img/photos/{r['image']}" alt="" loading="lazy"></div>
    <div style="padding:24px;display:flex;flex-direction:column;flex:1">
      <div class="res-card__type">{e(r['type_label'])}</div>
      <h3>{e(r['title'])}</h3>
      <p style="font-size:.88rem;color:var(--muted)">{e(r['excerpt'])}</p>
      <div class="res-card__meta"><span>{e(r['date'])}</span><span>{e(r['read'])}</span></div>
    </div>
  </article>
</a>'''

    body = f'''
{page_hero(
    "Ressources",
    "Ce que nous savons, mis par écrit.",
    "Notes d'analyse, guides et outils. Pas de contenu sans chiffre, sans exemple ou sans position. Tout ce qui est publié ici a été utilisé dans une mission.",
    crumbs=[("Accueil", "index.html"), ("Ressources", None)],
    aside='<span class="k">La règle</span><p>Trois cents mots, une idée, une preuve, une conclusion opérationnelle. Un contenu long et vague est enregistré et jamais ouvert.</p>',
)}

<section class="section section--paper">
  <div class="shell">
    <a class="card-link" href="ressources/{featured['slug']}.html">
      <article class="case-card" style="margin-bottom:52px">
        <div class="case-card__media"><img src="assets/img/photos/{featured['image']}" alt="" loading="lazy"></div>
        <div class="case-card__body">
          <div class="case-card__kicker">À la une · {e(featured['type_label'])}</div>
          <h2 style="font-size:clamp(1.6rem,2.6vw,2.2rem)">{e(featured['title'])}</h2>
          <p>{e(featured['excerpt'])}</p>
          <div class="res-card__meta" style="margin-top:auto"><span>{e(featured['date'])}</span><span>{e(featured['read'])}</span></div>
        </div>
      </article>
    </a>

    <div class="filters" data-filter-group data-filter-target="#res-grid">
      <button class="tag is-active" type="button" data-filter="all">Tout</button>
      <button class="tag" type="button" data-filter="article">Articles</button>
      <button class="tag" type="button" data-filter="guide">Guides</button>
      <button class="tag" type="button" data-filter="outil">Outils</button>
      <button class="tag" type="button" data-filter="publication">Publications</button>
    </div>
    <div class="grid grid--3" id="res-grid">{cards}</div>
  </div>
</section>

<section class="section section--ink">
  <div class="shell">
    <div class="grid grid--2" style="align-items:center;gap:56px">
      <div>
        {eyebrow("La note trimestrielle")}
        <h2>Recevoir l'analyse, pas la newsletter.</h2>
        <p class="lead">Une note par trimestre : un changement du secteur, ce qu'il change pour les organisations, et une décision à prendre. Pas de contenu promotionnel.</p>
      </div>
      <div>
        <form class="form" data-form action="#" method="post" novalidate>
          <div class="field">
            <label for="nl-email" style="color:var(--sand)">Votre adresse e-mail <span class="req">*</span></label>
            <input id="nl-email" name="email" type="email" required placeholder="prenom@organisation.org">
            <span class="field__error">Merci d'indiquer une adresse valide.</span>
          </div>
          <label class="check" style="color:var(--muted-dark)"><input type="checkbox" required> <span>J'accepte de recevoir la note trimestrielle et je peux me désinscrire à tout moment.</span></label>
          <div class="form__success" role="status" style="background:rgba(196,136,60,.14);border-color:rgba(196,136,60,.4);color:var(--sand)">Merci. Vous recevrez la prochaine note trimestrielle.</div>
          <button class="btn btn--light" type="submit" data-label="Recevoir la note">Recevoir la note {icon("arrow")}</button>
        </form>
      </div>
    </div>
  </div>
</section>

{cta_band("")}
'''
    schema = [
        {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Ressources — GoHUB", "url": f"{BASE_URL}/ressources/"},
        crumb_schema([("Accueil", "index.html"), ("Ressources", "ressources/index.html")]),
    ]
    return page(
        "ressources/index.html",
        "Ressources — articles, guides et outils | GoHUB",
        "Articles, guides et outils sur la localisation, la gouvernance, la preuve et le pilotage des organisations de développement en Afrique de l'Ouest.",
        body,
        schema=schema,
    )


def build_resource(r):
    toc = []
    content = render_blocks(r["body"], toc)
    toc_html = "".join(f'<li><a href="#{sid}">{e(title)}</a></li>' for sid, title in toc)
    related = [x for x in RESOURCES if x["slug"] != r["slug"]][:2]
    related_html = "".join(f'''<a class="card-link" href="../ressources/{x['slug']}.html">
  <article class="card res-card"><div class="res-card__type">{e(x['type_label'])}</div><h3 style="font-size:1.1rem">{e(x['title'])}</h3><p style="font-size:.85rem">{e(x['excerpt'])}</p></article>
</a>''' for x in related)

    link_html = ""
    if r.get("link"):
        link_html = (
            '<div class="callout" style="margin-top:28px"><strong>Référence scientifique</strong>'
            'Publication indexée, consultable sur PubMed. '
            f'<a href="{r["link"]}" target="_blank" rel="noopener" style="text-decoration:underline">Lire la publication</a> · <a href="../medias.html" style="text-decoration:underline">Voir la recherche et le film</a>.'
            '</div>'
        )

    guide_cta = ""
    if r["type"] in ("guide", "outil"):
        guide_cta = f'''
<div class="callout" style="margin-top:36px">
  <strong>Recevoir la version complète</strong>
  Ce document est disponible au format PDF, avec la trame utilisable. Demandez-le via le formulaire de contact : il est envoyé sous deux jours ouvrés, sans condition.
  <div style="margin-top:16px">{btn("Demander le document", "../contact.html", "primary", arrow=True)}</div>
</div>'''

    crumbs = [("Accueil", "index.html"), ("Ressources", "ressources/index.html"), (r["type_label"], "ressources/index.html"), (r["title"], None)]
    body = f'''
{page_hero(
    r["type_label"],
    r["title"],
    r["excerpt"],
    crumbs=crumbs,
    aside=f'<span class="k">Repères</span><p>{e(r["date"])}<br>{e(r["read"])}<br>{e(r["author"])}</p>',
)}

<section class="section section--paper section--flush-top" style="padding-top:0">
  <div class="shell">
    <div class="image-band" style="min-height:340px">
      <img src="assets/img/photos/{r['image']}" alt="" loading="lazy">
    </div>
    <div class="with-aside mt-14" style="margin-top:56px">
      <article class="article">
        <div class="article-meta"><span>{e(r['type_label'])}</span><span>{e(r['date'])}</span><span>{e(r['read'])}</span><span>{e(r['author'])}</span></div>
        {content}
        {link_html}
        {guide_cta}
        <div class="callout" style="margin-top:36px">
          <strong>Un sujet voisin ?</strong>
          Le diagnostic flash permet de qualifier votre situation en une heure et demie. Gratuit, sans engagement, avec un avis clair à la fin.
          <div style="margin-top:16px">{btn("Réserver un créneau", "../diagnostic-flash.html", "ghost")}</div>
        </div>
      </article>
      <aside>
        <div class="aside-box">
          <h4>Dans cet article</h4>
          <ul>{toc_html}</ul>
          <div class="aside-cta">{btn("Diagnostic flash", "../diagnostic-flash.html", "primary", cls="btn--sm btn--block")}</div>
        </div>
      </aside>
    </div>
  </div>
</section>

<section class="section section--sand">
  <div class="shell">
    {section_head("À lire ensuite.", "Pour aller plus loin", split=True)}
    <div class="grid grid--2">{related_html}</div>
  </div>
</section>

{cta_band("../")}
'''
    schema = [
        {"@context": "https://schema.org", "@type": "Article", "headline": r["title"], "description": r["excerpt"],
         "datePublished": r["date_iso"], "author": {"@type": "Person", "name": r["author"]},
         "publisher": {"@type": "Organization", "name": "GoHUB"}, "url": f"{BASE_URL}/ressources/{r['slug']}.html"},
        crumb_schema([("Accueil", "index.html"), ("Ressources", "ressources/index.html"), (r["title"], f"ressources/{r['slug']}.html")]),
    ]
    return page(
        f"ressources/{r['slug']}.html",
        f"{r['title']} — GoHUB",
        r["excerpt"],
        body,
        schema=schema,
        og_image=f"assets/img/photos/{r['image']}",
    )


# ---------------------------------------------------------------------------
# CONTACT & DIAGNOSTIC
# ---------------------------------------------------------------------------

def build_contact():
    body = f'''
{page_hero(
    "Contact",
    "Parlons de la décision qui bloque.",
    "Pas besoin d'un brief complet. Trois phrases sur ce qui vous empêche d'avancer suffisent pour préparer l'échange. Nous répondons sous deux jours ouvrés.",
    crumbs=[("Accueil", "index.html"), ("Contact", None)],
    aside='<span class="k">Réponse</span><p>Deux jours ouvrés<br>Par e-mail ou téléphone<br>Dakar, Sénégal<br>Français · anglais · wolof</p>',
)}

<section class="section section--paper">
  <div class="shell">
    <div class="grid grid--1-2" style="gap:56px;align-items:start">
      <div>
        <div class="contact-card contact-card--image">
          <img class="contact-card__bg" src="assets/img/photos/contact_wheat.webp" alt="" loading="lazy">
          <div class="contact-card__inner">
            <img class="contact-card__logo" src="assets/img/logo-full-dark-2026.png" alt="GoHUB — Conseil en stratégie d'organisation" width="320" height="336" loading="lazy">
            <p class="contact-card__lead">Le plus simple pour une première prise de contact.</p>
            <div class="contact-card__links">
              <a href="mailto:{BRAND['email']}">{BRAND['email']}</a>
              <a href="tel:{BRAND['phone'].replace(' ', '')}">{BRAND['phone']}</a>
              <a href="tel:{BRAND['phone2'].replace(' ', '')}">{BRAND['phone2']}</a>
              <a href="https://wa.me/{BRAND['whatsapp'].replace(' ', '').replace('+', '')}" rel="noopener" target="_blank">WhatsApp {icon("arrow-up-right")}</a>
            </div>
            <hr class="divider">
            <p class="meta">Adresse</p>
            <p class="contact-card__address">{BRAND['address']}<br>Sur rendez-vous</p>
            <hr class="divider">
            <p class="meta">LinkedIn</p>
            <a href="{BRAND['linkedin']}" rel="noopener" target="_blank">GoHUB {icon("arrow-up-right")}</a>
          </div>
        </div>
        <div class="callout" style="margin-top:20px">
          <strong>Ce que nous ne faisons pas par e-mail</strong>
          Pas de devis détaillé sans cadrage, pas de réponse à un appel d'offres en moins de cinq jours, pas d'avis juridique.
        </div>
      </div>
      <div>
        {eyebrow("Formulaire")}
        <h2 style="font-size:2rem">Décrivez la situation.</h2>
        <p style="color:var(--muted);margin-bottom:28px">Plus le message est concret, plus la réponse est utile. Une échéance, un bailleur, une décision à prendre : c'est suffisant.</p>
        {form_contact("")}
      </div>
    </div>
  </div>
</section>

<section class="section section--sand">
  <div class="shell">
    <div class="grid grid--3">
      <div class="card"><div class="card__icon">{icon("clock")}</div><h3>Deux jours ouvrés</h3><p>Chaque message reçoit une réponse personnelle, pas un accusé automatique. Si nous ne sommes pas la bonne personne, nous le disons.</p></div>
      <div class="card"><div class="card__icon">{icon("calendar")}</div><h3>Une heure et demie</h3><p>Le diagnostic flash se déroule en visioconférence ou à Dakar. Il est gratuit et sans engagement.</p></div>
      <div class="card"><div class="card__icon">{icon("shield")}</div><h3>Confidentiel</h3><p>Un accord de confidentialité est signé avant tout échange de documents sensibles.</p></div>
    </div>
  </div>
</section>

<section class="section section--paper">
  <div class="shell shell--narrow">
    {section_head("Avant de nous écrire.", "Questions fréquentes", center=True)}
    {accordion(FAQ_HOME[:4], prefix="contact-faq")}
  </div>
</section>
'''
    schema = [
        {"@context": "https://schema.org", "@type": "ContactPage", "name": "Contact — GoHUB", "url": f"{BASE_URL}/contact.html"},
        crumb_schema([("Accueil", "index.html"), ("Contact", "contact.html")]),
    ]
    return page(
        "contact.html",
        "Contact — GoHUB, Dakar",
        "Écrivez à GoHUB : diagnostic flash gratuit d'une heure et demie, réponse sous deux jours ouvrés. Cabinet de conseil à Dakar, Sénégal.",
        body,
        schema=schema,
    )


def build_diagnostic():
    steps = [
        ("Avant", "Vous remplissez le formulaire en trois phrases. Nous préparons l'échange avec ce que nous pouvons lire publiquement sur votre organisation."),
        ("Pendant", "Une heure et demie avec le fondateur ou un associé senior. Nous écoutons, nous reformulons, nous testons l'adéquation. Nous ne vendons pas."),
        ("Après", "Vous repartez avec un avis clair. Si la suite a du sens, une note de compréhension de deux pages vous est envoyée sous deux jours ouvrés."),
    ]
    steps_html = "".join(
        f'''<div class="process__step"><span class="process__n">0{i + 1}</span><h3>{e(t)}</h3><p>{e(d)}</p></div>'''
        for i, (t, d) in enumerate(steps)
    )
    faq = [
        ("Est-ce vraiment gratuit ?", "Oui. Le diagnostic flash est un investissement commercial : il nous permet de qualifier une opportunité et de vous montrer notre façon de travailler. Il n'y a aucune obligation d'achat."),
        ("Avec qui se déroule l'échange ?", "Avec le fondateur ou un associé senior, jamais avec un commercial. La personne qui vous écoute est celle qui conduirait la mission."),
        ("Que se passe-t-il si nous ne sommes pas le bon cabinet ?", "Nous vous le disons pendant l'échange et nous vous orientons vers un confrère, un expert-comptable ou un avocat si c'est ce dont vous avez besoin. Nous préférons perdre une mission que perdre une réputation."),
    ]

    body = f'''
{page_hero(
    "Diagnostic flash",
    "Une heure et demie pour savoir où vous mettez les pieds.",
    "Un échange avec le fondateur, sans engagement, pour qualifier le problème réel et décider si une mission a du sens. À la fin, un avis clair — pas une proposition commerciale.",
    crumbs=[("Accueil", "index.html"), ("Diagnostic flash", None)],
    aside='<span class="k">L’offre</span><p>Une heure et demie<br>Gratuit<br>Visioconférence ou Dakar<br>Réponse sous deux jours</p>',
)}

<section class="section section--paper">
  <div class="shell">
    <div class="grid grid--2-1" style="gap:56px;align-items:start">
      <div>
        {eyebrow("Comment ça se passe")}
        <h2>Trois temps, aucune vente.</h2>
        <div class="process process--3" style="margin-top:34px">{steps_html}</div>
        <h2 style="margin-top:56px">Ce que vous obtenez.</h2>
        <ul class="check-list" style="margin-top:20px">
          <li>{icon("check")}<span><strong>Une reformulation du problème.</strong> Ce que nous avons entendu, en une phrase que vous pouvez valider ou corriger.</span></li>
          <li>{icon("check")}<span><strong>Un avis d'adéquation.</strong> Nous sommes le bon cabinet, ou nous ne le sommes pas — et pourquoi.</span></li>
          <li>{icon("check")}<span><strong>Une première lecture des priorités.</strong> Trois sujets qui, selon nous, méritent d'être traités en premier.</span></li>
          <li>{icon("check")}<span><strong>Une note de compréhension.</strong> Une note sous deux jours ouvrés, si la suite a du sens.</span></li>
        </ul>
        <div class="callout" style="margin-top:32px"><strong>Ce que ce n'est pas</strong>Pas un audit gratuit, pas une séance de conseil déguisée, pas un rendez-vous commercial. Si vous cherchez une réponse détaillée en une heure et demie, ce n'est pas le bon format.</div>
      </div>
      <div class="card" style="padding:30px">
        {eyebrow("Réserver")}
        <h3 style="font-size:1.5rem">Demander un créneau</h3>
        <p style="color:var(--muted);font-size:.9rem;margin-bottom:20px">Nous proposons quelques créneaux par semaine. Remplissez ce formulaire : nous confirmons sous deux jours ouvrés.</p>
        {form_contact("")}
      </div>
    </div>
  </div>
</section>

<section class="section section--sand">
  <div class="shell shell--narrow">
    {section_head("Questions fréquentes.", "Bon à savoir", center=True)}
    {accordion(faq, prefix="diag-faq")}
  </div>
</section>
'''
    schema = [
        {"@context": "https://schema.org", "@type": "Service", "name": "Diagnostic flash GoHUB",
         "description": "Échange gratuit d'une heure et demie pour qualifier un besoin de conseil.", "provider": {"@type": "Organization", "name": "GoHUB"}},
        crumb_schema([("Accueil", "index.html"), ("Diagnostic flash", "diagnostic-flash.html")]),
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq
        ]},
    ]
    return page(
        "diagnostic-flash.html",
        "Diagnostic flash gratuit — une heure et demie | GoHUB",
        "Une heure et demie avec le fondateur de GoHUB pour qualifier votre problème, sans engagement. Un avis clair à la fin, pas une proposition commerciale.",
        body,
        schema=schema,
    )


# ---------------------------------------------------------------------------
# PAGES LÉGALES & 404
# ---------------------------------------------------------------------------

def build_legal():
    mentions = f'''
{page_hero(
    "Informations légales",
    "Mentions légales.",
    "Les informations relatives à l'éditeur du site, à son hébergement et aux droits applicables.",
    crumbs=[("Accueil", "index.html"), ("Mentions légales", None)],
)}
<section class="section section--paper">
  <div class="shell shell--narrow">
    <div class="article">
      <h2>Éditeur</h2>
      <p>Le site gohub.com est édité par GoHUB, cabinet de conseil en stratégie et transformation, dont le siège est situé B2 Résidence Amina SIPRES 2 Prolongé, Sud Foire, Dakar, Sénégal.</p>
      <ul class="article-list">
        <li>Dénomination : GoHUB</li>
        <li>Forme : société unipersonnelle à responsabilité limitée (à confirmer lors de l'immatriculation)</li>
        <li>Siège : B2 Résidence Amina SIPRES 2 Prolongé, Sud Foire, Dakar, Sénégal</li>
        <li>Contact : {BRAND['email']} — {BRAND['phone']} / {BRAND['phone2']}</li>
        <li>Responsable de la publication : {BRAND['founder']}</li>
      </ul>
      <p>Les mentions d'immatriculation (RCCM, NINEA) seront complétées dès l'obtention des pièces définitives. Cette page doit être mise à jour avant la mise en ligne publique.</p>
      <h2>Hébergement</h2>
      <p>L'hébergement du site est assuré par un prestataire à désigner. Les coordonnées de l'hébergeur seront ajoutées à cette page avant la mise en ligne.</p>
      <h2>Propriété intellectuelle</h2>
      <p>L'ensemble des contenus du site — textes, méthodes, visuels, marque, logo — est protégé par le droit de la propriété intellectuelle. Toute reproduction ou représentation, totale ou partielle, sans autorisation écrite préalable est interdite.</p>
      <h2>Crédits photographiques</h2>
      <p>Les photographies d'illustration proviennent de banques sous licence libre. Elles ne représentent pas des clients du cabinet et seront remplacées par des images propres à GoHUB.</p>
      <ul class="article-list">
        <li><strong>Unsplash License</strong> — Richard Nyoni, Annie Spratt (deux photographies), Ninno JackJr, Eyelit Studio, Lesly Derksen, Michael Ali, Ayano Tosin, E. Diop, Ian Macharia.</li>
        <li><strong>CC0 / domaine public</strong> — African Union Mission in Somalia ; contributeur Rawpixel (photographies d'éducation et de santé).</li>
        <li><strong>Portrait du fondateur</strong> — photographie fournie par GoHUB.</li>
        <li><strong>Logo, favicon et image de partage</strong> — créés pour GoHUB.</li>
      </ul>
      <p>Le détail des sources (auteur, page, licence) est conservé dans le fichier <code>assets/img/photos/credits.json</code>.</p>
      <h2>Liens externes</h2>
      <p>Le site peut contenir des liens vers des sites tiers. GoHUB n'exerce aucun contrôle sur ces sites et décline toute responsabilité quant à leur contenu.</p>
      <h2>Droit applicable</h2>
      <p>Le présent site est soumis au droit sénégalais. Tout litige relatif à son utilisation relève des juridictions compétentes de Dakar.</p>
      <div class="callout" style="margin-top:32px"><strong>Document de travail</strong>Cette page est un modèle à compléter avec les informations d'immatriculation et d'hébergement avant la mise en ligne. Voir le cahier des charges, annexe « Mise en ligne ».</div>
    </div>
  </div>
</section>
'''
    page("mentions-legales.html", "Mentions légales — GoHUB",
         "Mentions légales du site GoHUB : éditeur, hébergement, propriété intellectuelle, crédits et droit applicable.",
         mentions, schema=crumb_schema([("Accueil", "index.html"), ("Mentions légales", "mentions-legales.html")]))

    privacy = f'''
{page_hero(
    "Confidentialité",
    "Politique de confidentialité.",
    "Ce que nous faisons de vos données, pourquoi, combien de temps, et comment exercer vos droits.",
    crumbs=[("Accueil", "index.html"), ("Confidentialité", None)],
)}
<section class="section section--paper">
  <div class="shell shell--narrow">
    <div class="article">
      <h2>Responsable du traitement</h2>
      <p>Le responsable du traitement est GoHUB, Dakar, Sénégal. Contact : {BRAND['email']}.</p>
      <h2>Données collectées</h2>
      <p>Le site collecte uniquement les données que vous transmettez volontairement via les formulaires : nom, organisation, adresse e-mail, téléphone, type d'organisation, besoin et message. Aucune donnée sensible n'est demandée.</p>
      <h2>Finalités</h2>
      <ul class="article-list">
        <li>Répondre à votre demande et préparer un éventuel rendez-vous.</li>
        <li>Vous envoyer la note trimestrielle si vous y avez consenti.</li>
        <li>Mesurer l'audience du site de manière agrégée, si un outil de mesure est activé.</li>
      </ul>
      <h2>Base légale</h2>
      <p>Le traitement repose sur votre consentement pour la newsletter, et sur l'intérêt légitime du cabinet pour répondre à une demande de contact. Conformément à la loi sénégalaise sur les données personnelles, vous pouvez retirer votre consentement à tout moment.</p>
      <h2>Durée de conservation</h2>
      <p>Les messages de contact sont conservés trois ans à compter du dernier échange, sauf obligation légale contraire. Les données de newsletter sont conservées jusqu'à désinscription.</p>
      <h2>Destinataires</h2>
      <p>Les données sont accessibles aux seuls membres du cabinet et aux prestataires techniques qui en ont besoin (hébergement, messagerie). Elles ne sont jamais vendues.</p>
      <h2>Vos droits</h2>
      <p>Vous disposez d'un droit d'accès, de rectification, d'opposition, de limitation et de suppression. Pour l'exercer, écrivez à {BRAND['email']}. Une réponse vous sera apportée dans un délai de trente jours.</p>
      <h2>Cookies</h2>
      <p>Le site n'utilise pas de cookie publicitaire. Si un outil de mesure d'audience est activé, il est configuré pour minimiser la collecte et ne dépose pas de cookie de suivi individuel sans consentement.</p>
      <h2>Déclaration</h2>
      <p>Le cabinet procédera à la déclaration de ses traitements auprès de la Commission de protection des données personnelles du Sénégal avant la mise en ligne publique. La référence de déclaration sera ajoutée à cette page.</p>
      <div class="callout" style="margin-top:32px"><strong>Document de travail</strong>Cette politique doit être validée par un conseil juridique local et complétée avec la référence de déclaration avant la mise en ligne.</div>
    </div>
  </div>
</section>
'''
    page("politique-confidentialite.html", "Politique de confidentialité — GoHUB",
         "Politique de confidentialité de GoHUB : données collectées, finalités, durée de conservation, droits et cookies.",
         privacy, schema=crumb_schema([("Accueil", "index.html"), ("Confidentialité", "politique-confidentialite.html")]))


def build_404():
    body = f'''
<section class="error-page">
  <div class="shell shell--narrow">
    <div class="code">404</div>
    <h1 style="font-size:clamp(2rem,4vw,3rem);margin-top:20px">Cette page n'existe pas — ou plus.</h1>
    <p class="lead mx-auto" style="margin-top:14px">Le lien est peut-être ancien, ou l'adresse mal orthographiée. Voici les chemins les plus utiles.</p>
    <div class="btn-row mt-10" style="justify-content:center;margin-top:30px">
      {btn("Retour à l'accueil", "index.html", "primary")}
      {btn("Voir les services", "services/index.html", "ghost", arrow=False)}
      {btn("Nous écrire", "contact.html", "ghost", arrow=False)}
    </div>
  </div>
</section>
'''
    return page("404.html", "Page introuvable — GoHUB",
                "La page demandée n'existe pas. Retrouvez l'accueil, les services et le contact de GoHUB.",
                body, noindex=True)


# ---------------------------------------------------------------------------
# RECHERCHE & MÉDIAS
# ---------------------------------------------------------------------------

def build_medias():
    body = f'''
{page_hero(
    "Recherche & médias",
    "Le numérique dans les projets de développement, avant l'IA.",
    "Une synthèse de recherche conduite avec la Dre Margaret MacDonald, et un extrait du panel Beyond2020 (CanWaCH) où le travail numérique mené au Sénégal a été présenté : ce que l'usage du numérique change dans la santé, la protection sociale et les services de base — bien avant l'engouement pour l'IA.",
    crumbs=[("Accueil", "index.html"), ("Médias & recherche", None)],
    aside='<span class="k">En bref</span><p>Une publication indexée<br>Un film de terrain<br>Une question : comment le numérique devient un usage.</p>',
)}

<section class="section section--paper">
  <div class="shell">
    <div class="grid grid--2-1" style="gap:48px;align-items:start">
      <div>
        <div class="video-frame">
          <video controls preload="metadata" playsinline poster="assets/img/video/beyond2020-poster.jpg">
            <source src="assets/video/beyond2020-teaser.mp4" type="video/mp4">
            <track kind="subtitles" src="assets/video/beyond2020-fr.vtt" srclang="fr" label="Français" default>
            Votre navigateur ne prend pas en charge la vidéo. <a href="assets/video/beyond2020-teaser.mp4">Télécharger l'extrait</a>.
          </video>
        </div>
        <p class="kicker" style="font-size:.72rem;margin-top:12px">Extrait de 90 secondes — version complète sur demande. Panel Beyond2020, CanWaCH, 2018. Sous-titres français — traduction de l'extrait.</p>
      </div>
      <div>
        {eyebrow("Le film")}
        <h2 style="font-size:clamp(1.7rem,2.4vw,2.2rem)">Beyond2020 — Scaling Innovations for Impact and Private Sector Partnership</h2>
        <p>Cet extrait du panel CanWaCH montre comment des programmes de développement ont utilisé le numérique — téléphonie, collecte de données, suivi communautaire — avant que l'IA ne devienne le sujet. Gorgui S. Diallo, fondateur de GoHUB, y présente le travail mené au Sénégal sur la santé maternelle et le suivi communautaire. Ce n'est pas une démonstration technologique : c'est un récit d'usage.</p>
        <ul class="check-list" style="margin-top:20px">
          <li>{icon("check")}<span><strong>Le numérique est une technologie sociale.</strong> Il connecte, motive et transforme les relations entre agents, communautés et institutions.</span></li>
          <li>{icon("check")}<span><strong>L'adoption ne se décrète pas.</strong> Elle dépend de la confiance, des rôles sociaux et de la supervision, pas seulement de l'application.</span></li>
          <li>{icon("check")}<span><strong>La preuve se construit dans l'usage.</strong> Un pilote réussi ne prouve pas qu'un dispositif peut passer à l'échelle.</span></li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section class="section section--sand">
  <div class="shell shell--narrow">
    {eyebrow("La publication")}
    <h2>Une recherche publiée sur l'adoption du numérique en santé maternelle.</h2>
    <p class="lead">L'étude ethnographique a identifié cinq facteurs socio-culturels qui favorisent l'adoption de CommCare par les matrones et les communautés rurales au Sénégal : les groupes de soins, la révélation de la grossesse, la construction d'un savoir autorisé, le rôle des femmes aînées et la valorisation du travail des agents communautaires.</p>
    <div class="callout" style="margin-top:26px">
      <strong>Référence</strong>
      MacDonald M. E., Diallo G. S. — « Socio-cultural contextual factors that contribute to the uptake of a mobile health intervention to enhance maternal health care in rural Senegal », 2019, PubMed 31511028.
      <div style="margin-top:14px">{btn("Lire la publication sur PubMed", "https://pubmed.ncbi.nlm.nih.gov/31511028/", "primary", attrs='target="_blank" rel="noopener"')}</div>
    </div>
  </div>
</section>

<section class="section section--paper">
  <div class="shell">
    <div class="section-head section-head--split">
      <div>
        {eyebrow("Ce que cela démontre")}
        <h2>Le numérique ne suffit pas. L'usage, si.</h2>
      </div>
      <div><p class="lead" style="font-size:.98rem">La recherche ne porte pas sur la technologie. Elle porte sur ce qui la fait tenir : les personnes, les rituels, la confiance et la capacité à prouver.</p></div>
    </div>
    <div class="grid grid--3">
      <div class="card"><div class="card__icon">{icon("users")}</div><h3>Partir des personnes</h3><p>Les matrones, les femmes aînées et les groupes de soins sont les vrais opérateurs du dispositif. Un outil qui les ignore ne sera pas utilisé.</p></div>
      <div class="card"><div class="card__icon">{icon("gauge")}</div><h3>Mesurer l'usage</h3><p>Ce qui compte n'est pas le nombre de téléphones distribués, mais ce que les agents font avec, et ce que les femmes en retirent.</p></div>
      <div class="card"><div class="card__icon">{icon("layers")}</div><h3>Passer à l'échelle</h3><p>Un dispositif se généralise quand il est documenté, supervisé et transférable à une équipe qui n'a pas participé à sa conception.</p></div>
    </div>
  </div>
</section>

{cta_band("")}
'''
    return page(
        "medias.html",
        "Recherche & médias — numérique, santé maternelle, Beyond2020 | GoHUB",
        "La publication de MacDonald et Diallo (2019) sur l'adoption du numérique en santé maternelle au Sénégal, et le film Beyond2020 sur les innovations numériques dans les projets de développement.",
        body,
        schema=crumb_schema([("Accueil", "index.html"), ("Médias & recherche", "medias.html")]),
    )
