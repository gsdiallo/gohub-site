# Site GoHUB

Site institutionnel du cabinet **GoHUB** — conseil en stratégie, gouvernance et performance des organisations, à Dakar (Sénégal).

Adresse de prévisualisation : **https://gsdiallo.github.io/gohub-site/**
Domaine de destination : `www.gohub.com`

## Ce que contient ce dépôt

```text
site/                 Le site, prêt à être publié
  index.html          Accueil
  a-propos/           Le cabinet, le fondateur, l'équipe, la déontologie
  services/           Le hub et les 9 fiches services
  secteurs/           Le hub et les 8 secteurs d'intervention
  realisations/       Le hub et les 4 études de cas
  ressources/         Articles, guides, outils et publications
  methodes/           Les cinq méthodes (CAP 90, Localisation Ready, Preuve,
                      Cockpit, Dernier kilomètre)
  methodologie.html   La démarche
  contact.html        Contact et demande de diagnostic
  diagnostic-flash.html
  medias.html         Vidéo et prises de parole
  mentions-legales.html, politique-confidentialite.html
  404.html
  assets/             CSS, JavaScript, polices, images, vidéo
  sitemap.xml, robots.txt, site.webmanifest
```

49 pages HTML, entièrement statiques : aucun serveur, aucune base de données.

## Pour relire le site

1. Ouvrir `site/index.html` dans un navigateur, ou servir le dossier localement :

   ```bash
   cd site
   python -m http.server 8099
   ```

   puis <http://127.0.0.1:8099/>.

2. Parcours conseillé pour une relecture : accueil → `services/` → `secteurs/` → `realisations/` → `methodes/` → `a-propos/equipe.html` → `contact.html` → `mentions-legales.html`.

## Points sur lesquels un retour est utile

- **Clarté de l'offre** : comprend-on en dix secondes ce que fait le cabinet et pour qui ?
- **Crédibilité** : les réalisations et les méthodes suffisent-elles à convaincre un bailleur ou un directeur d'ONG ?
- **Parcours** : le chemin accueil → offre → preuve → contact est-il évident ?
- **Formulaires** : la demande de diagnostic (accueil et `contact.html`) est-elle simple à remplir ?
- **Contenus** : ton, longueur des pages, répétitions, jargon.
- **Mobile** : lisibilité sur téléphone.

## Technique

- Site statique généré, publié automatiquement par GitHub Pages à chaque mise à jour.
- Images en WebP, polices auto-hébergées, aucune dépendance externe.
- Contact : `gsdiallo@gohub.com` · +221 33 801 7178
