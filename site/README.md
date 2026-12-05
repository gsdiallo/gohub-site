# Site GoHUB — notice d'utilisation

Site institutionnel statique du cabinet GoHUB (Dakar, Sénégal).
Version 4.4 — GoHUB.

---

## 1. Aperçu local

Depuis ce dossier :

```bash
python -m http.server 8099
```

Puis ouvrir <http://127.0.0.1:8099/>.

Le site fonctionne aussi en ouvrant `index.html`, mais un serveur local est préférable pour les polices, les liens et les tests de formulaire.

## 2. Structure

```text
site/
├── index.html
├── a-propos/            Le cabinet, le fondateur, la déontologie
├── services/            Le hub et les 9 fiches services
├── secteurs/            Le hub et les 8 secteurs
├── realisations/        Le hub et les 4 études de cas
├── ressources/          6 articles, guides, outils et publications
├── methodologie.html
├── contact.html
├── diagnostic-flash.html
├── medias.html
├── mentions-legales.html
├── politique-confidentialite.html
├── 404.html
├── sitemap.xml
├── robots.txt
└── assets/
    ├── css/styles.css
    ├── js/main.js
    ├── fonts/            Fraunces + Inter, WOFF2 auto-hébergés
    ├── img/              logo, favicon, photos, image Open Graph
    └── video/            extrait Beyond2020 (90 s) et affiche
```

**49 pages HTML** (47 pages de contenu, les pages légales et la 404).

## 3. Modifier le site

Le HTML est généré. Ne pas éditer les fichiers HTML à la main : les modifications seraient écrasées au prochain build.

- Source des pages : `../_site-source/pages_core.py` et `../_site-source/pages_more.py`
- Contenus : `../_site-source/content.py` et `content2.py`
- Composants, en-tête, pied de page : `../_site-source/site_lib.py`
- Design system : `assets/css/styles.css`
- Interactions : `assets/js/main.js`

Regénérer :

```bash
cd ../_site-source
python build.py
```

## 4. Mise en ligne

### Option A — Netlify / Vercel (recommandé)

1. Créer un dépôt Git avec le contenu de `site/`.
2. Connecter le dépôt à Netlify ou Vercel.
3. Build command : aucune. Publish directory : `/`.
4. Configurer le domaine `gohub.com` et le certificat HTTPS.
5. Activer les formulaires (Netlify Forms) ou brancher Formspree/Brevo.

### Option B — OVHcloud ou hébergement mutualisé

1. Téléverser le contenu de `site/` à la racine du domaine en FTP.
2. Vérifier que `index.html` est bien la page par défaut.
3. Activer HTTPS et forcer la redirection HTTP → HTTPS.
4. Mettre en place une sauvegarde mensuelle.

### Après la mise en ligne

- Soumettre `sitemap.xml` à Google Search Console et Bing Webmaster.
- Vérifier `robots.txt`.
- Tester le formulaire de contact de bout en bout.
- Configurer une adresse `contact@gohub.com`.
- Activer un outil de mesure (Plausible ou Matomo) et le consentement.
- Déclarer les traitements auprès de la Commission de protection des données personnelles.

## 5. À compléter avant mise en ligne

| Élément | Où |
|---|---|
| Adresse, téléphones et email | Renseignés dans `content.py` (constante `BRAND`) |
| Deuxième ligne téléphonique | Renseignée dans `BRAND["phone2"]` |
| RCCM, NINEA | `mentions-legales.html` |
| Hébergeur | `mentions-legales.html` |
| Référence de déclaration CDP | `politique-confidentialite.html` |
| Lien LinkedIn | `site_lib.py` |
| Photos définitives | `assets/img/photos/` |
| Témoignages nominatifs | `content2.py` (`VERBATIMS`) |
| Analytics et bandeau de consentement | `assets/js/main.js`, `site_lib.py` |

Le formulaire est un prototype visuel : il valide les champs et affiche un message de succès, mais n'envoie pas encore d'email. Brancher Netlify Forms, Formspree ou un endpoint interne avant la mise en ligne.

## 6. Performance et accessibilité

- Aucun framework, aucune dépendance JavaScript.
- Polices auto-hébergées, préchargées.
- Images en **WebP** (qualité 76 à 80, max 1600 px), chargement différé sous la ligne de flottaison ; gain mesuré de **37 %** sur le poids des images entre les pages (47,3 Mo → 29,7 Mo cumulés, de 32 % à 46 % par page).
- Vidéo en `preload="metadata"` : les 8,4 Mo ne sont téléchargés qu'à la lecture.
- Contenu visible sans JavaScript.
- `prefers-reduced-motion` respecté.
- Contrastes conformes AA, navigation clavier, lien d'évitement.
- Cibles : LCP < 2,0 s, CLS < 0,1, Lighthouse mobile > 90.

## 7. Licences

- Code : propriété de GoHUB.
- Textes : propriété de GoHUB.
- Photographies : Unsplash License et CC0. Crédits dans `assets/img/photos/credits.json` et dans les mentions légales.
- Polices : Fraunces et Inter, SIL Open Font License.

## 8. Support

Pour toute question technique : conserver ce dossier, le dossier `_site-source/` et les livrables (`../livrables/`). Le cahier des charges décrit l'architecture, les composants et les règles de contenu.


## 9. Identité 2026

Le logo reprend la planche d'identité fournie : Afrique en trame, barres de croissance, flèche cuivre, mot-symbole « GoHUB » en Georgia, ligne « Conseil en stratégie d'organisation » en Arial. Les fichiers sont dans `assets/img/` :

- `logo.png` / `logo-light.png` : version complète avec la ligne de métier.
- `logo-compact.png` / `logo-compact-light.png` : version d'en-tête et de pied de page.
- `favicon-32.png`, `favicon-180.png`, `app-icon.png`.

Palette : slate `#0F172A`, navy `#1E3A5F`, bleu `#2F5D8A`, cuivre `#C18652`, vert profond `#1F4A3A`, fonds `#F6F9FC` / `#EAF2FA`.

Le site public ne publie **aucun montant, prix ou chiffre de performance**. La preuve passe par le bandeau « Ils nous ont fait confiance », les cas documentés et les méthodes. Les chiffres internes du cabinet restent dans le cahier des charges confidentiel.


## 10. Recherche & médias

La page `medias.html` réunit :

- un extrait de 90 secondes du panel **Beyond2020** (CanWaCH, 2018), où GoHUB présente le travail numérique mené au Sénégal ;
- la publication **MacDonald M. E., Diallo G. S. (2019)**, PubMed 31511028, avec lien direct ;
- une synthèse de ce que la recherche démontre sur l'adoption du numérique.

L'extrait est dans `assets/video/beyond2020-teaser.mp4` (8,6 Mo, 720p), avec les sous-titres français dans `assets/video/beyond2020-fr.vtt` (activés par défaut). La version complète (une heure, 435 Mo) n'est pas embarquée : elle est disponible sur demande ou à héberger sur YouTube/Vimeo. Remplacer le teaser par un lien d'hébergement si nécessaire.


## 11. Identité visuelle 2026

Le site applique le pack **GoHUB Charte Graphique v2.1** :

- `logo-2026.png` / `logo-2026-light.png` : déclinaison horizontale compacte pour le header et le footer, composée à partir du symbole et du logotype officiels ;
- `logo-full-dark-2026.png` : logo complet vertical, utilisé en signature sur la page Fondateur ;
- `app-icon.png`, `favicon-32.png`, `favicon-180.png` : icônes application et favicon ;
- `og-gsd-hub.jpg` : image de partage régénérée avec le nouveau logo.

Le pack ne contient pas de version horizontale compacte ni de `logo_mark_dark.png` : la déclinaison horizontale et le symbole sombre ont été dérivés des fichiers officiels, sans modifier les couleurs. La palette du site (Slate Blue & Cuivre) correspond déjà à la charte.


## 12. Photo du hero

Le hero utilise `assets/img/photos/hero_meeting.jpg` (PICHA Stock / Pexels, licence Pexels), créditée dans `assets/img/photos/credits.json`. Cadrage : sujet à droite, zone sombre à gauche pour le texte.


## 13. Photo du hero (version 3.6)

`hero_two_men.jpg` : photo fournie par le client, floutée à 7 px. Source et licence à confirmer avant mise en ligne publique. L'image mixte Pexels reste disponible (`hero_team.jpg`) comme solution de repli.


## 14. Page Équipe

`a-propos/equipe.html` présente Gorgui Sène Diallo (PDG & Fondateur), Awa Souleye, Papa Alassane Ndiaye et Ndeye Seynabou Diallo. Les portraits sont fournis par l'équipe, en liste large avec des cercles de 240 px ; une séance photo professionnelle est recommandée pour homogénéiser les styles.


## 15. Révision 4.3 — marque GoHUB

Le site portait encore « GSD HUB » dans ses textes alors que les visuels, la charte et l'application étaient déjà passés à **GoHUB**. La révision 4.3 aligne l'ensemble :

- 97 remplacements dans les sources (`content.py`, `content2.py`, `site_lib.py`, `pages_core.py`, `pages_home.py`, `pages_more.py`, `build.py`) : « GSD HUB » et « GSD-HUB » deviennent « GoHUB » ;
- le nom de marque (`BRAND["name"]`), les titres de pages, le manifeste, le pied de page, les données structurées et les 49 pages régénérées suivent ;
- l'image de partage passe de `og-gsd-hub.jpg` à `og-gohub.jpg` (nouvelle carte GoHUB, 63 Ko au lieu de 112 Ko) ;
- **inchangés volontairement** : le domaine `www.gsd-hub.com`, l'adresse `gsdiallo@gsd-hub.com`, l'identifiant LinkedIn `company/gsd-hub` et les noms des livrables `.docx` (`md2docx.py`).

Contrôle après build : 631 occurrences de « GoHUB », **0 occurrence de « GSD »** dans le HTML publié, **0 lien cassé**, 49 pages.

Le domaine, l'adresse e-mail et l'identifiant LinkedIn ont depuis été basculés vers `gohub` (voir la révision 4.4).


## 16. Révision 4.4 — domaine gohub.com et performance

**Domaine** : `BASE_URL`, l'adresse e-mail (`gsdiallo@gohub.com`), le lien LinkedIn (`company/gohub`), le texte des mentions légales, le `sitemap.xml`, `robots.txt` et les URL canoniques passent de `gsd-hub.com` à **`gohub.com`**. L'adresse e-mail garde sa partie locale (`gsdiallo`).

**Performance** : les 18 photos du site et les 4 portraits de l'équipe sont convertis en **WebP** ; le portrait du fondateur est désormais généré directement en WebP par le build. Les JPEG d'origine sont conservés dans `../Archive/photos_avant_optimisation/`.

| Mesure | Avant | Après |
|---|---|---|
| Images cumulées sur les 48 pages | 47,3 Mo | **29,7 Mo** (−37 %) |
| Page d'accueil (images) | 1 780 Ko | **1 175 Ko** (−34 %) |
| Hub secteurs | 1 950 Ko | **1 246 Ko** (−36 %) |
| Hub ressources | 1 600 Ko | **869 Ko** (−46 %) |

Contrôle après build : 49 pages, **0 lien cassé**, **0 actif manquant**, aucune référence `.jpg` restante hors `beyond2020-poster.jpg`.

**À trancher** : la vidéo `beyond2020-teaser.mp4` pèse 8,4 Mo et aucun encodeur vidéo n'est disponible sur la machine ; elle reste en `preload="metadata"`. Un réencodage à 2-3 Mo est possible si un outil vidéo est installé.
