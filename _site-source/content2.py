# -*- coding: utf-8 -*-
"""Contenus complémentaires : preuves, méthodes, réalisations, ressources."""

AUDIENCES = [
    ("building", "ONG", "Nationales et internationales, en croissance ou en localisation."),
    ("users", "Associations", "Fondations, associations de développement, organisations de base."),
    ("network", "Réseaux d'acteurs", "Faîtières, collectifs, consortiums, plateformes nationales."),
    ("sprout", "Coopératives de producteurs", "Agriculture, élevage, pêche, transformation, services."),
    ("target", "Programmes et projets", "Programmes multi-sites, projets financés, unités de gestion."),
    ("handshake", "Organisations communautaires", "Groupements, associations villageoises, mutuelles."),
    ("globe", "Bailleurs et partenaires techniques", "Fondations, agences, coopérations, programmes régionaux."),
    ("scale", "Institutions publiques", "Ministères, collectivités, agences, établissements publics."),
]

MANIFESTO_GAPS = [
    (
        "De la stratégie à l'exécution",
        "Une stratégie validée en atelier devient rarement un ensemble de décisions opposables : arbitrages budgétaires, priorités trimestrielles, responsables nommés. Sans cette traduction, la stratégie reste un document que l'on ressort une fois par an.",
    ),
    (
        "De la promesse à la preuve",
        "Une organisation promet de réduire la mortalité maternelle, d'augmenter les rendements ou d'améliorer la gouvernance locale. Elle mesure souvent des activités — formations, bénéficiaires — plutôt que des changements. L'écart se paie en financements non renouvelés.",
    ),
    (
        "Du financement à la capacité",
        "Une subvention supplémentaire augmente le volume d'activité sans augmenter proportionnellement la capacité administrative. Au-delà d'un certain seuil, la croissance détruit la qualité : retards de reporting, audits défavorables, turn-over, conflits de gouvernance.",
    ),
]

PILLARS = [
    {
        "num": "01",
        "title": "Gouvernance",
        "desc": "Des instances qui décident réellement, des délégations claires, des procédures appliquées. Le socle sans lequel aucun financement ne tient.",
        "items": ["Statuts et règlement intérieur", "Matrice des délégations", "Procédures testées sur cas réels"],
    },
    {
        "num": "02",
        "title": "Financement",
        "desc": "Un modèle économique lisible, un pipeline diversifié, un dossier de due diligence qui passe. La capacité à ne plus dépendre d'un seul bailleur.",
        "items": ["Modèle économique et scénarios", "Pipeline de financement", "Dossier bailleur et due diligence"],
    },
    {
        "num": "03",
        "title": "Preuve",
        "desc": "Douze indicateurs, un dispositif MEAL, des décisions tracées, des résultats démontrables. La preuve comme actif, pas comme obligation.",
        "items": ["Théorie du changement et cadre logique", "Baseline et tableau de bord", "Rapports et évaluations"],
    },
]

DIFFERENTIATORS = [
    ("Un praticien, pas un théoricien", "Le fondateur a dirigé des organisations multi-bailleurs, des équipes et des réseaux partenaires. Il a été des deux côtés de la table : celui qui demande et celui qui rend compte.", "briefcase"),
    ("Nous installons, nous ne recommandons pas", "Chaque mission se termine par un geste installé, un rituel tenu, un indicateur vivant — pas par un rapport de plus.", "settings"),
    ("Le prix d'un cabinet de terrain", "Pas de frais de siège importés, pas de junior supervisé à distance. Un prix plafonné, un senior présent, une équipe locale.", "tag"),
    ("Le transfert est dans le contrat", "Chaque mission inclut une documentation utilisable sans nous et une revue d'autonomie. Un client qui nous appelle pour tout n'est pas un bon client.", "graduation"),
]

FRONTIERES = [
    ("Conseil juridique", "Rédigé par un avocat partenaire. Nous conduisons l'opération, nous ne signons pas les actes."),
    ("Expertise comptable et audit légal", "Réalisés par un cabinet inscrit à l'ordre. Nous préparons et nous corrigeons, nous ne certifions pas."),
    ("Recrutement et paie", "Nous construisons l'architecture RH ; l'exécution reste interne ou confiée à un prestataire spécialisé."),
    ("Évaluation d'impact indépendante", "Nous ne pouvons pas évaluer une structure que nous conseillons. Les deux rôles sont incompatibles."),
    ("Certification et accréditation", "Nous préparons aux référentiels ; la certification est délivrée par l'organisme habilité."),
    ("Direction générale par intérim", "Nous préparons la décision, nous ne la prenons pas. Aucune signature au nom du client."),
]

DEONTOLOGIE = [
    ("Indépendance", "Nous refusons toute mission dont la conclusion est conditionnée par un financeur ou par un résultat attendu."),
    ("Conflits d'intérêts", "Nous n'évaluons pas une structure que nous conseillons et nous ne conseillons pas deux concurrents sur le même appel d'offres."),
    ("Confidentialité", "Toute information reçue est couverte par un accord de confidentialité signé avant le diagnostic."),
    ("Données personnelles", "Traitement conforme à la loi sénégalaise sur les données personnelles et aux principes de minimisation."),
    ("Sauvegarde des personnes", "Politique de protection contre le harcèlement et les abus, applicable à nos consultants et à nos partenaires."),
    ("Anti-corruption", "Refus de tout paiement de facilitation, traçabilité des dépenses, signalement interne obligatoire."),
]

QUALITY_GATES = [
    ("Revue interne", "Tout livrable est relu par une personne qui n'a pas participé à sa rédaction : cohérence, sources, orthographe, lisibilité."),
    ("Revue client", "Une maquette est présentée avant la rédaction finale ; les commentaires sont tracés et traités."),
    ("Revue de sortie", "Un bilan écrit évalue la satisfaction, les écarts et les enseignements à capitaliser. La facturation du solde en dépend."),
]

TIMELINE = [
    ("1994 — 2014", "Direction technique, Africare Sénégal", "Des programmes multi-bailleurs, des bureaux de terrain, des équipes encadrées. Négociation directe avec les bailleurs bilatéraux et multilatéraux, les agences des Nations unies et le secteur privé."),
    ("2014 — 2015", "Développement des affaires, onze pays francophones", "Un portefeuille construit sur une connaissance fine des bailleurs et des cycles de financement."),
    ("2015 — 2020", "Direction pays, Africare Sénégal", "Une croissance soutenue du portefeuille, des équipes élargies et un réseau d'organisations sous-récipiendaires."),
    ("2020 — 2023", "Création de PanAfricare", "Passage d'une ONG américaine au statut d'ONG africaine, transfert du siège de Washington à Dakar, enregistrement dans plusieurs pays."),
    ("2023 — 2026", "Direction exécutive, Sister Cities International Sénégal", "Un mandat explicite de diagnostic institutionnel et de redynamisation, au plus près des collectivités et des organisations de base."),
    ("2026", "Création de GoHUB", "Un cabinet qui installe la gouvernance, le financement et la preuve, avec une conviction : la valeur se crée dans les systèmes, pas dans les rapports."),
]

METHODS = [
    {
        "code": "CAP 90",
        "title": "Cadrer, architecturer, piloter",
        "desc": "Le squelette de toute mission de transformation. Trois phases, douze jalons, un principe : aucune phase ne commence sans que la précédente ait produit une décision écrite.",
        "points": ["J15 : cadrage et périmètre", "J45 : décision de financement de la mise en œuvre", "J90 : premier résultat prouvable"],
    },
    {
        "code": "LRE",
        "title": "Localisation Ready",
        "desc": "Une grille de maturité en six dimensions et vingt-quatre critères, pour savoir si une organisation peut recevoir et gérer directement un financement international.",
        "points": ["Seuils : fragile, en transition, finançable", "Une preuve exigée par note", "Plan de mise à niveau chiffré"],
    },
    {
        "code": "PRE",
        "title": "Preuve",
        "desc": "Quatre étages — activités, produits, effets, impact — et un dispositif qui les relie. La preuve devient un actif quand elle entre dans une réunion.",
        "points": ["Théorie du changement explicite", "Baseline et cadre logique", "Douze indicateurs, trois rythmes"],
    },
    {
        "code": "CDR",
        "title": "Cockpit Dirigeant",
        "desc": "Douze indicateurs, quatre familles, trois rythmes. Un tableau de bord qui déclenche des décisions, pas un décor de réunion.",
        "points": ["Finance, programme, organisation, risque", "Revue mensuelle, trimestrielle, annuelle", "Un seuil d'alerte par indicateur"],
    },
    {
        "code": "SDK",
        "title": "Dernier Kilomètre",
        "desc": "Voir, faire avec, laisser faire. Une méthode de retrait programmé : à quel moment le client est-il devenu capable de faire sans nous, et comment le prouve-t-on ?",
        "points": ["Trois jours d'immersion", "Cycles exécutés avec les équipes", "Revue d'autonomie"],
    },
]

PHASES = [
    ("Diagnostic", "2 à 4 semaines", "Comprendre le problème réel, les contraintes et ce que l'organisation sait déjà faire.", "Note de diagnostic et trois priorités"),
    ("Co-construction", "2 à 4 semaines", "Dessiner la solution avec ceux qui l'exécuteront, pas contre eux.", "Architecture cible et plan de transition"),
    ("Mise en œuvre", "6 à 12 semaines", "Installer les premiers gestes, les premiers rituels, les premiers indicateurs.", "Dispositif installé et testé"),
    ("Accompagnement", "3 à 12 mois", "Tenir la mise en œuvre dans la durée, corriger, transférer.", "Revue d'autonomie documentée"),
    ("Évaluation", "1 à 2 semaines", "Mesurer ce qui a changé, ce qui n'a pas changé, et ce que l'on ferait autrement.", "Bilan écrit et recommandations"),
]

OFFERS = [
    {
        "code": "B90",
        "title": "Boussole 90",
        "promise": "Un cap clair et opposable en trois mois.",
        "duration": "12 à 15 jours",
        "price": "4,5 à 7,5 M FCFA",
        "features": ["Diagnostic express", "Priorités arbitrées", "Plan trois mois avec responsables et budgets", "Tableau de bord d'indicateurs"],
        "featured": True,
        "href": "services/conseil-en-strategie.html",
    },
    {
        "code": "LRE",
        "title": "Localisation Ready",
        "promise": "Être finançable directement, sans se mettre en danger.",
        "duration": "25 à 30 jours",
        "price": "9 à 13 M FCFA",
        "features": ["Note de maturité sur six dimensions", "Plan de mise à niveau chiffré", "Dossier de due diligence assemblé", "Restitution au conseil et aux bailleurs"],
        "featured": False,
        "href": "services/reorganisation-institutionnelle.html",
    },
    {
        "code": "SDK",
        "title": "SDK 90 — dernier kilomètre",
        "promise": "Que le plan devienne un geste, en trois mois.",
        "duration": "15 à 20 jours",
        "price": "6 à 9 M FCFA",
        "features": ["Immersion sur site", "Cycles exécutés avec les équipes", "Liste des blocages avec responsable et date", "Revue d'autonomie"],
        "featured": False,
        "href": "services/gestion-de-projet.html",
    },
]

VERBATIMS = [
    ("« Aidez-moi à obtenir ce financement sans mettre l'organisation en danger. »", "Dirigeante, ONG nationale"),
    ("« Je ne sais pas si mes équipes font ce que nous avons décidé. »", "Directeur, programme multi-sites"),
    ("« Mon conseil d'administration me demande des comptes que je ne peux pas rendre. »", "Directeur exécutif, fondation"),
    ("« On m'a imposé un outil que personne n'utilise. »", "Responsable suivi-évaluation"),
    ("« Je vais perdre mon meilleur cadre et je n'ai personne derrière. »", "Présidente, coopérative"),
    ("« Je passe mes journées à éteindre des feux au lieu de construire. »", "Fondateur, entreprise sociale"),
]

FAQ_HOME = [
    (
        "Qu'est-ce qu'un diagnostic flash ?",
        "Une heure et demie, sans engagement, avec le fondateur ou un associé senior. Nous écoutons, nous reformulons, nous testons l'adéquation. À la fin, vous repartez avec un avis clair : nous sommes le bon cabinet, ou nous ne le sommes pas et nous vous orientons. Si la suite a du sens, une note de compréhension vous est envoyée sous deux jours ouvrés.",
    ),
    (
        "Combien coûte une mission ?",
        "Le budget est fixé après cadrage, en fonction du périmètre et du niveau d'intervention. Nous ne travaillons pas en dessous d'un seuil qui garantit le temps nécessaire à un résultat. Un prix bas n'est pas un cadeau : il installe une référence dont on ne sort plus.",
    ),
    (
        "Travaillez-vous avec les bailleurs ?",
        "Oui, dans deux configurations : lorsque le bailleur finance une mission pour une organisation partenaire, et lorsqu'il nous demande d'évaluer la capacité d'un partenaire. Dans le premier cas, nous demandons que le dirigeant co-signe la lettre de mission. Nous n'acceptons aucune rémunération proportionnelle aux fonds levés.",
    ),
    (
        "Intervenez-vous hors du Sénégal ?",
        "Oui, dans l'espace UEMOA et CEDEAO, avec un réseau d'experts associés. Nous privilégions les missions où nous pouvons être présents physiquement, dans une langue que nous parlons et un cadre juridique que nous comprenons.",
    ),
    (
        "Pourquoi n'y a-t-il pas de logos de clients sur votre site ?",
        "Parce que le cabinet est récent et que nous refusons de transformer un parcours en portefeuille. Les preuves que nous exposons sont celles du fondateur : des portefeuilles dirigés, une transformation institutionnelle conduite, une publication scientifique. Les études de cas sont publiées avec l'accord écrit des organisations, et anonymisées lorsque ce n'est pas possible.",
    ),
    (
        "Pouvez-vous nous accompagner après la mission ?",
        "Oui. Trois formats : l'accompagnement annuel, le compagnonnage de direction (un à deux jours par mois, avec un retrait programmé) et l'abonnement de pilotage. Aucun de ces formats ne remplace une embauche : ils préparent la personne qui occupera le poste, ou vérifient qu'elle peut l'occuper.",
    ),
    (
        "Quelle est votre différence avec un cabinet international ?",
        "Le prix, la présence et la langue. Pas de frais de siège importés, pas de junior supervisé à distance : un senior présent, qui connaît les procédures bailleurs et les réalités administratives locales. Nous ne cherchons pas à concurrencer une mission à 300 000 euros ; nous cherchons à être le cabinet que l'on appelle quand il faut que ça marche.",
    ),
    (
        "Comment garantissez-vous la confidentialité ?",
        "Un accord de confidentialité est signé avant le diagnostic. Les données sont minimisées, stockées sur des espaces contrôlés et restituées au client à la fin de la mission. Nous appliquons la loi sénégalaise sur les données personnelles et nous déclarons tout traitement auprès de la Commission de protection des données.",
    ),
]

CASES = [
    {
        "slug": "localisation-panafricare",
        "kicker": "Réorganisation institutionnelle",
        "title": "Faire changer une organisation de nationalité",
        "excerpt": "Passer d'une ONG américaine à une ONG africaine, transférer le siège de Washington à Dakar et tenir les contrats dans plusieurs pays : ce que la localisation exige vraiment.",
        "image": "community.webp",
        "year": "2020 — 2023",
        "duration": "3 ans",
        "sector": "sante",
        "service": "reorganisation-institutionnelle",
        "context": "Africare, ONG américaine présente en Afrique depuis des décennies, décide de créer PanAfricare : une organisation africaine, avec son siège à Dakar. Le chantier est immense — statuts, conseil d'administration, trésorerie de transition, transfert des contrats, enregistrement dans plusieurs pays, négociation avec les bailleurs, sortie du cadre juridique américain.",
        "problem": "La décision était politique. La difficulté était opérationnelle : comment transférer une organisation sans perdre ses contrats, ses équipes et sa capacité à rendre compte ? Chaque bailleur avait ses propres exigences de continuité, chaque pays son propre régime d'enregistrement, et la trésorerie de transition n'était financée par personne.",
        "action": [
            ("Séquencer", "Décomposition en six chantiers — statuts, siège, personnel, contrats, bailleurs, systèmes — avec un jalon de décision par chantier."),
            ("Chiffrer la transition", "Un plan de trésorerie mois par mois, couvrant les doublons de structure et les coûts juridiques."),
            ("Tenir les bailleurs", "Une note de continuité par bailleur, un interlocuteur unique, un point bimensuel jusqu'à la bascule."),
            ("Installer la nouvelle gouvernance", "Un conseil reconstitué, des délégations de signature, un reporting conforme aux deux cadres juridiques pendant la transition."),
        ],
        "results": [("7", "pays enregistrés"), ("1", "siège transféré"), ("0", "contrat interrompu")],
        "lesson": "La localisation n'est pas une déclaration d'intention : c'est une opération de transfert de propriété, de risque et de compétence. Ce qui la fait échouer, ce n'est presque jamais la volonté politique ; c'est la trésorerie, les statuts et les délégations.",
        "quote": "Ce que cela exige ne s'apprend pas dans un manuel. Cela s'apprend en le faisant, avec un juriste, un financier et beaucoup de méthode.",
        "disclaimer": "Cas issu du parcours du fondateur, avant la création de GoHUB. Organisation citée avec son accord.",
    },
    {
        "slug": "croissance-portefeuille",
        "kicker": "Développement organisationnel",
        "title": "Croître sans perdre la qualité",
        "excerpt": "Un portefeuille pays en forte croissance, des équipes élargies et un réseau d'organisations sous-récipiendaires : la croissance comme problème de capacité, pas de contrat.",
        "image": "group_field.webp",
        "year": "2015 — 2020",
        "duration": "5 ans",
        "sector": "agriculture",
        "service": "developpement-organisationnel",
        "context": "Le portefeuille pays d'Africare Sénégal connaît une croissance soutenue, avec des équipes élargies et un réseau d'organisations sous-récipiendaires. La croissance ne vient pas d'un contrat unique mais d'une discipline : concentration sur trois secteurs, qualité des propositions, relation bailleur suivie.",
        "problem": "À ce niveau de croissance, le risque n'est pas commercial : il est administratif. Les procédures tiennent pour dix projets, pas pour trente. Les équipes de terrain prennent des engagements que le siège ne peut pas honorer, et les rapports arrivent en retard.",
        "action": [
            ("Concentrer", "Trois secteurs, pas sept. La concentration a permis de construire une expertise vendable et une qualité démontrable."),
            ("Outiller le suivi", "Un dispositif de suivi qui remonte les résultats, pas seulement les activités, et qui entre dans la réunion de direction."),
            ("Professionnaliser la relation bailleur", "Un interlocuteur par bailleur, un calendrier de reporting, une revue trimestrielle des risques."),
            ("Renforcer les sous-récipiendaires", "Un dispositif de suivi et d'accompagnement des organisations partenaires, condition de la conformité."),
        ],
        "results": [("", "croissance du portefeuille"), ("", "portefeuille annuel"), ("300", "organisations suivies")],
        "lesson": "La croissance d'une organisation de développement est d'abord une croissance de sa capacité de preuve. Les bailleurs financent ceux qui démontrent ; les autres attendent.",
        "quote": "Nous n'avons pas gagné plus de contrats. Nous sommes devenus meilleurs pour prouver ce que nous faisions.",
        "disclaimer": "Cas issu du parcours du fondateur, avant la création de GoHUB.",
    },
    {
        "slug": "sante-communautaire-mhealth",
        "kicker": "Suivi-évaluation & innovation",
        "title": "Innover en santé communautaire, et le prouver",
        "excerpt": "Introduire les technologies de l'information dans la gestion de la santé communautaire à grande échelle, puis publier les résultats : la différence entre un pilote et un dispositif.",
        "image": "mhealth.webp",
        "year": "2016 — 2019",
        "duration": "3 ans",
        "sector": "sante",
        "service": "suivi-evaluation",
        "context": "Portée avec Grands Défis Canada, l'initiative « Saving Lives at Birth » a introduit les technologies de l'information dans la gestion de la santé communautaire à grande échelle au Sénégal. Le travail a donné lieu à une publication scientifique sur une intervention mHealth améliorant la santé maternelle.",
        "problem": "Les projets pilotes réussissent souvent parce qu'une équipe dédiée les porte. Le passage à l'échelle échoue quand cette équipe se retire. La question n'était donc pas technique : comment installer un dispositif qui survive au départ du projet ?",
        "action": [
            ("Partir du geste", "Les outils ont été conçus avec les agents de santé communautaire, sur leurs tournées, pas depuis un bureau."),
            ("Mesurer avant de généraliser", "Une baseline, des indicateurs de processus et de résultat, et un test sur un district avant extension."),
            ("Documenter", "Un protocole, des données, une analyse, une publication. La documentation est ce qui permet la reproductibilité."),
            ("Transférer", "Les procédures et la formation ont été intégrées au dispositif national, pas maintenues dans un projet parallèle."),
        ],
        "results": [("1", "publication indexée"), ("1", "dispositif national"), ("3", "districts pilotes")],
        "lesson": "L'innovation n'est pas un projet pilote : c'est un dispositif de mesure, une documentation et une capacité de généralisation. Sans ces trois éléments, elle meurt au premier changement d'équipe.",
        "quote": "Une intervention qui n'est pas mesurée n'est pas une innovation. C'est une intuition bien intentionnée.",
        "disclaimer": "Travaux conduits avant la création de GoHUB, dans le cadre d'un programme multi-bailleurs.",
    },
    {
        "slug": "modernisation-administration",
        "kicker": "Réforme & numérique",
        "title": "Réformer l'administration par le numérique",
        "excerpt": "Automatiser les procédures fiscales, réorganiser les services et former les décideurs : pourquoi le numérique échoue quand il automatise un désordre.",
        "image": "women_group.webp",
        "year": "Début des années 1990",
        "duration": "2 ans",
        "sector": "developpement-local",
        "service": "manuel-de-procedures",
        "context": "Au ministère de la Modernisation de l'État, la mission consistait à automatiser les procédures fiscales de l'administration sénégalaise, avec un financement américain : conception des systèmes, réorganisation des procédures, formation des chefs de département des Finances et des cabinets du Premier ministre et du Président.",
        "problem": "Le logiciel n'était pas le problème. Les procédures étaient contradictoires, les responsabilités n'étaient pas nommées, et personne n'avait intérêt à ce que le système fonctionne. Automatiser dans cet état, c'était figer le désordre dans du code.",
        "action": [
            ("Décrire le processus réel", "Pas le processus officiel : celui que les agents exécutaient, avec ses contournements et ses délais."),
            ("Simplifier avant d'automatiser", "Supprimer les étapes qui n'apportaient ni contrôle ni service, avant d'écrire la moindre ligne."),
            ("Nommer les responsabilités", "Un propriétaire par étape, un seuil de décision, une trace de passage."),
            ("Former les décideurs", "Les chefs de département et les cabinets, pas seulement les opérateurs. Un système que la hiérarchie ne comprend pas est un système contourné."),
        ],
        "results": [("1", "procédure fiscale automatisée"), ("2", "cabinets formés"), ("1", "administration réorganisée")],
        "lesson": "Le numérique échoue quand il automatise un désordre. Il réussit quand il impose une procédure claire, des responsabilités nommées et une formation réelle des utilisateurs.",
        "quote": "On ne réforme pas une administration avec un logiciel. On la réforme avec des procédures, des responsabilités et des personnes formées — le logiciel vient après.",
        "disclaimer": "Mission conduite au début de la carrière du fondateur, avant la création de GoHUB.",
    },
]

RESOURCES = [
    {
        "slug": "localisation-financement-direct",
        "type": "article",
        "type_label": "Article",
        "title": "Localisation : ce que recevoir un financement direct change vraiment",
        "excerpt": "Le discours est connu. La conséquence pratique l'est moins : recevoir directement des fonds, c'est reprendre à son compte ce qu'un siège international garantissait jusque-là.",
        "date": "18 novembre 2026",
        "date_iso": "2026-11-18",
        "read": "9 min",
        "author": "Gorgui Sène Diallo",
        "image": "community.webp",
        "featured": True,
        "body": [
            ("p", "La localisation est devenue un mot d'ordre. Les bailleurs bilatéraux et multilatéraux poussent à financer directement les acteurs nationaux, et les annonces se succèdent. Mais derrière le discours, il y a une opération très concrète que peu d'organisations mesurent avant de s'engager : reprendre à son compte l'ensemble des garanties qu'un siège international apportait jusque-là."),
            ("h2", "Ce que le siège faisait, et que personne ne voit"),
            ("p", "Quand une organisation est financée via un siège international, une partie du travail est invisible. Le siège tient la conformité, la consolidation comptable, les politiques d'achat, la protection des données, la trésorerie de transition, la négociation des contrats et la relation avec les autorités. L'organisation locale exécute, et rend compte au siège."),
            ("p", "Le jour où elle reçoit directement, elle hérite de tout cela. Pas progressivement : d'un coup, avec un premier financement qui arrive souvent avant que les fonctions ne soient staffées."),
            ("h2", "Les six capacités qui deviennent critiques"),
            ("ul", [
                "La gouvernance : un conseil qui décide réellement, des délégations de signature opposables, des comptes rendus.",
                "La conformité : politiques d'achat, de sauvegarde, anti-fraude, protection des données, appliquées et auditables.",
                "La comptabilité : un plan comptable conforme, une piste d'audit, des états financiers produits à temps.",
                "La trésorerie : de quoi payer les salaires et les fournisseurs pendant que le financement se met en place.",
                "La preuve : des indicateurs, une baseline, des rapports qui ne se contentent pas de raconter des activités.",
                "La relation bailleur : un interlocuteur, un calendrier, une capacité à dire non à un échéancier irréaliste.",
            ]),
            ("h2", "La localisation, c'est aussi un alignement"),
            ("p", "Recevoir directement un financement ne dispense pas de situer son action. La localisation, c'est aussi la localisation des ODD : traduire les cadres mondiaux et continentaux — les Objectifs de développement durable et l'Agenda 2063 de l'Union africaine — dans les priorités réelles de l'organisation."),
            ("p", "Cela se joue au niveau du conseil d'orientation. Un conseil qui valide un plan sans le rattacher à ces cadres peut financer des projets pertinents localement, mais illisibles pour les bailleurs, les ministères et les partenaires. L'alignement n'est pas un exercice de communication : c'est ce qui permet de négocier un portefeuille, pas seulement une subvention."),
            ("h2", "L'erreur la plus fréquente"),
            ("p", "L'erreur n'est pas de vouloir le financement direct. Elle est de le demander avant d'avoir testé sa capacité à l'absorber. Un bailleur qui finance une organisation non préparée ne finance pas seulement un projet : il finance un risque de conformité, et il le découvrira au premier audit."),
            ("p", "Nous avons conduit cette transformation de l'intérieur, en faisant passer une ONG américaine au statut d'ONG africaine, avec transfert de siège et enregistrement dans plusieurs pays. Ce que cela exige — des mois de négociation juridique, un conseil reconstitué, une trésorerie de transition, des délégations — ne s'apprend pas dans un manuel."),
            ("callout", ("Le test des trois questions", "Si le financement arrivait demain, pourriez-vous signer le contrat, payer les premiers salaires et produire le premier rapport sans appeler personne ? Si la réponse est non, la priorité n'est pas le financement : c'est la capacité.")),
            ("h2", "Par où commencer"),
            ("p", "Par une lecture honnête de la maturité, pas par un dossier de candidature. Six dimensions, vingt-quatre critères, une note de 1 à 5, et une preuve exigée pour chaque note. C'est ce que nous faisons avec la grille Localisation Ready. Le résultat n'est pas un verdict : c'est un plan de mise à niveau chiffré, sur six à douze mois."),
            ("p", "La localisation n'est pas une promotion. C'est une reprise de responsabilité. Les organisations qui réussissent sont celles qui l'ont préparée comme une opération — avec un calendrier, un budget et des responsables — et non comme une candidature."),
        ],
    },
    {
        "slug": "manuel-procedures-inefficace",
        "type": "article",
        "type_label": "Article",
        "title": "Pourquoi votre manuel de procédures n'est pas appliqué",
        "excerpt": "Le problème n'est presque jamais le manuel. C'est l'ordre dans lequel il a été écrit, et le fait que personne n'a testé la procédure sur un cas réel.",
        "date": "7 octobre 2026",
        "date_iso": "2026-10-07",
        "read": "6 min",
        "author": "Gorgui Sène Diallo",
        "image": "women_group.webp",
        "featured": False,
        "body": [
            ("p", "Presque toutes les organisations que nous rencontrons ont un manuel de procédures. Presque aucune ne l'applique. Le classeur est sur une étagère, parfois dans une armoire fermée, et les équipes continuent de faire comme avant. Ce n'est pas un problème de discipline : c'est un problème de conception."),
            ("h2", "Le manuel commence par les procédures"),
            ("p", "C'est l'erreur fondatrice. On ouvre un document, on liste les procédures connues, on les rédige une par une, et on obtient soixante pages que personne n'a jamais déroulées. Une procédure n'est pas une description : c'est une suite de gestes testée sur un cas réel, avec un responsable, un contrôle et une preuve de passage."),
            ("p", "Nous commençons par la carte. Six à dix processus, leurs acteurs, leurs points de rupture. Puis nous descendons d'un niveau seulement quand le client est prêt à l'utiliser. Une organisation de quarante personnes n'a pas besoin de soixante procédures : elle a besoin de douze processus clairs et de quatre contrôles réellement exercés."),
            ("h2", "Trois signes qu'un manuel ne tiendra pas"),
            ("ul", [
                "Il a été écrit sans les personnes qui exécutent, ou contre elles.",
                "Il décrit le processus officiel, pas le processus réel.",
                "Il n'a jamais été testé sur un achat, une paie ou un rapport bailleur.",
            ]),
            ("h2", "Le test du troisième cycle"),
            ("p", "Le seul test qui compte n'est pas la livraison du classeur. C'est le troisième cycle exécuté sans dérogation. Le premier cycle apprend, le deuxième corrige, le troisième prouve. Si une dérogation est encore nécessaire au troisième cycle, la procédure n'est pas prête — ou l'organisation ne l'est pas."),
            ("callout", ("La règle du juste nécessaire", "Une organisation de douze personnes a besoin de six règles tenues et de deux contrôles opérants. Le manuel vient après la pratique, pour la fixer — jamais avant, pour la remplacer.")),
            ("h2", "Ce que cela change"),
            ("p", "Un manuel appliqué réduit les délais, sécurise les audits et permet de déléguer. Un manuel non appliqué coûte plus cher qu'une absence de manuel : il donne l'illusion du contrôle, et il expose l'organisation au premier audit venu."),
            ("p", "La bonne question n'est pas « avons-nous un manuel ? ». C'est « quelle procédure a été exécutée trois fois sans dérogation, et qui peut le prouver ? »."),
        ],
    },
    {
        "slug": "tableau-de-bord-inutile",
        "type": "article",
        "type_label": "Article",
        "title": "Le tableau de bord qui ne sert à rien",
        "excerpt": "Un tableau de bord qui ne provoque aucune réunion est un décor. Douze indicateurs suffisent — à condition qu'ils déclenchent une décision.",
        "date": "16 septembre 2026",
        "date_iso": "2026-09-16",
        "read": "5 min",
        "author": "Gorgui Sène Diallo",
        "image": "mhealth.webp",
        "featured": False,
        "body": [
            ("p", "Nous avons vu des tableaux de bord magnifiques : couleurs, jauges, graphiques animés. Nous avons plus rarement vu une réunion au cours de laquelle un tableau de bord a changé une décision. Le problème n'est pas l'outil. C'est ce qu'on lui demande."),
            ("h2", "Un indicateur sans seuil n'est pas un indicateur"),
            ("p", "Un chiffre sans seuil d'alerte est une information, pas un instrument de pilotage. « Taux d'exécution budgétaire : 62 % » ne dit rien si l'on ne sait pas ce qui est normal, ce qui est grave, et qui doit agir. Un indicateur de pilotage a trois propriétés : une définition stable, un seuil, et un propriétaire."),
            ("h2", "La règle des douze"),
            ("p", "Douze indicateurs au maximum, répartis en quatre familles : finance, programme, organisation, risque. Trois rythmes : mensuel pour la trésorerie et l'exécution, trimestriel pour les résultats, annuel pour la stratégie. Au-delà de douze, on ne pilote plus : on contemple."),
            ("ul", [
                "Un indicateur que personne ne peut expliquer en une phrase est un indicateur à retirer.",
                "Un indicateur qui n'a jamais déclenché de réunion est un indicateur à retirer.",
                "Un indicateur dont la source n'est pas fiable est un indicateur à remplacer, pas à commenter.",
            ]),
            ("h2", "Le rituel avant l'outil"),
            ("p", "Avant de choisir un logiciel, décidez de la réunion. Qui est autour de la table, à quelle fréquence, pour décider quoi, et avec quelle conséquence si l'indicateur est rouge ? Un tableau de bord sans rituel meurt en trois mois. Un rituel avec un tableau de bord simple survit dix ans."),
            ("callout", ("Le test du lundi", "Ouvrez votre tableau de bord. Si aucune ligne ne vous conduit à appeler quelqu'un ou à annuler quelque chose cette semaine, il ne pilote pas votre organisation.")),
        ],
    },
    {
        "slug": "guide-localisation-ready",
        "type": "guide",
        "type_label": "Guide",
        "title": "Les 24 critères de la grille Localisation Ready",
        "excerpt": "Six dimensions, vingt-quatre critères, trois seuils. La grille complète pour savoir si votre organisation peut recevoir et gérer directement un financement international.",
        "date": "4 novembre 2026",
        "date_iso": "2026-11-04",
        "read": "24 pages",
        "author": "GoHUB",
        "image": "rice_casamance.webp",
        "featured": False,
        "body": [
            ("p", "Cette grille évalue la capacité d'une organisation à recevoir et gérer directement un financement international. Elle ne juge pas la qualité du programme : elle juge la capacité à le porter, à le prouver et à en rendre compte."),
            ("p", "Chaque critère est noté de 1 à 5, avec une définition opposable. Une note sans preuve n'est pas une note : c'est une opinion. Le résultat global est pondéré par dimension, et se lit en trois seuils : fragile (moins de 2), en transition (2 à 3,5), finançable (plus de 3,5)."),
            ("h2", "Les six dimensions"),
            ("table", {
                "headers": ["Dimension", "Ce que l'on examine", "Poids"],
                "rows": [
                    ["Gouvernance", "Statuts, conseil, délégations, conflits d'intérêts, comptes rendus", "20 %"],
                    ["Conformité", "Achats, sauvegarde, anti-fraude, données personnelles, audit", "20 %"],
                    ["Gestion financière", "Comptabilité, budget, trésorerie, piste d'audit, états financiers", "20 %"],
                    ["Programme & preuve", "Cadre logique, indicateurs, baseline, rapports, évaluation", "20 %"],
                    ["Ressources humaines", "Organigramme, fiches de poste, paie, évaluation, succession", "10 %"],
                    ["Systèmes & continuité", "Outils, sauvegardes, procédures de crise, données", "10 %"],
                ],
            }),
            ("h2", "Quatre exemples de critères"),
            ("p", "Politique d'achats : 1 si elle n'existe pas ; 3 si elle existe mais n'est pas appliquée ; 5 si elle est appliquée et auditée sur un échantillon. Trésorerie : 1 si moins d'un mois de charges est disponible ; 3 si un à trois mois ; 5 si plus de trois mois, avec un plan de trésorerie à 12 mois. Conseil d'administration : 1 s'il ne s'est pas réuni depuis un an ; 3 s'il se réunit mais ne décide pas ; 5 s'il décide, avec des comptes rendus et un suivi des décisions. Rapports bailleurs : 1 si aucun rapport n'a été déposé à temps ; 3 si les rapports sont déposés mais corrigés ; 5 si les rapports sont déposés à temps et utilisés pour piloter."),
            ("h2", "Comment utiliser la grille"),
            ("p", "La grille se remplit en une journée, avec le dirigeant, le responsable financier et un administrateur. Elle ne se délègue pas à un consultant seul : les notes doivent être débattues, parce que le désaccord est une information. Le résultat produit un plan de mise à niveau chiffré, sur six à douze mois, avec trois priorités maximum."),
            ("callout", ("Ce que la grille ne dit pas", "Elle ne dit pas si le programme est pertinent, ni si l'organisation mérite le financement. Elle dit si elle peut le recevoir sans se mettre en danger. C'est une condition d'entrée, pas une assurance de résultat.")),
            ("p", "La version complète, avec les vingt-quatre critères et les définitions opposables, est disponible sur demande. Elle est utilisée en diagnostic, en auto-évaluation et en préparation de due diligence."),
        ],
    },
    {
        "slug": "outil-canevas-boussole-90",
        "type": "outil",
        "type_label": "Outil",
        "title": "Le canevas Boussole 90, en une page",
        "excerpt": "Un canevas pour sortir d'une réunion avec trois priorités, un plan de trois mois et cinq indicateurs. Utilisable sans consultant.",
        "date": "21 octobre 2026",
        "date_iso": "2026-10-21",
        "read": "2 pages",
        "author": "GoHUB",
        "image": "hero_field.webp",
        "featured": False,
        "body": [
            ("p", "Ce canevas tient sur une page. Il ne remplace pas un diagnostic, mais il force les décisions que la plupart des ateliers évitent : choisir trois priorités, nommer un responsable, fixer une échéance, et accepter de ne pas tout faire."),
            ("h2", "Les cinq blocs"),
            ("ul", [
                "Le problème, en une phrase. Pas le contexte : le problème. Ce qui, aujourd'hui, empêche l'organisation d'avancer.",
                "Les trois priorités. Trois maximum, classées. Si tout est prioritaire, rien ne l'est.",
                "Le plan trois mois. Pour chaque priorité : une action, un responsable, une date, un budget.",
                "Les cinq indicateurs. Un par priorité, plus deux indicateurs de santé organisationnelle.",
                "Les renoncements. Ce que l'on décide explicitement de ne pas faire pendant trois mois.",
            ]),
            ("h2", "Trois règles d'usage"),
            ("p", "Première règle : le canevas se remplit avec le dirigeant, pas pour lui. Deuxième règle : chaque priorité doit tenir dans une phrase que l'on peut dire à voix haute. Troisième règle : le canevas est daté et signé. Un canevas non daté est un brouillon."),
            ("callout", ("Le test", "À la fin de l'atelier, demandez à chaque participant de citer les trois priorités sans regarder la page. Si le groupe ne les cite pas à l'identique, l'arbitrage n'a pas eu lieu.")),
        ],
    },
    {
        "slug": "publication-mhealth-sante-maternelle",
        "type": "publication",
        "type_label": "Publication",
        "title": "Une intervention mHealth pour la santé maternelle au Sénégal",
        "excerpt": "Ce que la publication dit, ce qu'elle ne dit pas, et pourquoi la documentation est la condition de la généralisation.",
        "date": "2019 — synthèse 2026",
        "date_iso": "2019-01-01",
        "link": "https://pubmed.ncbi.nlm.nih.gov/31511028/",
        "read": "6 min",
        "author": "Gorgui Sène Diallo et al.",
        "image": "mhealth.webp",
        "featured": False,
        "body": [
            ("p", "Cette publication, signée Margaret E. MacDonald et Gorgui Sène Diallo (2019, PubMed 31511028), rend compte d'une intervention de santé mobile (mHealth) destinée à améliorer la santé maternelle au Sénégal. Elle a été conduite dans le cadre d'un programme multi-bailleurs, avec une équipe pluridisciplinaire, et indexée dans la littérature scientifique."),
            ("h2", "Ce que l'étude montre"),
            ("p", "L'intervention a permis d'améliorer la remontée d'informations entre les agents de santé communautaire et les structures de santé, et d'identifier plus tôt les situations à risque. Les résultats portent sur des indicateurs de processus et de résultat intermédiaire, pas sur la mortalité maternelle elle-même."),
            ("h2", "Ce qu'elle ne montre pas"),
            ("p", "Elle ne démontre pas qu'un outil numérique, à lui seul, améliore la santé. Elle montre qu'un dispositif — outil, formation, supervision, rituel de revue — produit des effets mesurables. C'est une nuance importante : la technologie n'est jamais le dispositif."),
            ("h2", "Pourquoi nous la citons"),
            ("p", "Parce qu'elle illustre notre conviction sur la preuve : une intervention qui n'est pas documentée ne peut pas être généralisée. La publication n'est pas un trophée académique ; c'est un instrument de transfert."),
            ("callout", ("À retenir", "Un projet pilote réussi ne prouve pas qu'il peut passer à l'échelle. Ce qui le prouve, c'est un dispositif documenté, mesuré et transférable à une équipe qui n'a pas participé à sa conception.")),
        ],
    },
]


TRUSTED = [
    {
        "name": "Teranga-G-Jeunes Sénégal",
        "desc": "Séjour de rupture et accompagnement des jeunes et adolescents — France · Sénégal",
        "mark": "TGJ",
    },
    {
        "name": "Fondation Thierno Ahmad Barro",
        "desc": "Fondation sénégalaise d'utilité publique",
        "mark": "FTAB",
    },
    {
        "name": "AKTION FUND",
        "desc": "Levée de fonds pour les ONG et associations — France",
        "mark": "AF",
    },
    {
        "name": "Fédération de Production dans les Ndiayes",
        "desc": "Agriculture et élevage — Sénégal",
        "mark": "FPN",
    },
]
