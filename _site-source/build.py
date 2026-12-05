# -*- coding: utf-8 -*-
"""Orchestrateur de génération du site GoHUB."""

import os
import shutil
from datetime import date

from content import SERVICES, SECTORS
from content2 import CASES, RESOURCES
from site_lib import BASE_URL, ROOT, SITE

import pages_core as pc
import pages_more as pm
import pages_home as ph


def copy_assets():
    src = os.path.join(ROOT, "asset-photo", "WhatsApp Image 2026-11-27 at 21.05.10.jpeg")
    dst = os.path.join(SITE, "assets", "img", "founder.webp")
    if os.path.exists(src):
        from PIL import Image, ImageEnhance
        im = Image.open(src).convert("RGB")
        # Médaillon entier, recadré juste à l'intérieur de l'anneau noir
        box = (38, 60, 780, 802)
        im = im.crop(box).resize((900, 900), Image.LANCZOS)
        im = ImageEnhance.Sharpness(im).enhance(1.08)
        im.save(dst, "WEBP", quality=86, method=6)
        print("founder.webp", os.path.getsize(dst))


def make_og():
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
    src = os.path.join(SITE, "assets", "img", "photos", "hero_meeting.webp")
    im = Image.open(src).convert("RGB")
    # ratio 1200x630
    target = (1200, 630)
    ratio = max(target[0] / im.width, target[1] / im.height)
    im = im.resize((int(im.width * ratio) + 1, int(im.height * ratio) + 1), Image.LANCZOS)
    left = (im.width - target[0]) // 2
    top = (im.height - target[1]) // 2
    im = im.crop((left, top, left + target[0], top + target[1]))
    overlay = Image.new("RGBA", target, (15, 23, 42, 0))
    d = ImageDraw.Draw(overlay)
    for y in range(target[1]):
        alpha = int(80 + 175 * (y / target[1]) ** 1.2)
        d.line([(0, y), (target[0], y)], fill=(15, 23, 42, alpha))
    im = Image.alpha_composite(im.convert("RGBA"), overlay).convert("RGB")
    side = Image.new("RGBA", target, (0, 0, 0, 0))
    sd = ImageDraw.Draw(side)
    for x in range(target[0]):
        a = int(210 * max(0.0, (0.60 * target[0] - x) / (0.60 * target[0])))
        sd.line([(x, 0), (x, target[1])], fill=(15, 23, 42, a))
    im = Image.alpha_composite(im.convert("RGBA"), side).convert("RGB")
    d = ImageDraw.Draw(im)
    logo = Image.open(os.path.join(SITE, "assets", "img", "logo-compact-light.png")).convert("RGBA")
    lw = 330
    logo = logo.resize((lw, int(logo.height * lw / logo.width)), Image.LANCZOS)
    im.paste(logo, (54, 44), logo)
    try:
        f_display = ImageFont.truetype(r"C:\Windows\Fonts\georgia.ttf", 72)
        f_italic = ImageFont.truetype(r"C:\Windows\Fonts\georgiai.ttf", 38)
        f_small = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 22)
    except Exception:
        f_display = f_italic = f_small = ImageFont.load_default()
    d.text((56, 186), "De l'intention", font=f_display, fill=(246, 249, 252))
    d.text((56, 262), "à la preuve.", font=f_display, fill=(193, 134, 82))
    d.text((56, 380), "Gouvernance · Financement · Preuve", font=f_italic, fill=(246, 249, 252))
    d.text((56, 552), "Cabinet de conseil — Dakar, Sénégal", font=f_small, fill=(200, 214, 228))
    im.save(os.path.join(SITE, "assets", "img", "og-gohub.jpg"), quality=88, optimize=True)
    print("og ok")


def build_all():
    paths = []
    paths.append(ph.build_home())
    paths.append(pc.build_about())
    paths.append(pc.build_founder())
    paths.append(pc.build_team())
    paths.append(pc.build_deontology())
    paths.append(pc.build_services_index())
    for s in SERVICES:
        paths.append(pc.build_service(s))
    paths.append(pc.build_sectors_index())
    for s in SECTORS:
        paths.append(pc.build_sector(s))
    paths.append(pc.build_methodology())
    paths.append(pc.build_methods_hub())
    for m in pc.METHOD_PAGES:
        paths.append(pc.build_method(m))

    paths.append(pm.build_cases_index())
    for c in CASES:
        paths.append(pm.build_case(c))
    paths.append(pm.build_resources_index())
    for r in RESOURCES:
        paths.append(pm.build_resource(r))
    paths.append(pm.build_contact())
    paths.append(pm.build_diagnostic())
    paths.append(pm.build_medias())
    pm.build_legal()
    paths.append(pm.build_404())
    return paths


def write_sitemap():
    today = date.today().isoformat()
    entries = [("", "1.0", "weekly")]
    entries += [("a-propos/", "0.8", "monthly"), ("a-propos/fondateur.html", "0.7", "yearly"),
                ("a-propos/deontologie.html", "0.6", "yearly"), ("a-propos/equipe.html", "0.7", "yearly"), ("services/", "0.9", "monthly"),
                ("secteurs/", "0.8", "monthly"), ("methodologie.html", "0.8", "yearly"),
    ("methodes/", "0.7", "monthly"),
                ("realisations/", "0.8", "monthly"), ("ressources/", "0.7", "weekly"),
                ("contact.html", "0.7", "yearly"), ("diagnostic-flash.html", "0.9", "monthly"), ("medias.html", "0.6", "yearly")]
    entries += [(f"services/{s['slug']}.html", "0.8", "yearly") for s in SERVICES]
    entries += [(f"secteurs/{s['slug']}.html", "0.7", "yearly") for s in SECTORS]
    entries += [(f"methodes/{m['slug']}.html", "0.7", "yearly") for m in pc.METHOD_PAGES]
    entries += [(f"realisations/{c['slug']}.html", "0.6", "yearly") for c in CASES]
    entries += [(f"ressources/{r['slug']}.html", "0.6", "monthly") for r in RESOURCES]
    entries += [("mentions-legales.html", "0.2", "yearly"), ("politique-confidentialite.html", "0.2", "yearly")]

    rows = []
    for path, prio, freq in entries:
        loc = f"{BASE_URL}/{path}" if path else f"{BASE_URL}/"
        rows.append(f"  <url><loc>{loc}</loc><lastmod>{today}</lastmod><changefreq>{freq}</changefreq><priority>{prio}</priority></url>")
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(rows) + "\n</urlset>\n")
    with open(os.path.join(SITE, "sitemap.xml"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(xml)

    robots = f"""User-agent: *
Allow: /
Disallow: /404.html

Sitemap: {BASE_URL}/sitemap.xml
"""
    with open(os.path.join(SITE, "robots.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(robots)

    manifest = """{
  "name": "GoHUB — Conseil & transformation",
  "short_name": "GoHUB",
  "description": "Cabinet de conseil à Dakar : gouvernance, financement et preuve pour les organisations africaines.",
  "lang": "fr",
  "start_url": "/",
  "display": "standalone",
  "background_color": "#EAF2FA",
  "theme_color": "#0F172A",
  "icons": [
    { "src": "/assets/img/app-icon.png", "sizes": "512x512", "type": "image/png", "purpose": "any" },
    { "src": "/assets/img/favicon-180.png", "sizes": "180x180", "type": "image/png" }
  ]
}
"""
    with open(os.path.join(SITE, "site.webmanifest"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(manifest)


if __name__ == "__main__":
    copy_assets()
    make_og()
    paths = build_all()
    write_sitemap()
    print(f"{len(paths)} pages générées dans {SITE}")
