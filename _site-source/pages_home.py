# -*- coding: utf-8 -*-
"""Accueil — version 2 (identité 2026, hero mission, preuve par les organisations)."""

from content import FIGURES, FAMILIES, SERVICES, SECTORS
from content2 import (
    MANIFESTO_GAPS, PILLARS, DIFFERENTIATORS, OFFERS, CASES, VERBATIMS,
    RESOURCES, FAQ_HOME, TRUSTED,
)
from site_lib import (
    BASE_URL, btn, icon, e, eyebrow, section_head, page, cta_band,
    service_card, sector_tile, quote_card, accordion,
)
from pages_core import ORG_SCHEMA


def build_home():
    # --- Hero : liste de missions qui défile sur une image -----------------
    mission_items = ""
    for copy in range(3):
        hidden = ' aria-hidden="true"' if copy else ""
        tab = ' tabindex="-1"' if copy else ""
        for s in SERVICES:
            mission_items += (
                f'<li{hidden}><a href="services/{s["slug"]}.html"{tab}>{e(s["title"])}</a></li>'
            )

    # --- Bandeau de confiance --------------------------------------------
    trust = ""
    for t in TRUSTED:
        trust += f'''<div class="trust-item">
  <span class="trust-item__mark">{e(t['mark'])}</span>
  <strong>{e(t['name'])}</strong>
  <span>{e(t['desc'])}</span>
</div>'''

    # --- Manifeste --------------------------------------------------------
    gaps = ""
    for i, (t, d) in enumerate(MANIFESTO_GAPS):
        gaps += f'''<div class="reveal" style="--d:{i * 80}ms">
  <div class="serif-num" style="font-size:1rem;margin-bottom:12px">0{i + 1}</div>
  <h3 style="font-size:1.35rem">{e(t)}</h3>
  <p style="color:var(--muted);font-size:.94rem">{e(d)}</p>
</div>'''

    pillars = ""
    for i, p in enumerate(PILLARS):
        pillars += f'''<article class="pillar reveal" style="--d:{i * 90}ms">
  <div class="pillar__n">{p['num']}</div>
  <h3>{e(p['title'])}</h3>
  <p>{e(p['desc'])}</p>
  <ul>{"".join(f"<li>{e(x)}</li>" for x in p['items'])}</ul>
</article>'''

    diffs = ""
    for i, (title, desc, ic) in enumerate(DIFFERENTIATORS):
        diffs += f'''<div class="green-item reveal" style="--d:{i * 80}ms">
  {icon(ic)}
  <h3>{e(title)}</h3>
  <p>{e(desc)}</p>
</div>'''

    services_cards = "".join(service_card(s, "") for s in SERVICES)

    phases = ""
    for i, (t, dur, d, out) in enumerate([
        ("Diagnostic", "", "Comprendre le problème réel, les contraintes et ce que l'organisation sait déjà faire.", ""),
        ("Co-construction", "", "Dessiner la solution avec ceux qui l'exécuteront, pas contre eux.", ""),
        ("Mise en œuvre", "", "Installer les premiers gestes, les premiers rituels, les premiers indicateurs.", ""),
        ("Accompagnement", "", "Tenir la mise en œuvre dans la durée, corriger, transférer.", ""),
        ("Évaluation", "", "Mesurer ce qui a changé, ce qui n'a pas changé, et ce que l'on ferait autrement.", ""),
    ]):
        phases += f'''<div class="process__step">
  <span class="process__n">0{i + 1}</span>
  <h3>{e(t)}</h3>
  <p>{e(d)}</p>
</div>'''

    sectors = "".join(sector_tile(s, "") for s in SECTORS)

    offers = ""
    for o in OFFERS:
        feat = " offer--featured" if o["featured"] else ""
        items = "".join(f"<li>{icon('check')}{e(x)}</li>" for x in o["features"])
        offers += f'''<article class="offer{feat} reveal">
  <div class="offer__flag">{e(o['code'])} · Offre phare</div>
  <h3>{e(o['title'])}</h3>
  <p class="offer__promise">{e(o['promise'])}</p>
  <ul>{items}</ul>
  <a class="btn {'btn--light' if o['featured'] else 'btn--ghost'} btn--block" href="{o['href']}">Voir le détail {icon("arrow")}</a>
</article>'''

    cases_html = ""
    for c in CASES[:3]:
        cases_html += f'''<a class="card-link reveal" href="realisations/{c['slug']}.html">
  <article class="card" style="padding:0;overflow:hidden">
    <div class="res-card__img" style="margin:0;border-radius:0;aspect-ratio:16/10"><img src="assets/img/photos/{c['image']}" alt="" loading="lazy"></div>
    <div style="padding:26px">
      <div class="res-card__type">{e(c['kicker'])}</div>
      <h3 style="font-size:1.35rem">{e(c['title'])}</h3>
      <p style="font-size:.9rem">{e(c['excerpt'])}</p>
      <span class="link-arrow" style="margin-top:18px">Lire le cas {icon("arrow")}</span>
    </div>
  </article>
</a>'''

    quotes = "".join(quote_card(t, s) for t, s in VERBATIMS[:4])

    resources = ""
    for r in RESOURCES[:3]:
        resources += f'''<a class="card-link reveal" href="ressources/{r['slug']}.html">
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
<section class="hero hero--full">
  <img class="hero__bg" src="assets/img/photos/hero_nepal.webp" alt="" width="1600" height="1065" fetchpriority="high">
  <div class="shell hero__grid">
    <div class="hero__copy">
      {eyebrow("Cabinet de conseil · Dakar, Sénégal")}
      <h1>Votre stratégie mérite <em>mieux qu'un rapport.</em></h1>
      <p class="hero__sub">GoHUB installe la gouvernance, le financement et la preuve qui tiennent devant un bailleur, un conseil d'administration et un auditeur. Le premier résultat se prouve en trois mois ; la capacité s'installe dans la durée.</p>
      <div class="btn-row">
        {btn("Demander un diagnostic flash", "diagnostic-flash.html", "light")}
        {btn("Découvrir nos méthodes", "methodologie.html", "ghost", arrow=False)}
      </div>
      <div class="hero__micro">{icon("check")} Une heure et demie, sans engagement. Nous vous disons si nous sommes le bon cabinet — ou non.</div>
      <div class="scroll-cue"><span></span> Défiler pour comprendre</div>
    </div>
    <div class="hero__visual reveal">
      <div class="mission-deck mission-deck--bare" data-mission-deck aria-label="Nos domaines d'intervention">
        <div class="mission-deck__head"><span>Ce que nous installons</span><span>GoHUB</span></div>
        <div class="mission-deck__viewport">
          <ul class="mission-list" data-mission-list>{mission_items}</ul>
        </div>
        <span class="mission-deck__marker" aria-hidden="true"></span>
        <div class="mission-deck__foot"><span>Dakar · Sénégal</span><span>Conseil &amp; transformation</span></div>
      </div>
    </div>
  </div>
</section>

<section class="trust-band">
  <div class="shell">
    <div class="trust-band__head">
      <div>
        {eyebrow("Ils nous ont fait confiance")}
        <h2>Des organisations qui nous ont confié leurs enjeux.</h2>
      </div>
      <p>ONG, fondations, réseaux et coopératives : nous travaillons avec ceux qui doivent décider, structurer et prouver.</p>
    </div>
    <div class="trust-grid">{trust}</div>
  </div>
</section>

<section class="section section--paper">
  <div class="shell">
    <div class="manifesto">
      <aside class="manifesto__aside">
        {eyebrow("Le problème")}
        <p class="manifesto__big">Le manque d'ambition n'est presque <em>jamais</em> le problème.</p>
        <p class="lead" style="font-size:1rem;margin-top:22px">Les organisations que nous rencontrons savent ce qu'elles veulent faire. Elles savent beaucoup moins prouver qu'elles le font — et presque jamais organiser cette preuve comme un actif.</p>
        <div class="callout mt-6" style="margin-top:28px">Un bon consultant ne rend pas l'organisation plus intelligente. Il la rend capable de décider sans lui.</div>
      </aside>
      <div class="stack stack--lg" style="display:grid;gap:30px">{gaps}</div>
    </div>
  </div>
</section>

<section class="section section--sand-2">
  <div class="shell">
    {section_head("Nous n'ajoutons pas un rapport. Nous installons un système.", "Notre réponse", "Trois choses doivent tenir ensemble pour qu'une organisation soit finançable, auditable et pilotable. C'est exactement ce que nous installons, avec les équipes.")}
    <div class="grid grid--3">{pillars}</div>
    <div class="mt-10" style="margin-top:38px">{btn("Voir comment nous travaillons", "methodologie.html", "ghost")}</div>
  </div>
</section>

<section class="section section--green">
  <div class="shell">
    <div class="section-head" style="max-width:720px">
      {eyebrow("Notre différence")}
      <h2>Un cabinet qui installe, pas qui recommande.</h2>
      <p class="lead">Ce qui nous distingue ne tient pas à un slogan. Cela tient à ce que nous faisons, à ce que nous refusons et à la manière dont nous partons.</p>
    </div>
    <div class="green-grid">{diffs}</div>
  </div>
</section>

<section class="section section--sand">
  <div class="shell">
    <div class="section-head section-head--split">
      <div>
        {eyebrow("Nos expertises")}
        <h2>Nos expertises. Une seule exigence : que ça tienne.</h2>
      </div>
      <div><p class="lead" style="font-size:.98rem">Nous intervenons à trois niveaux — diagnostiquer, transformer, installer — avec la même règle : aucune mission ne se termine sans un geste installé et une preuve de passage.</p></div>
    </div>
    <div class="grid grid--3">{services_cards}</div>
    <div class="mt-10" style="margin-top:38px">{btn("Tous les services", "services/index.html", "ghost")}</div>
  </div>
</section>

<section class="section section--paper">
  <div class="shell">
    {section_head("Notre méthode, sans raccourci.", "Notre méthode", "Un diagnostic qui ne tranche pas n'est pas un diagnostic. Une recommandation qui n'est pas installée n'est pas un résultat. Notre séquence est la même pour toutes les missions.")}
    <div class="process">{phases}</div>
    <div class="grid grid--3 mt-10" style="margin-top:38px">
      <div class="callout"><strong>Le point de non-retour</strong>Le moment où le client décide de financer la mise en œuvre. Un cabinet qui ne produit pas de décision à ce stade échoue neuf fois sur dix.</div>
      <div class="callout"><strong>La règle des deux signatures</strong>Quand celui qui paie n'est pas celui qui décide, nous l'écrivons dans la note de cadrage et nous prévoyons un point d'arbitrage.</div>
      <div class="callout"><strong>Le transfert dans le contrat</strong>Chaque mission inclut une documentation utilisable sans nous et une revue d'autonomie. Un client qui nous appelle pour tout n'est pas un bon client.</div>
    </div>
  </div>
</section>

<section class="section section--sand-2">
  <div class="shell">
    <div class="section-head section-head--split">
      <div>
        {eyebrow("Secteurs d'intervention")}
        <h2>Nos terrains. Une même mécanique.</h2>
      </div>
      <div><p class="lead" style="font-size:.98rem">Le vocabulaire change, le calendrier change, les parties prenantes changent. La mécanique — décider, structurer, prouver — reste la même.</p></div>
    </div>
    <div class="sector-grid">{sectors}</div>
  </div>
</section>

<section class="section section--paper">
  <div class="shell">
    {section_head("Nos offres phares, pas un catalogue de trente.", "Offres", "Nous vendons quelques offres au lancement. Les autres références se vendent par extension, quand le client les demande — jamais avant.")}
    <div class="grid grid--3">{offers}</div>
    <p class="kicker mt-6" style="font-size:.72rem">Le budget est fixé après cadrage, en fonction du périmètre et du niveau d'intervention.</p>
  </div>
</section>

<section class="section section--sand">
  <div class="shell">
    <div class="section-head section-head--split">
      <div>
        {eyebrow("Réalisations")}
        <h2>Des cas, pas des logos.</h2>
      </div>
      <div><p class="lead" style="font-size:.98rem">Des situations réelles, documentées, avec le problème, l'action et le résultat. Nous publions avec l'accord des organisations et nous anonymisons quand ce n'est pas possible.</p></div>
    </div>
    <div class="grid grid--3">{cases_html}</div>
    <div class="mt-10" style="margin-top:38px">{btn("Voir toutes les réalisations", "realisations/index.html", "ghost")}</div>
  </div>
</section>

<section class="section section--paper">
  <div class="shell">
    <div class="section-head">
      {eyebrow("Ce que les dirigeants nous disent")}
      <h2>Les phrases qui ouvrent nos missions.</h2>
      <p class="lead">Verbatims recueillis en diagnostic, anonymisés. Ce sont eux qui définissent le vrai brief — pas le livrable demandé.</p>
    </div>
    <div class="quote-grid">{quotes}</div>
  </div>
</section>

<section class="section section--sand-2">
  <div class="shell">
    <div class="section-head section-head--split">
      <div>
        {eyebrow("Ressources")}
        <h2>Ce que nous savons, mis par écrit.</h2>
      </div>
      <div><p class="lead" style="font-size:.98rem">Notes d'analyse, guides et outils. Pas de contenu sans chiffre, sans exemple ou sans position.</p></div>
    </div>
    <div class="grid grid--3">{resources}</div>
  </div>
</section>

<section class="section section--sand">
  <div class="shell shell--narrow">
    {section_head("Les questions que l'on nous pose avant de signer.", "Questions fréquentes", center=True)}
    {accordion(FAQ_HOME[:6], prefix="home-faq")}
    <div class="text-center mt-10" style="margin-top:34px"><a class="link-arrow" href="contact.html">Poser une autre question {icon("arrow")}</a></div>
  </div>
</section>

{cta_band("")}
'''

    stats = "".join(
        f'''<div class="stat">
  <div class="stat__value"><span>{f['value']}</span><span class="suffix">{e(f['suffix'])}</span></div>
  <div class="stat__label">{e(f['label'])}</div>
</div>''' for f in FIGURES
    )

    stats_section = f'''
<section class="section section--tight section--paper">
  <div class="shell">
    <div class="stats reveal">{stats}</div>
    <p class="kicker mt-6" style="font-size:.72rem">Chiffres issus du parcours du fondateur, avant la création du cabinet. Détail sur la page <a href="a-propos/fondateur.html" style="text-decoration:underline">Le fondateur</a>.</p>
  </div>
</section>
'''

    # Déplacer le bandeau de confiance plus bas, après les expertises
    start = body.index('<section class="trust-band">')
    end = body.index('</section>', start) + len('</section>')
    trust_block = body[start:end]
    body = body[:start] + body[end:]
    hero_end = body.index('</section>', body.index('<section class="hero')) + len('</section>')
    body = body[:hero_end] + "\n\n" + stats_section + body[hero_end:]
    method_pos = body.index("Notre méthode, sans raccourci.")
    method_sec = body.rindex("<section", 0, method_pos)
    body = body[:method_sec] + trust_block + "\n\n" + body[method_sec:]

    schema = [
        ORG_SCHEMA,
        {
            "@context": "https://schema.org",
            "@type": "WebSite",
            "name": "GoHUB",
            "url": BASE_URL,
            "inLanguage": "fr-FR",
            "publisher": {"@type": "Organization", "name": "GoHUB"},
        },
        {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                for q, a in FAQ_HOME[:6]
            ],
        },
    ]
    return page(
        "index.html",
        "GoHUB — De l'intention à la preuve | Conseil en stratégie d'organisation",
        "GoHUB installe la gouvernance, le financement et la preuve des ONG, associations, coopératives et institutions d'Afrique de l'Ouest. Un cabinet de Dakar, au service de l'exécution.",
        body,
        schema=schema,
    )
