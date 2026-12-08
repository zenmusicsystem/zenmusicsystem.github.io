#!/usr/bin/env python3
"""Vérification automatique du site ZEN MUSIC SYSTEM.

Contrôle que tous les fichiers cités dans index.html, site.webmanifest et
sitemap.xml existent bien dans le dépôt. Ce test aurait détecté l'erreur
d'icône PWA manquante (logo-zms-192.png) avant les visiteurs.

Utilisation : python tests/verifier_fichiers.py
Code de sortie : 0 = tout va bien, 1 = problème trouvé.
"""

import json
import os
import re
import sys
import xml.dom.minidom

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
problemes = []


def chemin_ok(chemin):
    """Un chemin cité existe-t-il dans le dépôt ?"""
    return os.path.exists(os.path.join(RACINE, chemin))


# 1) Fichiers cités dans index.html (src= et href= locaux)
with open(os.path.join(RACINE, "index.html"), encoding="utf-8") as f:
    html = f.read()

cites = re.findall(r'(?:src|href)="([^"]+)"', html)
locaux = [c for c in cites if not c.startswith(("http", "#", "mailto", "data:"))]
for chemin in sorted(set(locaux)):
    if not chemin_ok(chemin):
        problemes.append(f"index.html cite un fichier inexistant : {chemin}")

# 2) Icônes du manifeste site.webmanifest
with open(os.path.join(RACINE, "images", "site.webmanifest"), encoding="utf-8") as f:
    manifeste = json.load(f)

for icone in manifeste.get("icons", []):
    if not chemin_ok(icone["src"]):
        problemes.append(f"site.webmanifest cite une icône inexistante : {icone['src']}")

# 3) Sitemap : XML valide + images citées existantes
try:
    xml.dom.minidom.parse(os.path.join(RACINE, "sitemap.xml"))
except Exception as e:
    problemes.append(f"sitemap.xml n'est pas un XML valide : {e}")
else:
    with open(os.path.join(RACINE, "sitemap.xml"), encoding="utf-8") as f:
        sitemap = f.read()
    for url in re.findall(r"<image:loc>https://zenmusicsystem\.github\.io/([^<]+)</image:loc>", sitemap):
        if not chemin_ok(url):
            problemes.append(f"sitemap.xml cite une image inexistante : {url}")

# 4) Vérifications de base du manifeste
for cle in ("name", "short_name", "start_url", "icons"):
    if cle not in manifeste:
        problemes.append(f"site.webmanifest : le champ « {cle} » manque")

# Résultat
if problemes:
    print(f"❌ {len(problemes)} problème(s) trouvé(s) :")
    for p in problemes:
        print("  -", p)
    sys.exit(1)

print("✅ Tout est en ordre : tous les fichiers cités existent.")
