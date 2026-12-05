# -*- coding: utf-8 -*-
"""Pages principales : accueil, à propos, services, secteurs, méthodologie."""

from content import (
    BRAND, FIGURES, FAMILIES, SERVICES, SECTORS,
)
from content2 import (
    AUDIENCES, MANIFESTO_GAPS, PILLARS, DIFFERENTIATORS, FRONTIERES,
    DEONTOLOGIE, QUALITY_GATES, TIMELINE, METHODS, PHASES, OFFERS,
    VERBATIMS, FAQ_HOME, CASES, RESOURCES,
)
from methods_data import METHOD_PAGES
from site_lib import (
    BASE_URL, btn, icon, e, eyebrow, section_head, page, page_hero,
    cta_band, service_card, sector_tile, quote_card, accordion, form_contact,
    breadcrumb,
)

ORG_SCHEMA = {
    "@context": "https://schema.org",
    "@type": "ProfessionalService",
    "name": "GoHUB",
    "alternateName": "GoHUB Conseil & Transformation",
    "description": "Cabinet de conseil basé à Dakar : stratégie, gouvernance, organisation, financement et preuve pour les ONG, associations, coopératives, réseaux et institutions d'Afrique de l'Ouest.",
    "url": BASE_URL,
    "email": BRAND["email"],
    "telephone": BRAND["phone"],
    "email": BRAND["email"],
    "address": {"@type": "PostalAddress", "streetAddress": "B2 Résidence Amina SIPRES 2 Prolongé, Sud Foire", "addressLocality": "Dakar", "addressCountry": "SN"},
    "areaServed": ["SN", "CI", "ML", "BF", "NE", "BJ", "TG", "GW", "GN"],
    "founder": {"@type": "Person", "name": BRAND["founder"], "jobTitle": "Fondateur"},
    "sameAs": [BRAND["linkedin"]],
    "knowsLanguage": ["fr", "en", "wo"],
}


def crumb_schema(items):
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": label,
             "item": f"{BASE_URL}/{href}" if href else None}
            for i, (label, href) in enumerate(items)
        ],
    }


# ---------------------------------------------------------------------------
# ACCUEIL
# ---------------------------------------------------------------------------

def build_home():
    stats = "".join(
        f'''<div class="stat">
  <div class="stat__value"><span>{f['value']}</span><span class="suffix">{e(f['suffix'])}</span></div>
  <div class="stat__label">{e(f['label'])}</div>
</div>''' for f in FIGURES
    )

    gaps = "".join(
        f'''<div class="reveal" style="--d:{i * 80}ms">
  <div class="serif-num" style="font-size:1rem;margin-bottom:12px">0{i + 1}</div>
  <h3 style="font-size:1.35rem">{e(t)}</h3>
  <p style="color:var(--muted);font-size:.94rem">{e(d)}</p>
</div>''' for i, (t, d) in enumerate(MANIFESTO_GAPS)
    )

    pillars = "".join(
        f'''<article class="pillar reveal" style="--d:{i * 90}ms">
  <div class="pillar__n">{p['num']}</div>
  <h3>{e(p['title'])}</h3>
  <p>{e(p['desc'])}</p>
  <ul>{"".join(f"<li>{e(x)}</li>" for x in p['items'])}</ul>
</article>''' for i, p in enumerate(PILLARS)
    )

    services_cards = "".join(service_card(s, "") for s in SERVICES)

    phases = "".join(
        f'''<div class="process__step">
  <span class="process__n">0{i + 1}</span>
  <h3>{e(t)}</h3>
  <p>{e(d)}</p>
  <span class="process__meta">{e(dur)}</span>
</div>''' for i, (t, dur, d, out) in enumerate(PHASES)
    )

    sectors = "".join(sector_tile(s, "") for s in SECTORS)

    offers = ""
    for o in OFFERS:
        feat = " offer--featured" if o["featured"] else ""
        items = "".join(f"<li>{icon('check')}{e(x)}</li>" for x in o["features"])
        offers += f'''<article class="offer{feat} reveal">
  <div class="offer__flag">{e(o['code'])} · Offre phare</div>
  <h3>{e(o['title'])}</h3>
  <p class="offer__promise">{e(o['promise'])}</p>
  <div class="offer__price">{e(o['price'])}<small>{e(o['duration'])} · hors taxes, hors frais de déplacement</small></div>
  <ul>{items}</ul>
  <a class="btn {'btn--light' if o['featured'] else 'btn--ghost'} btn--block" href="{o['href']}">Voir le détail {icon("arrow")}</a>
</article>'''

    cases_html = ""
    for c in CASES[:3]:
        metrics = "".join(f"<div><strong>{e(n)}</strong>{e(l)}</div>" for n, l in c["results"])
        cases_html += f'''<a class="card-link reveal" href="realisations/{c['slug']}.html">
  <article class="card" style="padding:0;overflow:hidden">
    <div class="res-card__img" style="margin:0;border-radius:0;aspect-ratio:16/10"><img src="assets/img/photos/{c['image']}" alt="" loading="lazy"></div>
    <div style="padding:26px">
      <div class="res-card__type">{e(c['kicker'])}</div>
      <h3 style="font-size:1.35rem">{e(c['title'])}</h3>
      <p style="font-size:.9rem">{e(c['excerpt'])}</p>
      <div class="case-card__result">{metrics}</div>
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
<section class="hero">
  <div class="shell hero__grid">
    <div class="hero__copy">
      {eyebrow("Cabinet de conseil · Dakar, Sénégal")}
      <h1>Votre stratégie mérite <em>mieux qu'un rapport.</em></h1>
      <p class="hero__sub">GoHUB installe la gouvernance, le financement et la preuve qui tiennent devant un bailleur, un conseil d'administration et un auditeur. En 90 jours pour le premier résultat, en 18 mois pour la capacité.</p>
      <div class="btn-row">
        {btn("Demander un diagnostic flash", "diagnostic-flash.html", "primary")}
        {btn("Découvrir nos méthodes", "methodologie.html", "ghost", arrow=False)}
      </div>
      <div class="hero__micro">{icon("check")} 90 minutes, sans engagement. Nous vous disons si nous sommes le bon cabinet — ou non.</div>
      <div class="scroll-cue"><span></span> Défiler pour comprendre</div>
    </div>
    <div class="hero__visual reveal">
      <div class="hero__stamp"><span><strong>90</strong> jours<br>premier résultat</span></div>
      <div class="hero__frame">
        <img src="assets/img/photos/hero_field.webp" alt="Une productrice récolte des légumes dans son champ, au Sénégal" width="1000" height="1175" fetchpriority="high">
        <div class="hero__badge">
          <div class="badge-k">De l'intention<br><span>à la preuve.</span></div>
          <div class="badge-v">GoHUB<br>Depuis Dakar</div>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section section--tight section--paper">
  <div class="shell">
    <div class="stats reveal">{stats}</div>
    <p class="kicker mt-6" style="font-size:.72rem">Chiffres issus du parcours du fondateur, avant la création du cabinet. Détail sur la page <a href="a-propos/fondateur.html" style="text-decoration:underline">Le fondateur</a>.</p>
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
    {section_head("Nous n'ajoutons pas un rapport. Nous installons un système.", "Notre réponse", "Trois choses doivent tenir ensemble pour qu'une organisation soit finançable, auditable et pilotable. C'est exactement ce que nous installons, avec les équipes.", split=False)}
    <div class="grid grid--3">{pillars}</div>
    <div class="mt-10" style="margin-top:38px">{btn("Voir comment nous travaillons", "methodologie.html", "ghost")}</div>
  </div>
</section>

<section class="section section--ink">
  <div class="shell">
    <div class="section-head section-head--split" style="max-width:none;margin-bottom:46px">
      <div>
        {eyebrow("Ce que nous avons conduit")}
        <h2 style="max-width:20ch">Trente ans de terrain, pas trente ans de plaquettes.</h2>
        <p class="lead">Le cabinet est jeune. Le parcours qui le fonde ne l'est pas : des portefeuilles multi-bailleurs, une transformation institutionnelle conduite de bout en bout, une publication scientifique, des équipes de 150 personnes.</p>
      </div>
      <div>{btn("Lire le parcours du fondateur", "a-propos/fondateur.html", "light")}</div>
    </div>
    <div class="proof-band">
      <div><div class="n">45 M$</div><div class="l">de portefeuilles dirigés</div></div>
      <div><div class="n">+46 %</div><div class="l">de croissance du portefeuille pays</div></div>
      <div><div class="n">7</div><div class="l">pays d'implantation conduite</div></div>
      <div><div class="n">1</div><div class="l">publication scientifique indexée</div></div>
    </div>
  </div>
</section>

<section class="section section--sand">
  <div class="shell">
    <div class="section-head section-head--split">
      <div>
        {eyebrow("Nos expertises")}
        <h2>Neuf expertises. Une seule exigence : que ça tienne.</h2>
      </div>
      <div><p class="lead" style="font-size:.98rem">Nous intervenons à trois niveaux — diagnostiquer, transformer, installer — avec la même règle : aucune mission ne se termine sans un geste installé et une preuve de passage.</p></div>
    </div>
    <div class="grid grid--3">{services_cards}</div>
    <div class="mt-10" style="margin-top:38px">{btn("Tous les services et les budgets cadres", "services/index.html", "ghost")}</div>
  </div>
</section>

<section class="section section--paper">
  <div class="shell">
    {section_head("Cinq temps. Aucun raccourci.", "Notre méthode", "Un diagnostic qui ne tranche pas n'est pas un diagnostic. Une recommandation qui n'est pas installée n'est pas un résultat. Notre séquence est la même pour toutes les missions.")}
    <div class="process">{phases}</div>
    <div class="grid grid--3 mt-10" style="margin-top:38px">
      <div class="callout"><strong>Le jalon J45</strong>Le point de non-retour : c'est là que le client décide de financer la mise en œuvre. Un cabinet qui ne produit pas de décision à J45 échoue neuf fois sur dix.</div>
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
        <h2>Huit terrains. Une même mécanique.</h2>
      </div>
      <div><p class="lead" style="font-size:.98rem">Le vocabulaire change, le calendrier change, les parties prenantes changent. La mécanique — décider, structurer, prouver — reste la même.</p></div>
    </div>
    <div class="sector-grid">{sectors}</div>
  </div>
</section>

<section class="section section--paper">
  <div class="shell">
    {section_head("Trois offres phares, pas un catalogue de trente.", "Offres", "Nous vendons trois choses au lancement. Les autres références se vendent par extension, quand le client les demande — jamais avant.")}
    <div class="grid grid--3">{offers}</div>
    <p class="kicker mt-6" style="font-size:.72rem">Budgets cadres en francs CFA, hors taxes et hors frais de déplacement. Le prix est fixé après cadrage.</p>
  </div>
</section>

<section class="section section--sand">
  <div class="shell">
    <div class="section-head section-head--split">
      <div>
        {eyebrow("Réalisations")}
        <h2>Des cas, pas des logos.</h2>
      </div>
      <div><p class="lead" style="font-size:.98rem">Quatre situations réelles, documentées, avec le problème, l'action et le résultat. Nous publions avec l'accord des organisations et nous anonymisons quand ce n'est pas possible.</p></div>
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
        "GoHUB — De l'intention à la preuve | Cabinet de conseil à Dakar",
        "GoHUB installe la gouvernance, le financement et la preuve des ONG, associations, coopératives et institutions d'Afrique de l'Ouest. Premier résultat prouvable en 90 jours.",
        body,
        schema=schema,
    )


# ---------------------------------------------------------------------------
# À PROPOS
# ---------------------------------------------------------------------------

def build_about():
    timeline = "".join(
        f'''<div class="timeline__item reveal">
  <div class="timeline__year">{e(y)}</div>
  <div class="timeline__body"><h3>{e(t)}</h3><p>{e(d)}</p></div>
</div>''' for y, t, d in TIMELINE
    )

    values = [
        ("Exigence", "Nous préférons une mission de dix jours bien faite à trois missions de trois jours. Le prix plancher n'est pas une posture : c'est la condition d'un travail qui tient."),
        ("Proximité", "Nous travaillons sur site, avec les équipes, dans leurs outils. Un consultant qui ne vient qu'en visioconférence ne comprend pas ce qui bloque."),
        ("Preuve", "Aucun chiffre sans source, aucune recommandation sans donnée ou sans expérience citée. Ce que nous ne pouvons pas prouver, nous ne l'affirmons pas."),
        ("Transfert", "Chaque mission doit rendre le client capable de faire sans nous. La dépendance n'est pas un modèle économique : c'est un risque."),
        ("Intégrité", "Nous refusons les missions dont la conclusion est écrite d'avance, les conflits d'intérêts et les paiements de facilitation."),
    ]
    values_html = "".join(
        f'''<div class="value reveal"><span class="v-n">0{i + 1}</span><h3>{e(t)}</h3><p>{e(d)}</p></div>'''
        for i, (t, d) in enumerate(values)
    )

    body = f'''
{page_hero(
    "À propos",
    "Un cabinet construit sur trente ans de terrain.",
    "GoHUB est né d'un constat que trente années de direction d'organisations de développement ont rendu difficile à ignorer : les organisations savent généralement ce qu'elles veulent faire ; elles savent beaucoup moins prouver qu'elles le font, et presque jamais organiser cette preuve comme un actif.",
    crumbs=[("Accueil", "index.html"), ("À propos", None)],
    aside='<span class="k">Fiche d’identité</span><p><strong>GoHUB</strong><br>Conseil &amp; transformation<br>Dakar, Sénégal<br>Fondé en 2026<br>Français · anglais · wolof</p>',
)}

<section class="section section--paper">
  <div class="shell">
    <div class="split split--top">
      <div>
        {eyebrow("Notre histoire")}
        <h2>Une conviction, pas une opportunité.</h2>
        <p class="lead">Le cabinet repose sur un pari simple : dans les dix prochaines années, la demande de conseil en Afrique de l'Ouest ne viendra plus principalement de l'écriture de stratégies, mais de l'installation de systèmes — gouvernance, preuve, financement, données — qui rendent une organisation finançable directement, auditable sans trembler et pilotable par ses dirigeants.</p>
        <p>Ceux qui sauront installer ces systèmes, et pas seulement les recommander, prendront le marché. C'est la place que nous revendiquons.</p>
        <p>Le cabinet a été créé en 2026, après un parcours de direction technique, de développement des affaires, de direction pays et de transformation institutionnelle. Il démarre avec le fondateur et un réseau d'experts associés, et il grandit avec une règle : n'ouvrir une offre qu'après l'avoir livrée deux fois.</p>
      </div>
      <div class="split__media">
        <img src="assets/img/photos/rice_casamance.webp" alt="Une productrice dans une rizière en Casamance" loading="lazy">
        <div class="split__caption"><strong>Casamance, Sénégal</strong><span>Terrain, pas tribune.</span></div>
      </div>
    </div>
  </div>
</section>

<section class="section section--sand">
  <div class="shell">
    {section_head("Le parcours qui donne son assise au cabinet.", "Repères", "Cinq séquences, une même question : comment une organisation devient-elle capable de tenir ce qu'elle promet ?", split=True)}
    <div class="timeline">{timeline}</div>
  </div>
</section>

<section class="section section--paper">
  <div class="shell">
    <div class="grid grid--2">
      <div class="card" style="padding:38px">
        {eyebrow("Vision")}
        <h2 style="font-size:2rem">Une Afrique de l'Ouest où les organisations nationales n'ont plus besoin d'un siège étranger pour être finançables.</h2>
        <p style="color:var(--muted)">Nous voulons que la localisation cesse d'être un slogan et devienne une capacité : des organisations qui reçoivent directement, qui prouvent, qui gouvernent et qui transmettent.</p>
      </div>
      <div class="card" style="padding:38px">
        {eyebrow("Mission")}
        <h2 style="font-size:2rem">Installer, aux côtés des dirigeants, les systèmes qui rendent leur organisation durablement autonome.</h2>
        <p style="color:var(--muted)">Nous ne décidons pas à leur place. Nous préparons la décision, nous l'outillons, nous la testons, puis nous nous retirons — avec une preuve écrite que le transfert a eu lieu.</p>
      </div>
    </div>
  </div>
</section>

<section class="section section--sand-2">
  <div class="shell">
    {section_head("Cinq valeurs qui se vérifient dans les faits.", "Valeurs", "Une valeur qui ne se traduit pas en règle de conduite est un slogan. Voici les nôtres, avec ce qu'elles nous interdisent.")}
    <div class="value-grid">{values_html}</div>
  </div>
</section>

<section class="section section--ink">
  <div class="shell">
    <div class="founder">
      <div class="founder__photo">
        <img src="assets/img/founder.webp" alt="Portrait de Gorgui Sène Diallo, fondateur de GoHUB" loading="lazy">
      </div>
      <div>
        {eyebrow("Le fondateur")}
        <h2 style="max-width:16ch">Gorgui Sène Diallo</h2>
        <p class="lead">Plus de trente ans d'expérience en direction d'organisations de développement, en conception et pilotage de programmes, en mobilisation de financements et en transformation institutionnelle.</p>
        <p style="color:var(--muted-dark)">De 1994 à 2014, direction technique d'Africare Sénégal : des programmes multi-bailleurs, des bureaux de terrain, des équipes encadrées, la négociation directe avec les bailleurs bilatéraux et multilatéraux. De 2015 à 2020, direction pays : une croissance du portefeuille obtenue par la discipline, des équipes élargies et un réseau d'organisations partenaires. De 2020 à 2023, création de PanAfricare : passage d'une ONG américaine à une ONG africaine, transfert du siège de Washington à Dakar, enregistrement dans plusieurs pays.</p>
        <div class="btn-row mt-6" style="margin-top:26px">
          {btn("Lire le parcours complet", "a-propos/fondateur.html", "light")}
          {btn("Prendre rendez-vous", "contact.html", "outline-light", arrow=False)}
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section section--paper">
  <div class="shell">
    <div class="section-head section-head--split">
      <div>
        {eyebrow("Notre façon de travailler")}
        <h2>La différence est méthodologique, pas rhétorique.</h2>
      </div>
      <div><p class="lead" style="font-size:.98rem">Trois portes de qualité, cinq méthodes propriétaires, une discipline de mission. Ce cadre ne garantit pas l'absence d'erreur ; il garantit qu'une erreur est vue et corrigée.</p></div>
    </div>
    <div class="grid grid--3">
      <div class="card"><div class="card__icon">{icon("gauge")}</div><h3>Trois portes de qualité</h3><p>Revue interne, revue client, revue de sortie. Une mission n'est soldée qu'après la troisième.</p><div class="card__foot"><a class="link-arrow" href="a-propos/deontologie.html">Voir nos garde-fous {icon("arrow")}</a></div></div>
      <div class="card"><div class="card__icon">{icon("compass")}</div><h3>CAP 90</h3><p>Le squelette de toute transformation : cadrer, architecturer, piloter. Aucune phase sans décision écrite.</p><div class="card__foot"><a class="link-arrow" href="methodologie.html">Voir la méthode {icon("arrow")}</a></div></div>
      <div class="card"><div class="card__icon">{icon("shield")}</div><h3>Déontologie</h3><p>Indépendance, confidentialité, anti-corruption, protection des personnes. Six règles opposables.</p><div class="card__foot"><a class="link-arrow" href="a-propos/deontologie.html">Lire la charte {icon("arrow")}</a></div></div>
    </div>
  </div>
</section>

{cta_band("")}
'''
    schema = [
        {"@context": "https://schema.org", "@type": "AboutPage", "name": "À propos — GoHUB", "url": f"{BASE_URL}/a-propos/"},
        crumb_schema([("Accueil", "index.html"), ("À propos", "a-propos/index.html")]),
    ]
    return page(
        "a-propos/index.html",
        "À propos — GoHUB, cabinet de conseil à Dakar",
        "Histoire, vision, mission et valeurs de GoHUB. Un cabinet fondé sur trente ans de direction d'organisations de développement en Afrique de l'Ouest.",
        body,
        schema=schema,
    )


def build_founder():
    expertise = [
        "Stratégie, modèle économique et plan d'affaires d'organisations de développement",
        "Gouvernance, statuts, procédures, conformité et due diligence bailleurs",
        "Localisation de l'aide et transfert d'organisations internationales vers des structures nationales",
        "Mobilisation de ressources : USAID, agences des Nations unies, coopérations bilatérales, Banque mondiale, BAD, Fonds mondial, fondations, entreprises",
        "Suivi-évaluation, théorie du changement, redevabilité, évaluation d'impact",
        "Systèmes d'information, données et pilotage : Python, SQL, Power BI, Tableau, CommCare, gestion de projet agile",
    ]
    exp = "".join(f"<li>{icon('check')}{e(x)}</li>" for x in expertise)

    publications = [
        ("2007", "« Le rôle de la société civile sénégalaise dans la gestion du financement du Fonds mondial — cas du SIDA au Sénégal »"),
        ("2009 — 2015", "Études de cas sur les stratégies communautaires de santé et de nutrition, en collaboration avec l'UNICEF et le PAM"),
        ("2019", "MacDonald M. E., Diallo G. S. — « Socio-cultural contextual factors that contribute to the uptake of a mobile health intervention to enhance maternal health care in rural Senegal » — PubMed 31511028"),
    ]
    pubs = "".join(f'<div class="def-row"><dt>{e(y)}</dt><dd>{e(t)}</dd></div>' for y, t in publications)

    body = f'''
{page_hero(
    "Le fondateur",
    "Un praticien, pas un théoricien.",
    "Gorgui Sène Diallo a dirigé, transformé et outillé des organisations de développement pendant plus de trente ans. Il a été des deux côtés de la table : celui qui demande de l'argent et celui qui en rend compte.",
    crumbs=[("Accueil", "index.html"), ("À propos", "a-propos/index.html"), ("Le fondateur", None)],
    aside='<span class="k">En bref</span><p>Conseil &amp; transformation<br>Dakar, Sénégal<br>Français · anglais · wolof<br>Sur rendez-vous</p>',
)}

<section class="section section--paper">
  <div class="shell">
    <div class="split">
      <div class="split__media founder-photo" style="max-width:460px">
        <img src="assets/img/founder.webp" alt="Portrait de Gorgui Sène Diallo" loading="lazy">
        <div class="split__caption"><strong>Gorgui Sène Diallo</strong><span>Dakar, Sénégal</span></div>
      </div>
      <div>
        {eyebrow("Parcours")}
        <h2>Diriger, transformer, prouver, outiller.</h2>
        <p>Le parcours qui donne son assise au cabinet se lit en cinq séquences. De 1994 à 2014, la direction technique d'Africare Sénégal : des programmes multi-bailleurs, des bureaux de terrain, des équipes encadrées, et la négociation directe avec les bailleurs bilatéraux et multilatéraux, les agences des Nations unies, la Banque mondiale et le secteur privé.</p>
        <p>En 2014 et 2015, le développement des affaires pour les pays francophones de la sous-région. De 2015 à 2020, la direction pays d'Africare Sénégal : une croissance du portefeuille obtenue par la discipline, des équipes élargies et un réseau d'organisations sous-récipiendaires accompagné.</p>
        <p>De 2020 à 2023, la création de PanAfricare : faire passer une ONG américaine au statut d'ONG africaine, transférer le siège de Washington à Dakar et l'enregistrer dans plusieurs pays. Depuis 2023, la direction exécutive de Sister Cities International Sénégal, avec un mandat explicite de diagnostic institutionnel et de redynamisation.</p>
      </div>
    </div>
  </div>
</section>

<section class="section section--paper">
  <div class="shell">
    <div class="grid grid--2" style="gap:56px">
      <div>
        {eyebrow("Domaines d'expertise")}
        <h2 style="font-size:2rem">Ce que le cabinet peut affirmer.</h2>
        <ul class="check-list mt-6" style="margin-top:24px">{exp}</ul>
      </div>
      <div>
        {eyebrow("Formation")}
        <h2 style="font-size:2rem">Un socle technique et économique.</h2>
        <div style="font-size:.98rem;color:var(--muted);display:grid;gap:18px;text-align:left">
          <p>Gorgui Sène Diallo a une formation double, technique et économique. Il est titulaire d'une licence et d'un master en informatique, ainsi que d'une licence en économie spécialisée en analyse des politiques économiques. Cette combinaison structure sa pratique : lire un système d'information et un modèle économique avec la même exigence, puis traduire une décision stratégique en dispositif concret.</p>
          <p>Il a complété ce socle par des formations continues orientées vers la conduite de projets et le contrôle des organisations, notamment auprès d'Inside NGO : levée de fonds, conception-gestion-évaluation de projets, gestion des activités d'ONG et d'organisations à but non lucratif, audit et contrôle interne, évaluation organisationnelle, communication et évaluation participative. Il est également formé aux référentiels PMBOK et ITIL, ainsi qu'à la modélisation économique.</p>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section section--sand-2">
  <div class="shell">
    <div class="grid grid--2" style="gap:56px">
      <div>
        {eyebrow("Langues")}
        <h2 style="font-size:2rem">Français, anglais, wolof.</h2>
        <p style="color:var(--muted)">Les missions se déroulent dans la langue du client. Les supports écrits sont produits en français, avec une synthèse en anglais pour les bailleurs lorsque c'est nécessaire.</p>
        <div class="callout mt-6" style="margin-top:26px"><strong>Ce que cela change sur le terrain</strong>Un atelier en wolof ne produit pas les mêmes décisions qu'un atelier en français. Nous adaptons la langue au public, pas l'inverse.</div>
      </div>
      <div>
        {eyebrow("Publications")}
        <h2 style="font-size:2rem">La preuve par l'écrit.</h2>
        <div class="def-list">{pubs}</div>
      </div>
    </div>
  </div>
</section>

<section class="section section--ink">
  <div class="shell shell--narrow text-center">
    {eyebrow("Une conviction")}
    <p class="display-italic" style="font-size:clamp(1.7rem,3vw,2.6rem);line-height:1.25;color:var(--sand)">« Un bon consultant ne rend pas l'organisation plus intelligente. Il la rend capable de décider sans lui. »</p>
    <div class="founder-signature"><img src="assets/img/logo-full-dark-2026.png" alt="GoHUB — Conseil en stratégie d'organisation — Gorgui Sène Diallo" width="1200" height="459" loading="lazy"></div>
    <div class="btn-row mt-10" style="justify-content:center;margin-top:30px">{btn("Prendre rendez-vous", "contact.html", "light")}</div>
  </div>
</section>

{cta_band("")}
'''
    schema = [
        {"@context": "https://schema.org", "@type": "Person", "name": BRAND["founder"], "jobTitle": "Fondateur",
         "worksFor": {"@type": "Organization", "name": "GoHUB"}, "url": f"{BASE_URL}/a-propos/fondateur.html",
         "knowsLanguage": ["fr", "en", "wo"]},
        crumb_schema([("Accueil", "index.html"), ("À propos", "a-propos/index.html"), ("Le fondateur", "a-propos/fondateur.html")]),
    ]
    return page(
        "a-propos/fondateur.html",
        "Gorgui Sène Diallo — fondateur de GoHUB",
        "Trente ans de direction d'organisations de développement, une transformation institutionnelle conduite de bout en bout. Le parcours du fondateur de GoHUB.",
        body,
        schema=schema,
    )


def build_deontology():
    principles = "".join(
        f'''<div class="card"><div class="card__icon">{icon("shield")}</div><h3>{e(t)}</h3><p>{e(d)}</p></div>'''
        for t, d in DEONTOLOGIE
    )
    gates = "".join(
        f'''<div class="num-list" style="margin:0"><ol style="list-style:none;padding:0;margin:0"><li><div><h3>{e(t)}</h3><p>{e(d)}</p></div></li></ol></div>''' if False else
        f'''<div class="def-row"><dt>Porte {i + 1}</dt><dd><strong>{e(t)}</strong><br>{e(d)}</dd></div>'''
        for i, (t, d) in enumerate(QUALITY_GATES)
    )
    frontieres = "".join(
        f'<div class="def-row"><dt>{e(t)}</dt><dd>{e(d)}</dd></div>' for t, d in FRONTIERES
    )

    body = f'''
{page_hero(
    "Déontologie & qualité",
    "Un cabinet qui conseille la gouvernance doit être irréprochable sur la sienne.",
    "Six garde-fous, trois portes de qualité, six frontières explicites. Ce cadre n'est pas décoratif : il figure dans chaque lettre de mission.",
    crumbs=[("Accueil", "index.html"), ("À propos", "a-propos/index.html"), ("Déontologie & qualité", None)],
)}

<section class="section section--paper">
  <div class="shell">
    {section_head("Six règles opposables.", "Garde-fous", "Elles nous coûtent parfois une mission. Elles protègent la seule chose qui compte à long terme : la valeur d'un avis.")}
    <div class="grid grid--3">{principles}</div>
  </div>
</section>

<section class="section section--sand">
  <div class="shell">
    <div class="grid grid--2" style="gap:56px">
      <div>
        {eyebrow("Assurance qualité")}
        <h2>Trois portes avant chaque livrable.</h2>
        <p style="color:var(--muted)">Aucun livrable ne sort sans avoir franchi les trois. C'est ce qui distingue un cabinet d'un consultant indépendant, et ce qui justifie une part du prix.</p>
        <div class="def-list mt-6" style="margin-top:24px">{gates}</div>
      </div>
      <div>
        {eyebrow("Frontières")}
        <h2>Ce que nous ne faisons pas nous-mêmes.</h2>
        <p style="color:var(--muted)">Un cabinet crédible se définit autant par ses frontières que par son catalogue. Ces six domaines sont confiés à un partenaire qualifié, sous convention.</p>
        <div class="def-list mt-6" style="margin-top:24px">{frontieres}</div>
      </div>
    </div>
  </div>
</section>

<section class="section section--paper">
  <div class="shell shell--narrow">
    {section_head("La règle des deux signatures.", "Conflits d'intérêts", "Toute mission commence par deux signatures : celle qui paie et celle qui décide. Quand les deux ne sont pas la même personne, nous l'écrivons et nous prévoyons un point d'arbitrage à mi-parcours.")}
    <div class="callout"><strong>Pourquoi cette règle existe</strong>Un bailleur peut financer un diagnostic que le dirigeant n'a pas demandé. Le résultat est prévisible : un rapport excellent, aucun effet. Nous acceptons ce montage à une condition — que le dirigeant co-signe la lettre de mission et fixe lui-même la première priorité.</div>
    <p class="mt-6" style="margin-top:22px">La même logique s'applique à l'évaluation : nous n'évaluons pas une structure que nous conseillons, et nous ne conseillons pas deux concurrents sur le même appel d'offres.</p>
  </div>
</section>

{cta_band("")}
'''
    return page(
        "a-propos/deontologie.html",
        "Déontologie & qualité — GoHUB",
        "Les six garde-fous déontologiques de GoHUB, ses trois portes de qualité et les frontières explicites de son intervention.",
        body,
        schema=crumb_schema([("Accueil", "index.html"), ("À propos", "a-propos/index.html"), ("Déontologie", "a-propos/deontologie.html")]),
    )


# ---------------------------------------------------------------------------
# SERVICES
# ---------------------------------------------------------------------------

def build_services_index():
    families_html = ""
    for fam in FAMILIES:
        cards = "".join(service_card(s, "") for s in SERVICES if s["family"] == fam["id"])
        families_html += f'''
<div style="margin-top:64px">
  <div class="section-head section-head--split" style="margin-bottom:28px">
    <div><p class="eyebrow">{e(fam['question'])}</p><h2 style="font-size:2.1rem">{e(fam['name'])}</h2></div>
    <div><p class="lead" style="font-size:.95rem">{e(fam['desc'])}</p></div>
  </div>
  <div class="grid grid--3">{cards}</div>
</div>'''

    fronts = "".join(f'<li>{icon("close")}{e(t)} — {e(d)}</li>' for t, d in FRONTIERES[:4])
    formats = [
        ("Mission de conseil", "Diagnostic, conception, plan d'action"),
        ("Accompagnement annuel", "Capacité mensuelle, comités, revue"),
        ("Compagnonnage", "Présence sur site, retrait programmé"),
        ("Abonnement de pilotage", "Tableau de bord, comité, note de veille"),
    ]
    rows = "".join(f"<tr><td><strong>{e(a)}</strong></td><td>{e(b)}</td></tr>" for a, b in formats)

    body = f'''
{page_hero(
    "Nos services",
    "Nos expertises. Une même exigence&nbsp;: que ça tienne.",
    "Nous intervenons à trois profondeurs — diagnostiquer, transformer, installer. Chaque mission a un nom, une promesse, des livrables et un cadre clair. Vous pouvez comparer avant de nous appeler.",
    crumbs=[("Accueil", "index.html"), ("Services", None)],
    aside='<span class="k">En un coup d’œil</span><p>Nos services<br>Trois familles<br>Des offres phares<br>Un budget défini après cadrage</p>',
)}

<section class="section section--paper">
  <div class="shell">
    <div class="grid grid--3">
      <div class="card"><div class="card__icon">{icon("compass")}</div><h3>Diagnostiquer</h3><p>Comprendre le problème réel, les contraintes et ce que l'organisation sait déjà faire.</p></div>
      <div class="card"><div class="card__icon">{icon("layers")}</div><h3>Transformer</h3><p>Concevoir l'architecture cible avec ceux qui l'exécuteront.</p></div>
      <div class="card"><div class="card__icon">{icon("gauge")}</div><h3>Installer</h3><p>Tenir la mise en œuvre, corriger, transférer.</p></div>
    </div>
  </div>
</section>

<section class="section section--sand" style="padding-top:0">
  <div class="shell">
    {families_html}
  </div>
</section>

<section class="section section--paper">
  <div class="shell">
    <div class="grid grid--2" style="gap:56px">
      <div>
        {eyebrow("Ce que nous refusons")}
        <h2>Un catalogue se définit aussi par ses frontières.</h2>
        <p style="color:var(--muted)">Les quatre refus suivants sont opposables, y compris face à un client insistant. Ils protègent la qualité de ce que nous livrons.</p>
      </div>
      <div>
        <ul class="check-list" style="list-style:none;padding:0">
          <li>{icon("close")}<span><strong>Pas de rapport sans plan d'action.</strong> Toute mission se termine par des décisions datées, chiffrées et attribuées.</span></li>
          <li>{icon("close")}<span><strong>Pas d'audit sans remédiation.</strong> Signaler une faiblesse sans proposer le chemin de correction est un demi-service.</span></li>
          <li>{icon("close")}<span><strong>Pas de mission sans transfert.</strong> Chaque contrat inclut un atelier de transmission et une documentation utilisable sans nous.</span></li>
          <li>{icon("close")}<span><strong>Pas de dépendance organisée.</strong> Un client qui nous appelle pour tout n'est pas un bon client : c'est un risque.</span></li>
        </ul>
        <div class="mt-6" style="margin-top:26px"><a class="link-arrow" href="a-propos/deontologie.html">Voir toutes nos frontières {icon("arrow")}</a></div>
      </div>
    </div>
  </div>
</section>

<section class="section section--sand-2">
  <div class="shell">
    {section_head("Des formats, pas seulement des missions.", "Formats", "Un cabinet qui ne vend que des missions repart de zéro chaque mois. Nous proposons quatre formats, avec un cadre clair et un budget fixé après cadrage.")}
    <div class="table-wrap">
      <table>
        <thead><tr><th>Format</th><th>Ce que vous achetez</th></tr></thead>
        <tbody>{rows}</tbody>
      </table>
    </div>
    <p class="kicker mt-6" style="font-size:.72rem">Le budget est fixé après cadrage, en fonction du périmètre et du niveau d'intervention.</p>
  </div>
</section>

{cta_band("", "Vous ne savez pas quel service correspond à votre problème ?", "C'est normal : la demande explicite cache presque toujours une demande implicite. Le diagnostic flash sert exactement à cela.", "Demander un diagnostic flash", "Voir les réalisations", "realisations/index.html")}
'''
    schema = [
        {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Services — GoHUB", "url": f"{BASE_URL}/services/"},
        crumb_schema([("Accueil", "index.html"), ("Services", "services/index.html")]),
    ]
    return page(
        "services/index.html",
        "Nos services — stratégie, gouvernance, organisation, preuve | GoHUB",
        "Neuf services de conseil pour les ONG, associations, coopératives et institutions : stratégie, gouvernance, réorganisation, RH, procédures, suivi-évaluation, gestion de projet, renforcement de capacités.",
        body,
        schema=schema,
    )


def build_service(s):
    fam = next(f for f in FAMILIES if f["id"] == s["family"])
    siblings = [x for x in SERVICES if x["family"] == s["family"] and x["slug"] != s["slug"]][:2]
    related = "".join(service_card(x, "../") for x in siblings)

    signals = "".join(f"<li>{icon('alert')}<span>{e(x)}</span></li>" for x in s["signals"])
    deliverables = "".join(
        f'<div class="def-row"><dt>{e(t)}</dt><dd>{e(d)}</dd></div>' for t, d in s["deliverables"]
    )
    steps = "".join(
        f'''<div class="process__step">
  <span class="process__n">0{i + 1}</span>
  <h3>{e(t)}</h3>
  <p>{e(d)}</p>
</div>''' for i, (t, d) in enumerate(s["steps"])
    )
    outcomes = "".join(f'<div><div class="n">{e(n)}</div><div class="l">{e(l)}</div></div>' for n, l in s["outcomes"])
    forwho = "".join(f"<li>{icon('check')}{e(x)}</li>" for x in s["for_who"])
    sector_links = "".join(
        f'<a class="tag" href="../secteurs/{slug}.html">{e(next(x["title"] for x in SECTORS if x["slug"] == slug))}</a>'
        for slug in s["sectors"]
    )
    faq_items = s["faq"]

    intro_html = "".join(f'<p class="muted-p">{e(p)}</p>' for p in s["intro"])
    crumbs = [("Accueil", "index.html"), ("Services", "services/index.html"), (s["title"], None)]
    body = f'''
{page_hero(
    "Nos services",
    s["title"],
    s["lead"],
    subtitle=fam["name"].replace("&", "et"),
    crumbs=crumbs,
    aside='<span class="k">Cadre de la mission</span><p><strong>Périmètre défini après cadrage</strong><br>Budget communiqué sur devis<br><span style="font-size:.8rem">Mission sur mesure</span></p>',
)}

<section class="section section--paper">
  <div class="shell">
    <div class="grid grid--2" style="gap:56px;align-items:start">
      <div>
        {eyebrow("La promesse")}
        <h2 style="font-size:2.2rem">{e(s["promise"])}</h2>
        {intro_html}
      </div>
      <div class="card" style="padding:32px">
        <div class="card__icon">{icon("alert")}</div>
        <h3 style="font-size:1.25rem">Quand nous appeler</h3>
        <ul class="check-list" style="margin-top:18px">{signals}</ul>
      </div>
    </div>
  </div>
</section>

<section class="section section--sand">
  <div class="shell">
    {section_head("Ce que vous obtenez.", "Livrables", "Chaque livrable a un format, un destinataire et une date. Rien n'est produit « pour information ».", split=True)}
    <div class="def-list">{deliverables}</div>
  </div>
</section>

<section class="section section--paper">
  <div class="shell">
    {section_head("Comment se déroule la mission.", "Déroulé", "Des séquences courtes, un comité de pilotage régulier, un livrable par jalon.")}
    <div class="process process--{len(s["steps"])}">{steps}</div>
    <div class="grid grid--3 mt-10" style="margin-top:36px">
      <div class="callout"><strong>Ce que le client doit fournir</strong>Un sponsor qui décide, deux référents dont un opérationnel, l'accès aux documents et aux équipes.</div>
      <div class="callout"><strong>Ce qui fait réussir</strong>Une décision au point d'arbitrage, un sponsor présent, des données accessibles. Sans ces trois conditions, la mission dérive.</div>
      <div class="callout"><strong>Ce qui la fait échouer</strong>Un commanditaire sans pouvoir d'arbitrage, un périmètre qui s'élargit, un livrable attendu pour hier.</div>
    </div>
  </div>
</section>

<section class="section section--ink">
  <div class="shell">
    <div class="grid grid--2" style="align-items:center;gap:56px">
      <div>
        {eyebrow("Ce que cela change")}
        <h2 style="max-width:18ch">Des preuves, pas des impressions.</h2>
        <p class="lead">À la fin de la mission, le client doit pouvoir montrer trois choses : une décision, un dispositif, une mesure. C'est notre définition d'un résultat.</p>
        <div class="btn-row mt-10" style="margin-top:28px">{btn("Demander un diagnostic flash", "../diagnostic-flash.html", "light")}</div>
      </div>
      <blockquote class="quote" style="color:var(--sand)">Un document ne change rien. C'est le geste répété qui change une organisation.<cite style="color:var(--muted-dark)">GoHUB</cite></blockquote>
    </div>
  </div>
</section>

<section class="section section--paper">
  <div class="shell">
    <div class="grid grid--2" style="gap:56px">
      <div>
        {eyebrow("Pour qui")}
        <h2 style="font-size:2rem">Les organisations concernées.</h2>
        <ul class="check-list mt-6" style="margin-top:20px">{forwho}</ul>
      </div>
      <div>
        {eyebrow("Secteurs")}
        <h2 style="font-size:2rem">Où cette mission a du sens.</h2>
        <div class="btn-row" style="margin-top:18px">{sector_links}</div>
        <div class="callout mt-6" style="margin-top:26px"><strong>Un doute sur le périmètre ?</strong>Le diagnostic flash sert à qualifier le besoin avant toute proposition. Il est gratuit et sans engagement.</div>
      </div>
    </div>
  </div>
</section>

<section class="section section--sand">
  <div class="shell shell--narrow">
    {section_head("Questions fréquentes.", "Bon à savoir", center=True)}
    {accordion(faq_items, prefix=s["slug"] + "-faq")}
  </div>
</section>

<section class="section section--paper">
  <div class="shell">
    {section_head("Autres services de la même famille.", "À découvrir", split=True)}
    <div class="grid grid--2">{related}</div>
  </div>
</section>

{cta_band("../")}
'''

    schema = [
        {
            "@context": "https://schema.org",
            "@type": "Service",
            "name": s["title"],
            "serviceType": s["title"],
            "description": s["card"],
            "provider": {"@type": "Organization", "name": "GoHUB", "url": BASE_URL},
            "areaServed": ["SN", "CI", "ML", "BF", "NE", "BJ", "TG", "GW"],
            "url": f"{BASE_URL}/services/{s['slug']}.html",
        },
        crumb_schema([("Accueil", "index.html"), ("Services", "services/index.html"), (s["title"], f"services/{s['slug']}.html")]),
        {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                for q, a in faq_items
            ],
        },
    ]
    return page(
        f"services/{s['slug']}.html",
        f"{s['title']} — GoHUB",
        s["card"] + " Le périmètre et le budget sont définis après cadrage.",
        body,
        schema=schema,
    )


# ---------------------------------------------------------------------------
# SECTEURS
# ---------------------------------------------------------------------------

def build_sectors_index():
    cards = ""
    for s in SECTORS:
        cards += f'''<a class="photo-card reveal" href="secteurs/{s['slug']}.html" style="min-height:380px">
  <img src="assets/img/photos/{s['image']}" alt="" loading="lazy">
  <span class="photo-card__tag">{e(s['num'])}</span>
  <div class="photo-card__body"><h3>{e(s['title'])}</h3><p>{e(s['short'])}</p></div>
</a>'''

    body = f'''
{page_hero(
    "Secteurs d'intervention",
    "Huit terrains. Une même mécanique.",
    "Le vocabulaire change, le calendrier change, les parties prenantes changent. La mécanique — décider, structurer, prouver — reste la même. Nous adaptons la méthode au terrain, pas l'inverse.",
    crumbs=[("Accueil", "index.html"), ("Secteurs", None)],
    aside='<span class="k">Notre règle</span><p>Nous n\'acceptons pas une mission hors de nos quatre familles de services, même très bien payée. La spécialisation est le seul actif qui ne se copie pas en six mois.</p>',
)}

<section class="section section--paper">
  <div class="shell">
    <div class="grid grid--2">{cards}</div>
  </div>
</section>

<section class="section section--ink">
  <div class="shell shell--narrow text-center">
    {eyebrow("Un secteur qui n'est pas dans la liste ?")}
    <h2>Le problème compte plus que l'étiquette.</h2>
    <p class="lead mx-auto">Nous travaillons avec des organisations de taille moyenne à grande, dans l'ensemble de l'espace UEMOA et CEDEAO. Si votre secteur n'apparaît pas, parlez-nous du problème : nous dirons si nous sommes le bon cabinet.</p>
    <div class="btn-row mt-10" style="justify-content:center;margin-top:28px">{btn("Demander un diagnostic flash", "diagnostic-flash.html", "light")}</div>
  </div>
</section>

{cta_band("")}
'''
    schema = [
        {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Secteurs d'intervention — GoHUB", "url": f"{BASE_URL}/secteurs/"},
        crumb_schema([("Accueil", "index.html"), ("Secteurs", "secteurs/index.html")]),
    ]
    return page(
        "secteurs/index.html",
        "Secteurs d'intervention — agriculture, santé, éducation, ESS | GoHUB",
        "Huit secteurs d'intervention : agriculture, développement local, santé, éducation, jeunesse, entrepreneuriat, inclusion sociale, économie sociale et solidaire.",
        body,
        schema=schema,
    )


def build_sector(s):
    offers = "".join(service_card(next(x for x in SERVICES if x["slug"] == slug), "../") for slug in s["offers"])
    issues = "".join(f"<li>{icon('alert')}<span>{e(x)}</span></li>" for x in s["issues"])

    crumbs = [("Accueil", "index.html"), ("Secteurs", "secteurs/index.html"), (s["title"], None)]
    body = f'''
{page_hero(
    "Secteur",
    s["title"],
    s["lead"],
    crumbs=crumbs,
    aside=f'<span class="k">Notre lecture</span><p>{e(s["short"])}</p>',
)}

<section class="section section--paper section--flush-top">
  <div class="shell">
    <div class="image-band" style="margin-top:-1px">
      <img src="assets/img/photos/{s['image']}" alt="{e(s['title'])}" loading="lazy">
      <div class="image-band__body">
        <p class="eyebrow" style="color:var(--ochre-soft)">Le contexte</p>
        <p style="font-family:var(--font-display);font-size:clamp(1.3rem,2.4vw,1.9rem);line-height:1.3;color:var(--sand);margin:0">{e(s["intro"][0])}</p>
      </div>
    </div>
    <div class="grid grid--2 mt-14" style="margin-top:56px;gap:56px">
      <div>
        {eyebrow("Ce que nous observons")}
        <h2 style="font-size:2rem">Quatre points de blocage récurrents.</h2>
        <ul class="check-list mt-6" style="margin-top:20px">{issues}</ul>
      </div>
      <div>
        {eyebrow("Notre approche")}
        <h2 style="font-size:2rem">Ce que nous faisons concrètement.</h2>
        <p style="color:var(--muted)">{e(s["intro"][1])}</p>
        <div class="callout mt-6" style="margin-top:24px"><strong>Notre preuve</strong>{e(s["proof"])}</div>
      </div>
    </div>
  </div>
</section>

<section class="section section--sand">
  <div class="shell">
    {section_head("Trois services qui font la différence sur ce terrain.", "Services mobilisables", split=True)}
    <div class="grid grid--3">{offers}</div>
    <div class="mt-10" style="margin-top:34px">{btn("Voir tous les services", "../services/index.html", "ghost")}</div>
  </div>
</section>

{cta_band("../", f"Un projet dans le secteur {s['title'].lower()} ?", "Parlons du problème avant de parler de livrable. Le diagnostic flash sert à qualifier le besoin, pas à vendre une mission.")}
'''
    schema = [
        {"@context": "https://schema.org", "@type": "WebPage", "name": f"{s['title']} — GoHUB", "url": f"{BASE_URL}/secteurs/{s['slug']}.html"},
        crumb_schema([("Accueil", "index.html"), ("Secteurs", "secteurs/index.html"), (s["title"], f"secteurs/{s['slug']}.html")]),
    ]
    return page(
        f"secteurs/{s['slug']}.html",
        f"{s['title']} — conseil et accompagnement | GoHUB",
        s["short"] + " GoHUB accompagne les organisations de ce secteur à Dakar et en Afrique de l'Ouest.",
        body,
        schema=schema,
    )


# ---------------------------------------------------------------------------
# MÉTHODOLOGIE
# ---------------------------------------------------------------------------

def build_method(m):
    points_html = "<br>".join(e(p) for p in m["points"])
    defs = "".join(f"<p>{e(p)}</p>" for p in m["definition"])
    signals = "".join(f"<li>{icon('check')}<span>{e(p)}</span></li>" for p in m["signals"])
    deliverables = "".join(
        f'<div class="def-row"><dt>{e(t)}</dt><dd>{e(d)}</dd></div>' for t, d in m["deliverables"]
    )
    faq = accordion(m["faq"], prefix=m["slug"] + "-faq")
    body = f'''
{page_hero(
    "Méthode",
    m["title"],
    m["lead"],
    subtitle=m["code"],
    crumbs=[("Accueil", "index.html"), ("Méthodologie", "methodologie.html"), (m["title"], None)],
    aside=f'<span class="k">Repères</span><p>{points_html}</p>',
)}

<section class="section section--paper">
  <div class="shell shell--narrow">
    {eyebrow("Ce que c'est")}
    <h2>Comment la méthode fonctionne.</h2>
    {defs}
  </div>
</section>

<section class="section section--sand">
  <div class="shell">
    <div class="grid grid--2" style="gap:56px;align-items:start">
      <div>
        {eyebrow("Quand l'utiliser")}
        <h2 style="font-size:2rem">Les signaux.</h2>
        <ul class="check-list mt-6" style="margin-top:24px">{signals}</ul>
      </div>
      <div>
        {eyebrow("Ce que vous obtenez")}
        <h2 style="font-size:2rem">Les livrables.</h2>
        <div class="def-list">{deliverables}</div>
      </div>
    </div>
  </div>
</section>

<section class="section section--ink">
  <div class="shell shell--narrow text-center">
    {eyebrow("La preuve")}
    <p class="display-italic" style="font-size:clamp(1.7rem,3vw,2.6rem);line-height:1.25;color:var(--sand)">« {e(m['proof'])} »</p>
    <p style="color:var(--muted-dark);margin-top:20px">GoHUB</p>
    <div class="btn-row mt-10" style="justify-content:center;margin-top:30px">{btn("Prendre rendez-vous", "contact.html", "light")}</div>
  </div>
</section>

<section class="section section--paper">
  <div class="shell shell--narrow">
    {eyebrow("Questions fréquentes")}
    <h2>Ce qu'on nous demande.</h2>
    {faq}
  </div>
</section>

{cta_band("")}
'''
    return page(
        f"methodes/{m['slug']}.html",
        f"{m['title']} — {m['code']} | GoHUB",
        m["lead"],
        body,
        schema=crumb_schema([
            ("Accueil", "index.html"),
            ("Méthodologie", "methodologie.html"),
            (m["title"], f"methodes/{m['slug']}.html"),
        ]),
    )


def build_methods_hub():
    cards = ""
    for m in METHOD_PAGES:
        cards += f'''<a class="card method-card reveal" href="methodes/{m['slug']}.html">
  <div class="card__num">{e(m['code'])}</div>
  <h3>{e(m['title'])}</h3>
  <p>{e(m['lead'])}</p>
  <div class="card__foot"><span class="link-arrow">Lire la méthode {icon("arrow")}</span></div>
</a>'''
    body = f'''
{page_hero(
    "Méthodes",
    "Cinq méthodes propriétaires. Une même exigence : que ça tienne.",
    "CAP 90, Localisation Ready, Preuve, Cockpit Dirigeant, Dernier Kilomètre : chaque méthode répond à un moment précis de la mission. Elles sont documentées, enseignables et vérifiables.",
    crumbs=[("Accueil", "index.html"), ("Méthodologie", "methodologie.html"), ("Méthodes", None)],
    aside='<span class="k">En bref</span><p>Cinq méthodes<br>Un cadre commun<br>Une preuve à chaque étape</p>',
)}

<section class="section section--paper">
  <div class="shell">
    <div class="grid grid--2">{cards}</div>
  </div>
</section>

{cta_band("")}
'''
    return page(
        "methodes/index.html",
        "Méthodes — CAP 90, Localisation Ready, Preuve, Cockpit | GoHUB",
        "Les cinq méthodes propriétaires de GoHUB : CAP 90, Localisation Ready, Preuve, Cockpit Dirigeant et Dernier Kilomètre.",
        body,
        schema=crumb_schema([("Accueil", "index.html"), ("Méthodologie", "methodologie.html"), ("Méthodes", "methodes/index.html")]),
    )


def build_team():
    team = [
        {
            "name": "Gorgui Sène Diallo",
            "role": "PDG & Fondateur",
            "photo": "gorgui.webp",
            "bio": "Trente ans de direction d'organisations de développement. Il a dirigé Africare Sénégal, conduit le passage de PanAfricare d'ONG américaine à ONG africaine, transféré le siège de Washington à Dakar et accompagné des équipes dans plusieurs pays. Il intervient sur la gouvernance, la localisation, le financement et la preuve.",
            "tags": ["Gouvernance", "Localisation", "Financement"],
        },
        {
            "name": "Awa Souleye",
            "role": "Associée — Directrice Marketing & Clientèle",
            "photo": "awa.webp",
            "bio": "Vingt-trois ans dans l'hôtellerie, le tourisme, le marketing et l'événementiel. Elle a dirigé des services commerciaux — Hôtel Casino du Cap Vert, Azalaï, Novotel — et développé des portefeuilles de clients institutions et organisations internationales. Elle pilote la relation client, le développement commercial et les partenariats.",
            "tags": ["Relation client", "Développement", "Événementiel"],
        },
        {
            "name": "Papa Alassane Ndiaye",
            "role": "Associé — Directeur Financement, Réseaux & Compliance",
            "photo": "papa.webp",
            "bio": "Seize ans dans la conception et l'accompagnement de projets à fort impact en Afrique. Titulaire d'un master en économie appliquée de l'Université de Reims, il travaille sur l'entrepreneuriat, l'insertion des jeunes et le développement durable. Il accompagne la gouvernance d'organisations de développement et de coopératives, et intervient sur le financement, les réseaux et la conformité.",
            "tags": ["Financement", "Réseaux", "Compliance"],
        },
        {
            "name": "Ndeye Seynabou Diallo",
            "role": "Assistante Administrative & Responsable Qualité",
            "photo": "ndeye.webp",
            "bio": "Titulaire d'un Bachelor en Business Administration, option qualité (Institut Africain de Management). Elle assure l'organisation administrative, le contrôle qualité, l'amélioration continue et la satisfaction client. Elle est le point de passage des livrables et des procédures du cabinet.",
            "tags": ["Qualité", "Organisation", "Processus"],
        },
    ]
    cards = ""
    for idx, m in enumerate(team):
        tags = "".join(f"<li>{e(x)}</li>" for x in m["tags"])
        cards += f'''<article class="team-card reveal">
  <button class="team-card__photo" type="button" data-team-open="team-{idx}" aria-label="Agrandir le portrait de {e(m['name'])}"><img src="assets/img/team/{m['photo']}?v=7" alt="Portrait de {e(m['name'])}" width="800" height="800" loading="lazy"></button>
  <div class="team-card__body">
    <p class="team-card__role">{e(m['role'])}</p>
    <h2>{e(m['name'])}</h2>
    <p>{e(m['bio'])}</p>
    <ul class="team-card__tags">{tags}</ul>
    <button class="team-card__more" type="button" data-team-open="team-{idx}">Voir la fiche {icon("arrow")}</button>
  </div>
</article>
<dialog class="team-modal" id="team-{idx}" aria-labelledby="team-{idx}-name">
  <button class="team-modal__close" type="button" data-team-close aria-label="Fermer">×</button>
  <div class="team-modal__inner">
    <div class="team-modal__photo"><img src="assets/img/team/{m['photo']}?v=7" alt="Portrait de {e(m['name'])}" width="800" height="800" loading="lazy"></div>
    <div>
      <p class="team-modal__role">{e(m['role'])}</p>
      <h2 id="team-{idx}-name">{e(m['name'])}</h2>
      <p>{e(m['bio'])}</p>
      <ul class="team-card__tags">{tags}</ul>
      <div class="team-modal__cta"><a class="btn btn--primary" href="contact.html">Écrire au cabinet {icon("arrow")}</a></div>
    </div>
  </div>
</dialog>'''
    body = f'''
{page_hero(
    "L'équipe",
    "Quatre profils. Une même exigence : que ça tienne.",
    "Le cabinet réunit des praticiens du développement, du marketing, de la finance et de la qualité. Chacun a dirigé, négocié ou contrôlé avant de conseiller.",
    crumbs=[("Accueil", "index.html"), ("À propos", "a-propos/index.html"), ("L'équipe", None)],
    aside='<span class="k">En bref</span><p>Quatre personnes<br>Trois associés<br>Dakar, Sénégal</p>',
)}

<section class="section section--paper">
  <div class="shell shell--narrow">
    {eyebrow("Le cabinet")}
    <h2>Des praticiens, pas des théoriciens.</h2>
    <p class="lead">Nous ne recrutons pas des profils de présentation. Nous réunissons des personnes qui ont tenu un budget, négocié un contrat, piloté une équipe ou contrôlé un livrable. C'est ce qui nous permet de dire ce qui tient — et ce qui ne tient pas.</p>
  </div>
</section>

<section class="section section--sand">
  <div class="shell">
    <div class="team-grid">{cards}</div>
  </div>
</section>

<section class="section section--paper">
  <div class="shell">
    <div class="section-head section-head--split">
      <div>{eyebrow("Comment nous travaillons")}<h2>Une équipe courte, des responsabilités claires.</h2></div>
      <div><p class="lead" style="font-size:.95rem">Pas de relais junior sur les décisions. Chaque mission a un associé responsable, un point de contrôle qualité et un accès direct au fondateur.</p></div>
    </div>
    <div class="grid grid--3">
      <div class="card"><div class="card__icon">{icon("users")}</div><h3>Un associé pilote</h3><p>Chaque mission est dirigée par un associé, du cadrage à la revue de sortie. Le client sait qui décide et qui rend compte.</p></div>
      <div class="card"><div class="card__icon">{icon("shield")}</div><h3>La qualité passe avant</h3><p>Les livrables passent par un contrôle qualité documenté avant d'être remis. C'est un passage obligé, pas une option.</p></div>
      <div class="card"><div class="card__icon">{icon("compass")}</div><h3>Le fondateur reste accessible</h3><p>Gorgui Sène Diallo intervient sur les arbitrages stratégiques et les relations bailleurs. Il ne délègue pas la promesse.</p></div>
    </div>
  </div>
</section>

{cta_band("")}
'''
    return page(
        "a-propos/equipe.html",
        "L'équipe — GoHUB",
        "Gorgui Sène Diallo, Awa Souleye, Papa Alassane Ndiaye et Ndeye Seynabou Diallo : les praticiens du cabinet GoHUB à Dakar.",
        body,
        schema=[
            {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "item": {"@type": "Person", "name": m["name"], "jobTitle": m["role"]}}
                for i, m in enumerate(team)
            ]},
            crumb_schema([("Accueil", "index.html"), ("À propos", "a-propos/index.html"), ("L'équipe", "a-propos/equipe.html")]),
        ],
    )


def build_methodology():
    phases = "".join(
        f'''<div class="process__step">
  <span class="process__n">0{i + 1}</span>
  <h3>{e(t)}</h3>
  <p>{e(d)}</p>
  <span class="process__meta">{e(out)}</span>
</div>''' for i, (t, dur, d, out) in enumerate(PHASES)
    )
    slug_by_code = {x["code"]: x["slug"] for x in METHOD_PAGES}
    methods = ""
    for m in METHODS:
        points = "".join(f"<li>{icon('check')}{e(p)}</li>" for p in m["points"])
        methods += f'''<div class="card reveal method-card">
  <div class="card__num">{e(m['code'])}</div>
  <h3>{e(m['title'])}</h3>
  <p>{e(m['desc'])}</p>
  <ul class="check-list" style="margin-top:18px">{points}</ul>
  <div class="card__foot"><a class="link-arrow" href="methodes/{slug_by_code[m['code']]}.html">Lire la méthode {icon("arrow")}</a></div>
</div>'''
    discipline = [
        ("Un comité toutes les deux semaines", "Ordre du jour écrit, compte rendu diffusé sous deux jours ouvrés."),
        ("Un livrable par jalon", "Jamais un livrable final unique. Le client voit le travail en cours et peut le contester."),
        ("Une source par affirmation", "Aucun chiffre sans origine, aucune recommandation sans donnée ou sans expérience citée."),
        ("Deux référents côté client", "Dont un opérationnel, pour éviter la dépendance au seul dirigeant."),
        ("Une documentation utilisable sans nous", "Procédures, modèles, modes d'emploi des tableaux de bord."),
        ("Une revue de sortie", "Ce qui a marché, ce qui n'a pas marché, ce que nous ferions autrement. Écrite et archivée."),
    ]
    disc = "".join(f'<div class="def-row"><dt>{e(t)}</dt><dd>{e(d)}</dd></div>' for t, d in discipline)

    body = f'''
{page_hero(
    "Méthodologie",
    "Une méthode n'est pas un jargon. C'est ce qui garantit le même résultat la deuxième fois.",
    "Cinq phases, cinq méthodes propriétaires, six règles de discipline. Ce cadre est ce qui distingue une mission d'un consultant d'une mission de cabinet.",
    crumbs=[("Accueil", "index.html"), ("Méthodologie", None)],
    aside='<span class="k">Le principe</span><p>Aucune phase ne commence sans que la précédente ait produit une décision écrite.</p>',
)}

<section class="section section--paper">
  <div class="shell">
    {section_head("Cinq temps. Aucun raccourci.", "Le cycle", "Le même cycle s'applique à une mission de douze jours comme à une transformation de dix-huit mois. Seule la profondeur change.", split=True)}
    <div class="process">{phases}</div>
  </div>
</section>

<section class="section section--ink">
  <div class="shell">
    <div class="grid grid--2" style="gap:56px;align-items:start">
      <div>
        {eyebrow("La méthode maîtresse")}
        <h2>CAP 90 — cadrer, architecturer, piloter.</h2>
        <div class="cap-def">
          <p><strong>CAP</strong> = Cadrer, Architecturer, Piloter.</p>
          <p><strong>90</strong> = les 90 jours nécessaires pour produire une première preuve, pas la durée totale d'une transformation.</p>
        </div>
        <p class="lead">CAP 90 est le squelette de toute mission de transformation : trois phases — cadrer, architecturer, piloter — et une condition de sortie, le transfert. Un principe : aucune phase ne commence sans que la précédente ait produit une décision écrite.</p>
        <div class="callout callout--ink mt-6" style="margin-top:26px"><strong>Le point d'arbitrage</strong>C'est le point de non-retour : le client décide de financer la mise en œuvre. Un cabinet qui ne sait pas produire une décision à ce stade échoue la plupart du temps, même si son diagnostic était excellent.</div>
      </div>
      <div>
        <div class="def-list">
          <div class="def-row" style="border-color:var(--line-dark)"><dt style="color:var(--muted-dark)">Cadrage</dt><dd style="color:var(--sand)"><strong>Cadrer.</strong> Périmètre, sponsor, contraintes, critères de réussite. Ce que la mission ne traitera pas est écrit noir sur blanc.</dd></div>
          <div class="def-row" style="border-color:var(--line-dark)"><dt style="color:var(--muted-dark)">Architecture</dt><dd style="color:var(--sand)"><strong>Architecturer.</strong> Diagnostic, options, chiffrage, atelier d'arbitrage, note de décision.</dd></div>
          <div class="def-row" style="border-color:var(--line-dark)"><dt style="color:var(--muted-dark)">Pilotage</dt><dd style="color:var(--sand)"><strong>Piloter.</strong> Mise en œuvre des trois priorités, premier tableau de bord, revue de résultat.</dd></div>
          <div class="def-row" style="border-color:var(--line-dark)"><dt style="color:var(--muted-dark)">Transfert</dt><dd style="color:var(--sand)"><strong>Transférer.</strong> Revue d'autonomie, documentation, accompagnement optionnel.</dd></div>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section section--sand">
  <div class="shell">
    {section_head("Des méthodes propriétaires.", "La boîte à outils", "Une méthode documentée peut être enseignée à un junior, et donc à un client. C'est aussi ce qui rend la qualité reproductible.", split=True)}
    <div class="grid grid--2">{methods}</div>
    <div class="mt-10" style="margin-top:38px">{btn("Voir les cinq méthodes", "methodes/index.html", "ghost")}</div>
  </div>
</section>

<section class="section section--paper">
  <div class="shell">
    <div class="grid grid--2" style="gap:56px">
      <div>
        {eyebrow("Discipline de mission")}
        <h2>Des règles qui s'appliquent à toutes les missions, sans exception.</h2>
        <p style="color:var(--muted)">Elles figurent dans chaque lettre de mission. Elles ne sont pas négociables, y compris lorsque le client demande plus de souplesse.</p>
        <div class="callout mt-6" style="margin-top:26px"><strong>La règle des deux signatures</strong>Toute mission commence par deux signatures : celle qui paie et celle qui décide. Quand les deux ne sont pas la même personne, nous l'écrivons et nous prévoyons un point d'arbitrage à J45.</div>
      </div>
      <div class="def-list">{disc}</div>
    </div>
  </div>
</section>

<section class="section section--sand-2">
  <div class="shell">
    <div class="grid grid--3">
      <div class="card"><div class="card__icon">{icon("shield")}</div><h3>Trois portes de qualité</h3><p>Revue interne, revue client, revue de sortie. La facturation du solde dépend de la troisième.</p><div class="card__foot"><a class="link-arrow" href="a-propos/deontologie.html">Voir la démarche {icon("arrow")}</a></div></div>
      <div class="card"><div class="card__icon">{icon("download")}</div><h3>La grille Localisation Ready</h3><p>Une grille de maturité, des critères observables, des seuils de lecture. Le guide complet est disponible sur demande.</p><div class="card__foot"><a class="link-arrow" href="ressources/guide-localisation-ready.html">Lire le guide {icon("arrow")}</a></div></div>
      <div class="card"><div class="card__icon">{icon("calendar")}</div><h3>Un diagnostic flash</h3><p>Une heure et demie pour qualifier le besoin et savoir si nous sommes le bon cabinet. Gratuit, sans engagement.</p><div class="card__foot"><a class="link-arrow" href="diagnostic-flash.html">Réserver un créneau {icon("arrow")}</a></div></div>
    </div>
  </div>
</section>

{cta_band("")}
'''
    return page(
        "methodologie.html",
        "Méthodologie — CAP 90, Localisation Ready, Preuve | GoHUB",
        "Des phases, des méthodes propriétaires et des règles de discipline : la méthodologie qui garantit un résultat reproductible, du diagnostic à la revue d'autonomie.",
        body,
        schema=crumb_schema([("Accueil", "index.html"), ("Méthodologie", "methodologie.html")]),
    )
