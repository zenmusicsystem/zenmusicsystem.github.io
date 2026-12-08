# ZEN MUSIC SYSTEM — site officiel

Site vitrine du projet musical **ZEN MUSIC SYSTEM** : musique convertie en 432 Hz, fréquences Solfeggio, battements binauraux, sons de la nature, audio 3D/8D et chansons françaises positives.

🌍 En ligne sur : https://zenmusicsystem.github.io/ (mise en ligne automatique via GitHub Pages).

## Contenu du dépôt

| Dossier / fichier | Rôle |
|---|---|
| `index.html` | La page unique du site (textes, styles, icônes **intégrés** : le fichier fonctionne même tout seul) |
| `images/` | Toutes les images (pochettes, logo, icônes) |
| `sitemap.xml` | Le plan du site pour Google |
| `robots.txt` | Instructions pour les robots de recherche |
| `site.webmanifest` | Réglages « application installable » |
| `favicon.ico` / `images/favicon-32.png` | Icônes d'onglet du navigateur |
| `tests/verifier_fichiers.py` | Le script de vérification automatique |
| `.github/workflows/verification.yml` | Le robot qui exécute les vérifications |

## Modifier le site

1. Éditez `index.html` (textes, couleurs, liens…).
2. Testez en ouvrant `index.html` dans un navigateur.
3. Poussez sur la branche `main` → mise en ligne automatique en ~1 minute.

## Les tailles d'images à respecter

| Image | Taille |
|---|---|
| Pochettes de playlist (`playlist-*.jpg`) | 400 × 400 |
| Miniatures (`playlist-*-mini.jpg`) | 96 × 96 |
| Logo (`logo-zms.png` / `logo-zms-512.png`) | 192 × 192 / 512 × 512 |
| Icônes (`favicon-32.png`, `apple-touch-icon.png`) | 32 × 32 / 180 × 180 |
| Image de partage (`og-image.jpg`) | 1200 × 630 |

## Vérifications automatiques

À chaque modification, GitHub vérifie automatiquement (onglet **Actions**) :
- que **tous les fichiers cités** dans `index.html` et le manifeste existent ;
- que les **liens externes** répondent correctement.

## Licence

Le code du site est sous licence **MIT** (voir `LICENSE`).
Les noms, logos, pochettes et contenus sonores ZEN MUSIC SYSTEM restent la propriété du projet (tous droits réservés).
