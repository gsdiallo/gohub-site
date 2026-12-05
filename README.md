# gohub-site — site institutionnel GoHUB

Site vitrine statique du cabinet **GoHUB** (Dakar, Sénégal) : 49 pages, générées par un script Python, publiées telles quelles.

## Contenu du dépôt

```text
site/            Le site publiable (HTML, CSS, JS, images, vidéo, sitemap)
_site-source/    Le générateur : contenus, composants, mise en page
.gitignore       Archives et documents de travail exclus
```

## Modifier et régénérer

Le HTML ne s'édite pas à la main : il est produit par `build.py`.

```bash
cd _site-source
python build.py     # nécessite Pillow (pip install pillow)
```

Le script réécrit `site/` (47 pages + pages fixes), régénère le portrait du fondateur en WebP, l'image de partage `og-gohub.jpg`, le sitemap et le robots.txt.

## Publier

Hébergement prévu : **OVHcloud** (FTP), une fois les pièces administratives disponibles. En attendant, le dépôt sert de sauvegarde versionnée et de source pour un déploiement Netlify/Vercel si besoin.

## Repères

- Domaine cible : `www.gohub.com`
- 49 pages HTML, 0 lien cassé
- Images en WebP (gain mesuré de 37 % sur le poids des pages)
- Police : Fraunces + Inter, auto-hébergées
- Documentation détaillée : `site/README.md`
