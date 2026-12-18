/* GoHUB assistant — FAQ + optional AI. No API key is ever stored here. */
(function () {
  if (window.__GOHUB_ASSISTANT__) return;
  window.__GOHUB_ASSISTANT__ = true;

  var LANG = (document.documentElement.lang || "fr").toLowerCase().indexOf("en") === 0 ? "en" : "fr";
  var SCRIPT = document.currentScript;
  var ROOT = SCRIPT ? new URL("../../", SCRIPT.src).href : "/";
  var ASSETS = new URL("assets/img/assistant/raby/", ROOT).href;
  var AV = "?v=6.10";

  var T = {
    fr: {
      title: "Raby",
      sub: "Assistante virtuelle · GoHUB",
      launcher: "Moi c'est Raby — une question ?",
      intro: "Une question ?",
      introCta: "Demandez à Raby",
      open: "Ouvrir Raby, l’assistante virtuelle du cabinet",
      close: "Fermer",
      greeting: "<p><strong>Bonjour, je suis Raby, l’assistante virtuelle du cabinet.</strong></p><p>Je suis là pour vous guider : nos services, nos méthodes, le diagnostic flash, les délais, nos zones d’intervention et le contact. Je peux aussi vous orienter vers la bonne page.</p>",
      placeholder: "Posez votre question…",
      send: "Envoyer",
      note: "Réponses indicatives. Ne partagez pas de données sensibles. Pour un engagement, écrivez-nous.",
      thinking: "Je cherche…",
      fallback: "Je n’ai pas la réponse exacte. Le plus sûr est de nous écrire : nous répondons sous deux jours ouvrés.",
      contact: "Écrire au cabinet",
      chips: [
        "Quels services proposez-vous ?",
        "Comment se passe un diagnostic flash ?",
        "Combien de temps dure une mission ?",
        "Travaillez-vous hors du Sénégal ?"
      ]
    },
    en: {
      title: "Executive Assistant",
      sub: "Virtual assistant · GoHUB",
      launcher: "I am Raby — any questions?",
      intro: "A question?",
      introCta: "Ask Raby",
      open: "Open GoHUB’s Virtual Executive Assistant",
      close: "Close",
      greeting: "<p><strong>Hello, I’m GoHUB’s Virtual Executive Assistant.</strong></p><p>I answer questions about our services, methods, flash diagnostic, timelines, coverage and contact. I can also point you to the right page.</p>",
      placeholder: "Ask your question…",
      send: "Send",
      note: "Indicative answers. Do not share sensitive data. For a commitment, write to us.",
      thinking: "Looking…",
      fallback: "I don’t have the exact answer. The safest route is to write to us: we reply within two working days.",
      contact: "Contact the firm",
      chips: [
        "What services do you offer?",
        "How does a flash diagnostic work?",
        "How long does an assignment take?",
        "Do you work outside Senegal?"
      ]
    }
  }[LANG];

  function esc(s) {
    return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;").replace(/'/g, "&#39;");
  }
  function norm(s) {
    return String(s).toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[^a-z0-9+ ]/g, " ").replace(/\s+/g, " ").trim();
  }
  var STOP = ("le la les un une des du de d au aux a et ou ou en dans sur pour par avec sans sous vers chez est sont etre " +
    "que qui quoi dont ou quand comment pourquoi plus moins tres bien tout tous toute toutes ce cet cette ces son sa ses leur leurs " +
    "je tu il elle on nous vous ils elles me te se mon ma mes ton ta tes notre votre nos vos y ne pas ni si aussi mais donc car " +
    "the a an of and or to in on for with without from by is are be been do does did what who whom whose which when where why how " +
    "my your our their this that these those it its i you he she we they me them can could would should will shall may might " +
    "fait faire partie genre sorte truc chose svp merci bonjour pouvez pourriez peut veux voudrais savoir dire dites expliquer exister existe " +
    "dans quoi quel quelle quels quelles combien ou pourquoi comment vos votre notre nos mon ma mes ton ta tes").split(" ");
  var STOP_SET = {};
  STOP.forEach(function (m) { if (m) STOP_SET[m] = 1; });
  function stem(m) {
    if (m.length <= 3) return m;
    var s = m
      .replace(/(aux|eaux)$/, "au")
      .replace(/(issements|issement)$/, "is")
      .replace(/(ations|ation|ements|ement)$/, "e")
      .replace(/(iques|ique)$/, "iq")
      .replace(/(ies|ie)$/, "i")
      .replace(/(aient|ais|ait|ions|ons|iez|ez|er|ant|ent|ir|it|is|ée|és|es|s)$/, "");
    return s.length >= 3 ? s : m;
  }
  function tokens(s) {
    return norm(s).split(" ").filter(function (m) { return m && m.length > 1 && !STOP_SET[m]; }).map(stem);
  }
  function rootLink(path) {
    return new URL(path, ROOT).href;
  }
  function linksHTML(entry) {
    var links = (entry.links && entry.links[LANG]) || [];
    if (!links.length) return "";
    return '<div class="gh-links">' + links.map(function (l) {
      return '<a href="' + esc(rootLink(l[0])) + '">' + esc(l[1]) + ' <span aria-hidden="true">→</span></a>';
    }).join("") + "</div>";
  }
  function answerHTML(entry) {
    return "<p>" + esc(entry.a[LANG]).replace(/\n/g, "<br>") + "</p>" + linksHTML(entry);
  }

  var FAQ = [
    {
      id: "services",
      kw: ["service", "services", "offre", "offres", "catalogue", "expertise", "faites-vous", "what do you do", "offer", "expertise"],
      a: {
        fr: "GoHUB intervient sur quatre familles : stratégie et organisation, gouvernance, financement, et preuve/pilotage. Le catalogue couvre neuf services, du conseil en stratégie au manuel de procédures, en passant par la réorganisation, les RH, le suivi-évaluation et la gestion de projet.",
        en: "GoHUB works across four families: strategy and organisation, governance, funding, and proof/steering. The catalogue covers nine services, from strategy consulting to the procedures manual, including reorganisation, HR, monitoring and evaluation, and project management."
      },
      links: {
        fr: [["services/index.html", "Voir les services"], ["methodes/index.html", "Voir les méthodes"]],
        en: [["en/services.html", "See services"], ["en/methods.html", "See methods"]]
      }
    },
    {
      id: "diagnostic",
      kw: ["diagnostic", "flash", "diagnostic flash", "rendez-vous", "90 minutes", "rencontre", "flash diagnostic", "meeting"],
      a: {
        fr: "Le diagnostic flash dure une heure et demie, en visioconférence ou à Dakar. Il est gratuit et sans engagement. L’objectif : nommer la décision qui bloque et vous dire si nous sommes le bon cabinet. Nous répondons sous deux jours ouvrés.",
        en: "The flash diagnostic lasts ninety minutes, by video call or in Dakar. It is free and without commitment. The aim: name the decision that is stuck and tell you whether we are the right firm. We reply within two working days."
      },
      links: {
        fr: [["diagnostic-flash.html", "Demander un diagnostic flash"], ["contact.html", "Nous écrire"]],
        en: [["diagnostic-flash.html", "Request a flash diagnostic"], ["en/contact.html", "Contact us"]]
      }
    },
    {
      id: "duration",
      kw: ["combien de temps", "duree", "durée", "delai", "délai", "semaines", "mois", "long", "how long", "duration", "weeks"],
      a: {
        fr: "Une mission court souvent six à douze semaines, mais il n’y a pas de durée standard : tout dépend du périmètre et de la décision à produire. CAP 90 vise une première preuve en 90 jours, pas la transformation totale.",
        en: "An assignment often runs six to twelve weeks, but there is no standard duration: it depends on the scope and the decision to produce. CAP 90 targets a first piece of proof in 90 days, not the whole transformation."
      },
      links: {
        fr: [["methodes/cap-90.html", "Comprendre CAP 90"]],
        en: [["en/methods/cap-90.html", "Understand CAP 90"]]
      }
    },
    {
      id: "price",
      kw: ["prix", "tarif", "tarifs", "cout", "coût", "combien", "budget", "devis", "honoraires", "price", "cost", "fee", "quote"],
      a: {
        fr: "Il n’y a pas de tarif public. Le budget est fixé après cadrage, parce qu’un prix sans périmètre n’a pas de sens. Nous ne faisons pas de devis détaillé sans cadrage.",
        en: "There is no public price list. The budget is set after scoping, because a price without a scope means nothing. We do not issue a detailed quote without scoping."
      },
      links: {
        fr: [["contact.html", "Demander un cadrage"], ["services/index.html", "Voir les services"]],
        en: [["en/contact.html", "Request a scoping"], ["en/services.html", "See services"]]
      }
    },
    {
      id: "zones",
      kw: ["zone", "zones", "pays", "au senegal", "au sénégal", "afrique de l ouest", "etranger", "étranger", "hors du senegal", "hors du sénégal", "ou etes", "où êtes", "intervenez", "outside senegal", "where are you", "do you work outside", "abroad", "country"],
      a: {
        fr: "Nous intervenons prioritairement au Sénégal, en Gambie et en Guinée-Bissau, depuis notre base de Dakar ; les missions se déroulent sur site. Une extension vers les pays voisins est envisagée à court terme, au rythme des demandes.",
        en: "We work primarily in Senegal, The Gambia and Guinea-Bissau. The firm is based in Dakar; assignments are delivered on site with a single point of contact in Dakar. An extension to neighbouring countries is planned in the near term, as demand arises."
      },
      links: {
        fr: [["index.html#zone", "Voir la carte des pays"], ["contact.html", "Parler de votre zone"]],
        en: [["en/contact.html", "Discuss your location"]]
      }
    },
    {
      id: "languages",
      kw: ["langue", "langues", "francais", "français", "anglais", "wolof", "language", "languages", "english", "french"],
      a: {
        fr: "Nous travaillons en français, en anglais et en wolof. Les livrables sont produits dans la langue de votre bailleur ou de votre conseil d’administration.",
        en: "We work in French, English and Wolof. Deliverables are produced in the language of your donor or board."
      },
      links: {
        fr: [["contact.html", "Nous écrire"]],
        en: [["en/contact.html", "Contact us"]]
      }
    },
    {
      id: "team",
      kw: ["equipe", "équipe", "fondateur", "gorgui", "awa", "papa", "ndeye", "qui", "team", "founder", "who", "people"],
      a: {
        fr: "L’équipe réunit Gorgui Sène Diallo (PDG et fondateur), Awa Ndiaye-Diallo (associée, marketing et clientèle), Papa Alassane Ndiaye (associé, financement, réseaux et compliance) et Ndeye Seynabou Diallo (administration et qualité).",
        en: "The team brings together Gorgui Sène Diallo (CEO and founder), Awa Ndiaye-Diallo (partner, marketing and clients), Papa Alassane Ndiaye (partner, funding, networks and compliance) and Ndeye Seynabou Diallo (administration and quality)."
      },
      links: {
        fr: [["a-propos/equipe.html", "Voir l’équipe"], ["a-propos/fondateur.html", "Le fondateur"]],
        en: [["en/team.html", "See the team"], ["en/founder.html", "The founder"]]
      }
    },
    {
      id: "clients",
      kw: ["client", "clients", "bailleur", "bailleurs", "ong", "association", "cooperative", "coopérative", "institution", "donor", "donors", "ngo", "who do you work with"],
      a: {
        fr: "Nous travaillons avec des ONG, des associations, des réseaux, des coopératives, des programmes, des bailleurs et des institutions. Le point commun : une décision à prendre qui doit tenir devant un bailleur, un conseil ou un auditeur.",
        en: "We work with NGOs, associations, networks, cooperatives, programmes, donors and institutions. The common thread: a decision that must hold up before a donor, a board or an auditor."
      },
      links: {
        fr: [["services/index.html", "Voir les services"], ["realisations/index.html", "Voir les réalisations"]],
        en: [["en/services.html", "See services"], ["realisations/index.html", "See case studies"]]
      }
    },
    {
      id: "approach",
      kw: ["cap 90", "cap90", "methode", "méthode", "approche", "cadrer", "architecturer", "piloter", "method", "approach", "framework"],
      a: {
        fr: "CAP signifie Cadrer, Architecturer, Piloter. Le 90 correspond aux 90 jours nécessaires pour produire une première preuve, pas à la durée totale d’une transformation. Chaque phase se termine par une décision écrite.",
        en: "CAP stands for Frame, Architect, Steer. The 90 refers to the 90 days needed to produce a first piece of proof, not the total length of a transformation. Each phase ends with a written decision."
      },
      links: {
        fr: [["methodes/cap-90.html", "Voir CAP 90"], ["methodes/index.html", "Toutes les méthodes"]],
        en: [["en/methods/cap-90.html", "See CAP 90"], ["en/methods.html", "All methods"]]
      }
    },
    {
      id: "proof",
      kw: ["preuve", "preuves", "rapport", "resultat", "résultat", "impact", "indicateur", "proof", "report", "result", "evidence"],
      a: {
        fr: "Une preuve n’est pas un rapport de plus. C’est une décision écrite, un livrable utilisable, un indicateur qui bouge et un tableau de bord que quelqu’un regarde vraiment. C’est ce que nous installons.",
        en: "Proof is not another report. It is a written decision, a usable deliverable, an indicator that moves and a dashboard someone actually looks at. That is what we install."
      },
      links: {
        fr: [["methodes/preuve.html", "Voir la méthode Preuve"]],
        en: [["en/methods/preuve.html", "See the Proof method"]]
      }
    },
    {
      id: "localisation",
      kw: ["localisation", "localization", "localisation ready", "agenda 2063", "odd", "sdg", "maturite", "maturité"],
      a: {
        fr: "Localisation Ready est une grille de maturité à six dimensions et vingt-quatre critères. Elle permet de savoir si une organisation peut recevoir et gérer directement un financement international, et ce qu’il faut consolider avant.",
        en: "Localisation Ready is a maturity grid with six dimensions and twenty-four criteria. It shows whether an organisation can receive and manage international funding directly, and what must be strengthened first."
      },
      links: {
        fr: [["methodes/localisation-ready.html", "Voir Localisation Ready"]],
        en: [["en/methods/localisation-ready.html", "See Localisation Ready"]]
      }
    },
    {
      id: "contact",
      kw: ["contact", "email", "e-mail", "telephone", "téléphone", "whatsapp", "adresse", "joindre", "appeler", "phone", "address", "reach"],
      a: {
        fr: "Écrivez à gsdiallo@gsd-hub.com ou appelez le +221 33 801 7178. WhatsApp : +221 77 204 3939. Le cabinet est à Dakar, sur rendez-vous. Nous répondons sous deux jours ouvrés.",
        en: "Write to gsdiallo@gsd-hub.com or call +221 33 801 7178. WhatsApp: +221 77 204 3939. The firm is in Dakar, by appointment. We reply within two working days."
      },
      links: {
        fr: [["contact.html", "Page contact"]],
        en: [["en/contact.html", "Contact page"]]
      }
    },
    {
      id: "confidentiality",
      kw: ["confidentialite", "confidentialité", "nda", "secret", "donnees", "données", "confidential", "privacy", "data"],
      a: {
        fr: "Un accord de confidentialité est signé avant tout échange de documents sensibles. Nous ne publions pas de noms de clients sans autorisation écrite.",
        en: "A confidentiality agreement is signed before any sensitive documents are exchanged. We do not publish client names without written permission."
      },
      links: {
        fr: [["a-propos/deontologie.html", "Notre déontologie"]],
        en: [["a-propos/deontologie.html", "Our ethics"]]
      }
    },
    {
      id: "references",
      kw: ["reference", "référence", "references", "références", "logo", "logos", "temoignage", "témoignage", "case study", "case studies", "client logos"],
      a: {
        fr: "Nous ne publions pas de logos clients. Les preuves sont dans les livrables et les décisions, pas dans un mur de logos. Certaines réalisations sont décrites sans nommer le client lorsque la confidentialité l’exige.",
        en: "We do not publish client logos. Proof lives in deliverables and decisions, not in a logo wall. Some case studies are described without naming the client when confidentiality requires it."
      },
      links: {
        fr: [["realisations/index.html", "Voir les réalisations"]],
        en: [["realisations/index.html", "See case studies"]]
      }
    },
    {
      id: "start",
      kw: ["commencer", "demarrer", "démarrer", "premier pas", "rendez-vous", "diagnostic", "start", "begin", "first step", "next step"],
      a: {
        fr: "Le plus simple est le diagnostic flash : une heure et demie, gratuit, sans engagement. Vous repartez avec une lecture claire de la décision qui bloque et une idée du chemin. Écrivez-nous pour caler un créneau.",
        en: "The simplest start is the flash diagnostic: ninety minutes, free, without commitment. You leave with a clear read on the decision that is stuck and a sense of the path. Write to us to book a slot."
      },
      links: {
        fr: [["diagnostic-flash.html", "Demander un diagnostic flash"], ["contact.html", "Nous écrire"]],
        en: [["diagnostic-flash.html", "Request a flash diagnostic"], ["en/contact.html", "Contact us"]]
      }
    },
    {
      id: "funding",
      kw: ["financement", "funding", "bailleur", "investissement", "investissement ong", "conformite", "conformité", "compliance", "dossier"],
      a: {
        fr: "Nous structurons le dossier de financement, alignons les bailleurs et préparons la conformité. Pour les ONG, nous rédigeons aussi le programme d’investissement et appuyons la conformité réglementaire et bailleurs.",
        en: "We structure the funding case, align donors and prepare compliance. For NGOs, we also draft the investment programme and support regulatory and donor compliance."
      },
      links: {
        fr: [["services/reorganisation-institutionnelle.html", "Réorganisation et financement"], ["services/index.html", "Voir les services"]],
        en: [["en/services/reorganisation-institutionnelle.html", "Reorganisation and funding"], ["en/services.html", "See services"]]
      }
    },
    {
      id: "procedures",
      kw: ["procedure", "procédure", "procedures", "manuel", "manuel de procedures", "manual", "processus", "process"],
      a: {
        fr: "Un manuel de procédures ne sert à rien s’il n’est pas utilisé. Nous partons de ce que les équipes font réellement, nous simplifions, puis nous installons les points de contrôle qui tiennent.",
        en: "A procedures manual is useless if nobody uses it. We start from what teams actually do, simplify it, then install the control points that hold."
      },
      links: {
        fr: [["services/manuel-de-procedures.html", "Manuel de procédures"]],
        en: [["en/services/manuel-de-procedures.html", "Procedures manual"]]
      }
    },
    {
      id: "me",
      kw: ["suivi", "evaluation", "évaluation", "suivi-evaluation", "indicateur", "tableau de bord", "monitoring", "evaluation", "dashboard", "kpi"],
      a: {
        fr: "Nous concevons des indicateurs qui servent à décider, pas à remplir un rapport. Le suivi-évaluation se termine avec un tableau de bord utilisable et une routine de collecte tenue par l’équipe.",
        en: "We design indicators that serve decisions, not reports. Monitoring and evaluation ends with a usable dashboard and a collection routine owned by the team."
      },
      links: {
        fr: [["services/suivi-evaluation.html", "Suivi-évaluation"], ["methodes/cockpit-dirigeant.html", "Cockpit dirigeant"]],
        en: [["en/services/suivi-evaluation.html", "Monitoring and evaluation"], ["en/methods/cockpit-dirigeant.html", "Executive Cockpit"]]
      }
    },
    {
      id: "reorg",
      kw: ["reorganisation", "réorganisation", "fusion", "scission", "transfert", "siege", "siège", "reorganisation", "merger", "restructuring"],
      a: {
        fr: "Nous accompagnons les fusions, scissions et transferts de siège : gouvernance, répartition des rôles, processus et conformité. L’objectif est que la nouvelle organisation décide plus vite, pas qu’elle ait un nouvel organigramme.",
        en: "We support mergers, splits and head-office transfers: governance, role allocation, processes and compliance. The aim is a new organisation that decides faster, not just a new org chart."
      },
      links: {
        fr: [["services/reorganisation-institutionnelle.html", "Réorganisation institutionnelle"]],
        en: [["en/services/reorganisation-institutionnelle.html", "Institutional reorganisation"]]
      }
    },
    {
      id: "assistant",
      kw: ["assistante", "assistant", "assistante de direction", "avatar", "qui es-tu", "qui etes-vous", "who are you", "what are you"],
      a: {
        fr: "Je suis Raby, l’assistante virtuelle du cabinet GoHUB. Je réponds à partir du contenu du site et, lorsque l’IA est activée, je peux reformuler et préciser. Pour un avis ferme, le cabinet reste la seule source.",
        en: "I am GoHUB’s Virtual Executive Assistant. I answer from the site content and, when AI is enabled, I can rephrase and add detail. For a firm opinion, the firm remains the only source."
      },
      links: {
        fr: [["contact.html", "Parler au cabinet"]],
        en: [["en/contact.html", "Talk to the firm"]]
      }
    }
  ];

  function findEntry(q) {
    var n = norm(q);
    if (!n) return null;
    var best = null, bestScore = 0;
    FAQ.forEach(function (e) {
      var score = 0;
      e.kw.forEach(function (k) {
        var nk = norm(k);
        if (nk && n.indexOf(nk) !== -1) score += Math.min(3, nk.split(" ").length + 1);
      });
      if (score > bestScore) { bestScore = score; best = e; }
    });
    return bestScore >= 2 ? best : null;
  }

  /* ---- Base de connaissances (chargee au premier usage) ------------------ */
  var KB_READY = false;
  function loadKB(done) {
    if (KB_READY) { if (done) done(); return; }
    KB_READY = true;
    var s = document.createElement("script");
    s.src = new URL("assets/js/assistant-kb.js?v=6.34", ROOT).href;
    s.async = true;
    s.onload = function () { buildIndex(); if (done) done(); };
    s.onerror = function () { buildIndex(); if (done) done(); };
    document.head.appendChild(s);
  }

  var INDEX = [];
  var DF = {};
  function buildIndex() {
    INDEX = [];
    var base = (window.GOHUB_KB || []).filter(function (e) {
      return (e.lang || "fr") === LANG;
    }).map(function (e) {
      return {
        id: e.id,
        title: e.t,
        text: e.x,
        links: (e.l || []).map(function (paire) { return [paire[0], paire[1]]; }),
        weight: e.w || 1,
        keys: (e.k || []).map(function (k) { return tokens(k); }).reduce(function (a, b) { return a.concat(b); }, []),
        anchors: (e.a || []).map(function (k) { return tokens(k); }).reduce(function (a, b) { return a.concat(b); }, [])
      };
    });
    FAQ.forEach(function (e) {
      var liens = (e.links && e.links[LANG]) || [];
      base.push({
        id: e.id,
        title: e.kw[0],
        text: e.a[LANG],
        links: liens.map(function (paire) { return [paire[0], paire[1]]; }),
        weight: 2,
        keys: e.kw.map(function (k) { return tokens(k); }).reduce(function (a, b) { return a.concat(b); }, [])
      });
    });
    INDEX = base;
    DF = {};
    INDEX.forEach(function (e) {
      var vus = {};
      (e.keys || []).concat(tokens(e.title || ""), tokens(e.text || "")).forEach(function (m) {
        if (!vus[m]) { vus[m] = 1; DF[m] = (DF[m] || 0) + 1; }
      });
    });
    INDEX.forEach(function (e) {
      e.body = tokens(e.text || "");
      e.titleTokens = tokens(e.title || "");
    });
  }

  function idf(m) {
    var n = INDEX.length || 1;
    var df = DF[m] || 0;
    return Math.log(1 + n / (1 + df));
  }
  function scoreEntry(e, qTokens) {
    var touches = 0;
    var ancres = 0;
    var score = 0;
    qTokens.forEach(function (m) {
      var touche = 0;
      if (e.anchors && e.anchors.indexOf(m) !== -1) touche = 7;
      else if (e.titleTokens.indexOf(m) !== -1) touche = 4.5;
      else if (e.keys.indexOf(m) !== -1) touche = 4;
      else if (e.body.indexOf(m) !== -1) touche = 1;
      else if (m.length >= 4) {
        var prefixe = m.slice(0, Math.min(4, m.length));
        if (e.titleTokens.some(function (x) { return x.indexOf(prefixe) === 0; })) touche = 2.6;
        else if (e.keys.some(function (x) { return x.indexOf(prefixe) === 0; })) touche = 2.2;
        else if (e.body.some(function (x) { return x.indexOf(prefixe) === 0; })) touche = 0.5;
      }
      if (touche === 7) ancres += 1;
      if (touche > 0) touches += 1;
      var generique = (DF[m] || 0) > (INDEX.length * 0.28);
      score += touche * idf(m) * (generique ? 0.18 : 1);
    });
    return { s: score * (e.weight || 1), n: touches, a: ancres };
  }

  /* Routage par intention : une regle explicite par sujet frequent.
     Les motifs sont ecrits sans accent (le texte est normalise avant le test),
     l'ordre va du plus precis au plus general. */
  var ROUTES = [
    [/digit ?360|digit-360|go.?hub digit|presence digitale|creation de site|refonte de site|site (web|internet)|\bseo\b|referencement|visibilite|e-commerce|boutique en ligne|hebergement|maintenance du site|transformation digitale/, ["digit360"]],
    [/\berp\b|\bcrm\b|outils? metier|logiciel|back.?office|progiciel|systeme d.information|base de donnees|espace membre|\bportail\b|digitalisation|automatisation/, ["erp-crm"]],
    [/preparer|preparer avant|avant le rendez|a apporter|que dois-je/, ["reunion-diagnostic"]],
    [/combien de temps|delai|duree|quand (aurai|repond)|sous combien|rapidite/, ["delais"]],
    [/\bprix\b|tarif|\bcoute\b|combien (ca )?coute|honoraire|devis|budget|\bcher\b|factur|montant/, ["prix", "facture-devis"]],
    [/paiement|payer|reglement|mobile money|orange money|\bwave\b|virement|facture/, ["paiement"]],
    [/\bpays\b|\bzone|gambie|guinee|senegal|dakar|ou (etes|vous etes|situes|travaillez)|afrique de l.ouest|deplacement|sur site/, ["zone"]],
    [/reorganisation|fusion|scission|transfert de siege|\bsiege\b/, ["reorganisation"]],
    [/pilote|dirige la mission|responsable de (la )?mission|qui (s occupe|suit)/, ["equipe"]],
    [/cockpit/, ["cockpit"]],
    [/equipe|associes|fondateur|gorgui|\bawa\b|\bpapa\b|ndeye|\bprofils\b|combien de personnes/, ["equipe"]],
    [/suivi|evaluation|indicateur|tableau de bord|\bkpi\b|monitoring/, ["suivi"]],
    [/ressources humaines|\brh\b|recrutement|organigramme|fichier de poste/, ["rh"]],
    [/manuel|procedures/, ["manuel"]],
    [/renforcement|formation|capacites/, ["renforcement"]],
    [/gestion de projet|chef de projet|planning|jalons/, ["projet"]],
    [/contact|telephone|numero|appeler|\bmail|email|adresse|joindre|whatsapp|rendez-vous/, ["contact"]],
    [/diagnostic|premier (rendez|contact)|\bessai\b|gratuit/, ["diagnostic"]],
    [/commencer|demarrer|premier pas|comment (on )?(fait|travaille|demarre)|processus|etapes/, ["demarrage"]],
    [/livrable|concret|qu.est-ce qu.on (recoit|obtient)|documents?/, ["livrables"]],
    [/reference|clients?|realisation|temoignage|cas client|ils nous ont fait confiance/, ["references"]],
    [/\bsecteurs?\b|\bong\b|association|cooperative|institution|\bpublic\b|prive/, ["secteurs"]],
    [/langue|anglais|francais|wolof|english/, ["langues"]],
    [/confidentialit|confidentiel|\bnda\b|secret|donnees|rgpd|protection/, ["confidentialite"]],
    [/note trimestrielle|newsletter|abonn/, ["note-trimestrielle"]],
    [/deonto|ethique|independance|conflit d.interet|garde-fou/, ["deontologie"]],
    [/financement|bailleur|levee de fonds|subvention|funding|donateur/, ["financement"]],
    [/gouvernance|conseil d.administration|statuts|instances|administrateur/, ["gouvernance"]],
    [/methode|methodologie|cap 90|cockpit|\bpreuve\b|localisation ready|dernier kilometre|approche|demarche/, ["methode"]],
    [/qui es-tu|raby|assistante|robot|\bbot\b|intelligence artificielle/, ["assistante"]],
    [/qui etes-vous|presentation|c.est quoi gohub|que faites-vous|votre metier/, ["presentation"]],
    [/service|offre|prestation|expertise|catalogue|que proposez/, ["services"]],
    [/navigation|plan du site|rubrique|\bsite\b/, ["site"]]
  ];

  function byId(id) {
    for (var i = 0; i < INDEX.length; i++) if (INDEX[i].id === id) return INDEX[i];
    return null;
  }
  function findRoute(ids) {
    for (var j = 0; j < ids.length; j++) {
      var e = byId(LANG === "fr" ? ids[j] : ids[j] + "-" + LANG);
      if (e) return e;
    }
    return null;
  }
  function pack(e) {
    return { text: e.text, links: e.links, entry: e, score: 100 };
  }

  function matchEntry(q) {
    if (!INDEX.length) buildIndex();
    var plat = norm(q);
    var qTokens = tokens(q);
    /* Le routage par intention ne sert que les questions courtes, et l'on retient
       le motif qui apparait le plus tot : « comment structurer la gouvernance
       d'une cooperative » doit parler gouvernance, pas secteurs. */
    if (qTokens.length <= 5) {
      var meilleur = null, position = Infinity;
      for (var i = 0; i < ROUTES.length; i++) {
        var m = ROUTES[i][0].exec(plat);
        if (!m) continue;
        var cible = findRoute(ROUTES[i][1]);
        if (!cible) continue;
        if (m.index < position) { position = m.index; meilleur = cible; }
      }
      if (meilleur) return pack(meilleur);
    }
    if (!qTokens.length) return null;
    var classement = INDEX.map(function (e) {
      var r = scoreEntry(e, qTokens);
      return { e: e, s: r.s, n: r.n, a: r.a };
    }).filter(function (x) { return x.s > 0; }).sort(function (a, b) { return b.s - a.s; });
    if (!classement.length) return null;
    var premier = classement[0];
    var seuil = 2.2;
    // Une phrase longue ne repettera pas le mot du sujet : on se contente d'une correspondance,
    // mais le veto des mots inconnus reste, lui, pour refuser le hors sujet.
    var minimum = qTokens.length <= 5 ? (qTokens.length <= 2 ? 1 : 2) : 1;
    if (premier.s < seuil || (premier.n < minimum && !premier.a)) return null;

    // Un mot rare de la question qui ne figure nulle part = hors sujet.
    var rares = qTokens.filter(function (m) { return idf(m) >= 4.0; });
    var inconnus = rares.filter(function (m) {
      return !INDEX.some(function (e) {
        return e.titleTokens.indexOf(m) !== -1 || e.keys.indexOf(m) !== -1 || e.body.indexOf(m) !== -1;
      });
    });
    // Un mot inconnu ne disqualifie pas une question dont le sujet est clairement reconnu.
    var confiance = qTokens.length > 5 && premier.s >= 6;
    if (rares.length && inconnus.length / rares.length > 0.5 && !confiance) return null;

    // Le mot le plus rare de la question commande le choix final.
    var focus = qTokens.slice().sort(function (a, b) { return idf(b) - idf(a); })[0];
    if (focus && idf(focus) > 2.4) {
      var porteurs = classement.filter(function (x) {
        return x.e.titleTokens.indexOf(focus) !== -1 || x.e.keys.indexOf(focus) !== -1;
      });
      if (porteurs.length && porteurs[0].s >= premier.s * 0.35) premier = porteurs[0];
    }
    var autres = classement.slice(1, 3).filter(function (x) { return x.s >= premier.s * 0.6; });
    return { text: premier.e.text, links: premier.e.links, entry: premier.e, score: premier.s, autres: autres.map(function (x) { return x.e; }) };
  }

  function kbAnswerHTML(m) {
    var liens = (m.links || []).slice(0, 3);
    var autres = (m.autres || []).filter(function (e) {
      return liens.every(function (paire) { return paire[0] !== e.links[0][0]; });
    }).slice(0, 2);
    autres.forEach(function (e) {
      if (e.links && e.links[0]) liens = liens.concat([e.links[0]]);
    });
    var html = "<p>" + esc(m.text).replace(/\n/g, "<br>") + "</p>";
    if (liens.length) {
      html += '<div class="gh-links">' + liens.map(function (paire) {
        return '<a href="' + esc(rootLink(paire[0])) + '">' + esc(paire[1]) + ' <span aria-hidden="true">→</span></a>';
      }).join("") + "</div>";
    }
    return html;
  }

  if (typeof window !== "undefined") {
    window.__rabyAsk = function (q) {
      var m = matchEntry(q);
      return m ? { score: Math.round(m.score * 10) / 10, text: m.text, links: m.links, id: m.entry.id } : null;
    };
    window.__rabyProbeUnused = function (q) {
      var plat = norm(q);
      var tirs = [];
      for (var i = 0; i < ROUTES.length; i++) if (ROUTES[i][0].test(plat)) tirs.push(i + ":" + ROUTES[i][1].join("/"));
      var ids = INDEX.map(function (e) { return e.id; }).filter(function (id) { return /suivi|reorg/.test(id); });
      return { plat: plat, routes: tirs, ids: ids, index: INDEX.length, kb: (window.GOHUB_KB || []).length,
               echantillon: INDEX.slice(0, 8).map(function (e) { return e.id; }),
               pages: INDEX.filter(function (e) { return e.id.indexOf("page:") === 0; }).length };
    };
    window.__rabyReady = function () {
      if (!INDEX.length) { buildIndex(); loadKB(); }
      return INDEX.length;
    };
  }

  var state = { history: [], busy: false, opened: false };
  var endpoints = [];
  if (window.GOHUB_ASSISTANT_ENDPOINT) endpoints.push(window.GOHUB_ASSISTANT_ENDPOINT);
  endpoints.push("/api/chat", "/.netlify/functions/chat");
  endpoints = endpoints.filter(function (v, i, a) { return v && a.indexOf(v) === i; });

  function askAI(text) {
    if (!navigator.onLine || !endpoints.length) return Promise.resolve(null);
    var primary = matchEntry(text);
    var pool = primary ? [primary.entry].concat((primary.autres || [])) : INDEX.slice(0, 3);
    var context = pool.map(function (e) {
      return "Topic: " + (e.title || (e.kw && e.kw[0]) || "") + "\nAnswer: " + (e.text || (e.a && e.a[LANG]) || "");
    }).join("\n\n");
    var body = {
      lang: LANG,
      page: location.pathname,
      context: context,
      messages: state.history.slice(-8)
    };
    var i = 0;
    function next() {
      if (i >= endpoints.length) return Promise.resolve(null);
      var ep = endpoints[i++];
      var ctrl = new AbortController();
      var timer = setTimeout(function () { ctrl.abort(); }, 7000);
      return fetch(ep, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(body),
        signal: ctrl.signal
      }).then(function (r) {
        clearTimeout(timer);
        if (!r.ok) return next();
        return r.json().then(function (d) {
          return d && typeof d.answer === "string" && d.answer.trim() ? d.answer.trim() : next();
        });
      }).catch(function () { clearTimeout(timer); return next(); });
    }
    return next();
  }

  var wrap = document.createElement("div");
  wrap.className = "gh-assistant is-waiting";
  wrap.innerHTML =
    '<button class="gh-launcher" type="button" aria-label="' + esc(T.open) + '" aria-expanded="false">' +
      '<img src="' + esc(ASSETS + "standing.webp" + AV) + '" alt="" width="92" height="120">' +
      '<span class="gh-launcher__label"><span class="gh-cap__kicker">' + esc(T.intro) + '</span>' +
        '<b class="gh-cap__title">' + esc(T.introCta) + '</b></span>' +
      '<span class="gh-cap__icon" aria-hidden="true">' +
        '<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M21 11.5a8.4 8.4 0 0 1-8.5 8.3 9 9 0 0 1-3.8-.8L3 20l1.1-4.5A8.3 8.3 0 0 1 12.5 3.2 8.4 8.4 0 0 1 21 11.5Z"/></svg>' +
      '</span>' +
    '</button>' +
    '<section class="gh-panel" role="dialog" aria-label="' + esc(T.title) + '" aria-modal="false" hidden>' +
      '<img class="gh-figure" src="' + esc(ASSETS + "standing.webp" + AV) + '" alt="" width="500" height="600" aria-hidden="true" decoding="async">' +
      '<header class="gh-head">' +
        '<img class="gh-avatar" src="' + esc(ASSETS + "standing.webp" + AV) + '" alt="" width="40" height="62">' +
        '<div class="gh-head__text"><strong>' + esc(T.title) + '</strong><span>' + esc(T.sub) + '</span></div>' +
        '<button class="gh-close" type="button" aria-label="' + esc(T.close) + '">×</button>' +
      '</header>' +
      '<div class="gh-messages" role="log" aria-live="polite"></div>' +
      '<div class="gh-chips"></div>' +
      '<form class="gh-form">' +
        '<label class="sr-only" for="gh-input">' + esc(T.placeholder) + '</label>' +
        '<input id="gh-input" class="gh-input" type="text" autocomplete="off" placeholder="' + esc(T.placeholder) + '" maxlength="500">' +
        '<button class="gh-send" type="submit" aria-label="' + esc(T.send) + '">' +
          '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6"/></svg>' +
        '</button>' +
      '</form>' +
      '<p class="gh-note">' + esc(T.note) + ' <a href="' + esc(rootLink(LANG === "en" ? "en/contact.html" : "contact.html")) + '">' + esc(T.contact) + '</a></p>' +
    '</section>';
  document.body.appendChild(wrap);

  var launcher = wrap.querySelector(".gh-launcher");
  var panel = wrap.querySelector(".gh-panel");
  var messages = wrap.querySelector(".gh-messages");
  var chips = wrap.querySelector(".gh-chips");
  var form = wrap.querySelector(".gh-form");
  var input = wrap.querySelector(".gh-input");
  var closeBtn = wrap.querySelector(".gh-close");
  var typing = null;
  var launcherImg = wrap.querySelector(".gh-launcher img");
  var avatarImg = wrap.querySelector(".gh-avatar");
  var figureImg = wrap.querySelector(".gh-figure");

  function setFigure(name) {
    var src = ASSETS + name + ".webp" + AV;
    if (launcherImg && launcherImg.getAttribute("src") !== src) launcherImg.src = src;
    if (avatarImg && avatarImg.getAttribute("src") !== src) avatarImg.src = src;
    if (figureImg && figureImg.getAttribute("src") !== src) figureImg.src = src;
  }
  function settleFigure() {
    if (panel.classList.contains("is-open") && !launcher.classList.contains("is-resting")) {
      setFigure("standing");
    }
  }
  function presentAgain() {
    setFigure("answering");
    launcher.classList.add("is-greeting");
    setTimeout(function () { launcher.classList.remove("is-greeting"); }, 900);
    messages.scrollTo({ top: 0, behavior: "smooth" });
    input.focus();
    setTimeout(settleFigure, 900);
  }

  var INTRO_MS = Number(window.GOHUB_ASSISTANT_INTRO_MS) > 0 ? Number(window.GOHUB_ASSISTANT_INTRO_MS) : 9000;
  var introTimer = null;
  var REST_MS = Number(window.GOHUB_ASSISTANT_REST_MS) > 0 ? Number(window.GOHUB_ASSISTANT_REST_MS) : 30000;
  var restTimer = null;
  var REST_LABEL = LANG === "en" ? " (resting)" : " (en veille)";
  function scheduleRest() {
    clearTimeout(restTimer);
    if (panel.classList.contains("is-open")) return;
    restTimer = setTimeout(function () {
      if (panel.classList.contains("is-open")) return;
      launcher.classList.add("is-resting");
      launcher.setAttribute("aria-label", T.open + REST_LABEL);
      setFigure("sitting");
    }, REST_MS);
  }
  function wake() {
    launcher.classList.remove("is-resting");
    launcher.setAttribute("aria-label", T.open);
    setFigure("standing");
    scheduleRest();
  }

  function scroll() { messages.scrollTop = messages.scrollHeight; }
  function add(role, html) {
    var el = document.createElement("div");
    el.className = "gh-msg gh-msg--" + role;
    el.innerHTML = html;
    messages.appendChild(el);
    scroll();
    return el;
  }
  function addUser(text) {
    add("user", "<p>" + esc(text).replace(/\n/g, "<br>") + "</p>");
    state.history.push({ role: "user", content: text });
  }
  function addBot(html, plain) {
    add("bot", html);
    if (plain) state.history.push({ role: "assistant", content: plain });
  }
  function setTyping(on) {
    if (on) {
      if (typing) return;
      setFigure("writing");
      typing = add("bot", '<div class="gh-typing"><img src="' + esc(ASSETS + "writing.webp?v=6") + '" alt="" width="30" height="42"><span class="gh-dots"><i></i><i></i><i></i></span><em>' + esc(T.thinking) + '</em></div>');
    } else if (typing) {
      typing.remove();
      typing = null;
      setFigure("answering");
      setTimeout(settleFigure, 900);
    }
  }
  function renderChips(list) {
    chips.innerHTML = "";
    list.forEach(function (label) {
      var b = document.createElement("button");
      b.type = "button";
      b.className = "gh-chip";
      b.textContent = label;
      b.addEventListener("click", function () { send(label); });
      chips.appendChild(b);
    });
  }
  function fallbackHTML() {
    return '<p>' + esc(T.fallback) + '</p><div class="gh-links"><a href="' + esc(rootLink(LANG === "en" ? "en/contact.html" : "contact.html")) + '">' + esc(T.contact) + ' <span aria-hidden="true">→</span></a></div>';
  }
  function send(text) {
    var q = String(text || "").trim();
    if (!q || state.busy) return;
    state.busy = true;
    input.value = "";
    chips.innerHTML = "";
    addUser(q);
    setTyping(true);
    if (q.length > 90) setFigure("reading");
    var n = norm(q);
    if (/^(bonjour|salut|hello|hi|bonsoir|good morning|good evening)\b/.test(n)) {
      setTimeout(function () {
        setTyping(false);
        addBot("<p>" + esc(T.greeting) + "</p>");
        renderChips(T.chips);
        setFigure("answering");
        setTimeout(settleFigure, 2200);
        state.busy = false;
      }, 350);
      return;
    }
    if (/\b(merci|thank you|thanks)\b/.test(n)) {
      setTimeout(function () {
        setTyping(false);
        addBot("<p>" + (LANG === "en" ? "With pleasure. If you want a firm answer, write to us." : "Avec plaisir. Pour une réponse ferme, écrivez-nous.") + "</p>");
        setFigure("answering");
        setTimeout(settleFigure, 2200);
        state.busy = false;
      }, 300);
      return;
    }
    askAI(q).then(function (ai) {
      setTyping(false);
      if (ai) {
        addBot("<p>" + esc(ai).replace(/\n/g, "<br>") + "</p>", ai);
      } else {
        var m = matchEntry(q);
        if (m) {
          addBot(kbAnswerHTML(m), m.text);
        } else {
          addBot(fallbackHTML(), T.fallback);
        }
      }
      setFigure("answering");
      setTimeout(settleFigure, 2400);
      state.busy = false;
    });
  }

  function open() {
    clearTimeout(introTimer);
    wrap.classList.remove("is-intro");
    wake();
    loadKB();
    setFigure("walking");
    if (state.opened) { panel.hidden = false; }
    panel.hidden = false;
    requestAnimationFrame(function () { panel.classList.add("is-open"); });
    launcher.setAttribute("aria-expanded", "true");
    launcher.classList.add("is-open");
    if (!state.opened) {
      state.opened = true;
      setFigure("answering");
      launcher.classList.add("is-greeting");
      setTimeout(function () { launcher.classList.remove("is-greeting"); }, 900);
      addBot(T.greeting);
      messages.scrollTop = 0;
      renderChips(T.chips);
    }
    setTimeout(function () { input.focus(); }, 180);
    setTimeout(function () { if (panel.classList.contains("is-open")) settleFigure(); }, 650);
  }
  function close() {
    panel.classList.remove("is-open");
    launcher.classList.remove("is-open");
    launcher.setAttribute("aria-expanded", "false");
    setFigure("standing");
    scheduleRest();
    setTimeout(function () { if (!panel.classList.contains("is-open")) panel.hidden = true; }, 220);
  }
  launcher.addEventListener("click", function () {
    if (panel.classList.contains("is-open")) presentAgain(); else open();
  });
  if (avatarImg) {
    avatarImg.addEventListener("click", function () { presentAgain(); });
    avatarImg.setAttribute("role", "button");
    avatarImg.setAttribute("tabindex", "0");
    avatarImg.setAttribute("aria-label", T.title + " — " + T.launcher);
    avatarImg.addEventListener("keydown", function (e) {
      if (e.key === "Enter" || e.key === " ") { e.preventDefault(); presentAgain(); }
    });
  }
  closeBtn.addEventListener("click", close);
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    send(input.value);
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && panel.classList.contains("is-open")) close();
  });
  document.addEventListener("click", function (e) {
    if (e.target && e.target.closest && e.target.closest(".gh-chip")) return;
    if (panel.classList.contains("is-open") && !wrap.contains(e.target)) close();
  });
  input.addEventListener("input", function () {
    if (!input.value.trim()) return;
    setFigure("writing");
  });
  input.addEventListener("blur", function () {
    setTimeout(function () { if (!input.value.trim()) settleFigure(); }, 1200);
  });
  launcher.addEventListener("mouseenter", wake);
  launcher.addEventListener("focus", wake);
  launcher.addEventListener("touchstart", wake, { passive: true });
  document.addEventListener("mousemove", function () {
    if (launcher.classList.contains("is-resting")) wake();
  }, { passive: true });
  setTimeout(function () {
    wrap.classList.remove("is-waiting");
    wrap.classList.add("is-intro");
    setFigure("answering");
    launcher.classList.add("is-greeting");
    setTimeout(function () { launcher.classList.remove("is-greeting"); }, 900);
    introTimer = setTimeout(function () {
      if (!panel.classList.contains("is-open")) wrap.classList.remove("is-intro");
    }, INTRO_MS);
    scheduleRest();
  }, 3000);

  /* Assistante deplacable : glisser-deposer, position memorisee, panneau qui suit */
  var POS_KEY = "gohub.assistant.pos";
  var dragging = false, dragMoved = false, startX = 0, startY = 0, originX = 0, originY = 0, suppressClick = false;

  function clampNum(v, min, max) { return Math.min(Math.max(v, min), max); }
  function limits() {
    var w = wrap.offsetWidth || 104, h = wrap.offsetHeight || 136;
    return { maxX: Math.max(16, window.innerWidth - w - 16), maxY: Math.max(16, window.innerHeight - h - 16) };
  }
  function layoutPanel() {
    if (!panel) return;
    var r = wrap.getBoundingClientRect();
    var large = window.matchMedia("(min-width: 1180px)").matches;
    var entete = document.querySelector(".site-header");
    var plafond = entete ? Math.max(12, entete.getBoundingClientRect().bottom + 8) : 12;
    var dispo = Math.max(240, window.innerHeight - plafond - 16);
    var pw = large ? Math.min(884, window.innerWidth - 48) : Math.min(392, window.innerWidth - 20);
    var ph = Math.min(large ? 664 : 620, dispo);
    panel.style.width = pw + "px";
    var vw = window.innerWidth;
    var ecart = large ? 18 : 12;
    var aDroite = r.right + ecart;
    var aGauche = r.left - ecart - pw;
    var left;
    if (aDroite + pw <= vw - 12) {
      left = aDroite;
    } else if (aGauche >= 12) {
      left = aGauche;
    } else {
      left = (vw - pw) / 2;
    }
    panel.style.left = clampNum(Math.round(left), 12, Math.max(12, vw - pw - 12)) + "px";
    panel.style.right = "auto";
    panel.style.height = ph + "px";
    var top;
    if (r.top > window.innerHeight / 2) {
      top = r.top - 12 - ph;
    } else {
      top = r.bottom + 12;
    }
    top = clampNum(top, plafond, Math.max(plafond, window.innerHeight - ph - 12));
    panel.style.top = top + "px";
    panel.style.bottom = "auto";
  }
  function place(x, y, remember) {
    var b = limits();
    x = clampNum(x, 16, b.maxX);
    y = clampNum(y, 16, b.maxY);
    wrap.style.left = x + "px";
    wrap.style.top = y + "px";
    wrap.style.bottom = "auto";
    wrap.classList.add("is-placed");
    layoutPanel();
    if (remember) {
      try { localStorage.setItem(POS_KEY, JSON.stringify({ x: Math.round(x), y: Math.round(y) })); } catch (e) {}
    }
  }
  function resetPos() {
    try { localStorage.removeItem(POS_KEY); } catch (e) {}
    wrap.classList.remove("is-placed");
    wrap.style.left = wrap.style.top = wrap.style.bottom = "";
    panel.style.left = panel.style.top = panel.style.height = "";
  }
  launcher.addEventListener("pointerdown", function (e) {
    if (e.pointerType === "mouse" && e.button !== 0) return;
    var r = wrap.getBoundingClientRect();
    e.preventDefault();
    startX = e.clientX; startY = e.clientY;
    originX = r.left; originY = r.top;
    dragMoved = false;
    dragging = true;
    wrap.classList.add("is-dragging");
    try { launcher.setPointerCapture(e.pointerId); } catch (err) {}
  });
  launcher.addEventListener("pointermove", function (e) {
    if (!dragging) return;
    var dx = e.clientX - startX, dy = e.clientY - startY;
    if (!dragMoved && Math.abs(dx) + Math.abs(dy) < 6) return;
    dragMoved = true;
    wake();
    place(originX + dx, originY + dy, false);
  });
  function endDrag() {
    if (!dragging) return;
    dragging = false;
    wrap.classList.remove("is-dragging");
    if (dragMoved) {
      var r = wrap.getBoundingClientRect();
      place(r.left, r.top, true);
      suppressClick = true;
      setTimeout(function () { suppressClick = false; }, 400);
    }
  }
  launcher.addEventListener("pointerup", endDrag);
  launcher.addEventListener("pointercancel", endDrag);
  launcher.addEventListener("lostpointercapture", endDrag);
  window.addEventListener("pointerup", endDrag, true);
  window.addEventListener("pointercancel", endDrag, true);
  window.addEventListener("blur", endDrag);
  window.addEventListener("contextmenu", function () { endDrag(); });
  launcher.addEventListener("click", function (e) {
    if (suppressClick) { e.preventDefault(); e.stopPropagation(); }
  }, true);
  launcher.addEventListener("contextmenu", function (e) {
    e.preventDefault();
    resetPos();
  });
  window.addEventListener("resize", function () {
    if (wrap.classList.contains("is-placed")) {
      var r = wrap.getBoundingClientRect();
      place(r.left, r.top, false);
    }
  });
  if (window.MutationObserver && panel) {
    new MutationObserver(function () {
      if (panel.classList.contains("is-open")) layoutPanel();
    }).observe(panel, { attributes: true, attributeFilter: ["class"] });
  }
  (function restorePosition() {
    var saved = null;
    try { saved = JSON.parse(localStorage.getItem(POS_KEY) || "null"); } catch (e) { saved = null; }
    if (saved && typeof saved.x === "number" && typeof saved.y === "number") place(saved.x, saved.y, false);
  })();

  // --- Bande d'accueil : les puces ouvrent Raby et posent la question ---
  document.addEventListener("click", function (e) {
    var cible = e.target && e.target.closest ? e.target.closest("[data-raby-ask]") : null;
    if (!cible) return;
    e.preventDefault();
    var q = cible.getAttribute("data-raby-ask") || "";
    open();
    setTimeout(function () {
      if (q) {
        input.value = q;
        if (form.requestSubmit) form.requestSubmit();
        else form.dispatchEvent(new Event("submit", { bubbles: true, cancelable: true }));
      } else {
        try { input.focus(); } catch (err) {}
      }
    }, 320);
  });
  // --- Capsule : format complet dans la zone hero, medaillon seul au-dehors ---
  var zoneHero = document.querySelector(".hero, .page-hero");
  function majMini() {
    var dansHero = false;
    if (zoneHero) {
      var rz = zoneHero.getBoundingClientRect();
      dansHero = rz.bottom > window.innerHeight * 0.30 && rz.top < window.innerHeight;
    }
    wrap.classList.toggle("is-mini", !dansHero);
  }
  majMini();
  window.addEventListener("scroll", majMini, { passive: true });
  window.addEventListener("resize", majMini);
})();
