# Marrakea — site web Flask

Page d'accueil de Marrakea, conciergerie de location courte durée à Marrakech, développée avec Flask selon l'architecture MVC.
Projet réalisé pour le titre professionnel Développeur web et web mobile, bloc 1.

**Démo statique en ligne : https://dimitriboustani.github.io/marrakea-site/**

Le site officiel, [marrakeahome.com](https://www.marrakeahome.com), a été créé avec Wix. Ce dépôt en est la version codée, à partir d'une maquette Figma. La démo demande aux moteurs de recherche de ne pas l'indexer, pour ne pas concurrencer le site officiel.

## Démarche

1. Zoning, wireframe et maquette finale dans Figma : [fichier Figma](https://www.figma.com/design/CjYPcRB3tCGEfZUfYgAoaC)
2. Diagramme UML de cas d'utilisation
3. Application Flask en MVC, front-end en HTML, CSS et JavaScript natif
4. Tests avec pytest, contrôles automatiques avant chaque commit (Black, Flake8)

## Architecture MVC

```
app.py                     point d'entrée : crée l'application, en-têtes de sécurité
models/                    MODÈLE : données et règles métier, sans dépendance à Flask
  contact.py               demande de contact et règles de validation
  content.py               contenus de la page (offres, chiffres, FAQ)
  visit_counter.py         compteur anonyme de pages vues
  webhook.py               envoi des demandes valides vers un webhook Make
controllers/               CONTRÔLEUR : reçoit la requête, appelle le modèle, choisit la vue
  main_controller.py       routes /, /mentions-legales/, /contact, /newsletter, /api/visit, page 404
templates/                 VUE : gabarits Jinja
  base.html, index.html, legal.html, 404.html, partials/
static/                    CSS, JavaScript, photos, police
tests/                     tests unitaires, fonctionnels et de sécurité
freeze.py                  export statique pour la démo GitHub Pages
Procfile                   commande de démarrage chez un hébergeur (gunicorn)
```

## Installation

```
git clone https://github.com/DimitriBoustani/marrakea-site.git
cd marrakea-site
python -m venv .venv
.venv\Scripts\activate          # Windows (source .venv/bin/activate sous macOS et Linux)
pip install -r requirements-dev.txt
pre-commit install
python app.py                   # http://127.0.0.1:5000
```

## Tests et qualité

```
python -m pytest        # 36 tests
black --check .
flake8 .
mypy app.py models controllers
```

Le fichier `.pre-commit-config.yaml` lance Black, Flake8, mypy et pytest avant chaque commit : un commit qui casse un test est refusé.

Conventions : code, commentaires et messages de commit en anglais, noms en `snake_case`, annotations de type sur toutes les fonctions Python.

## Fonctionnalités

| Fonctionnalité | Détail |
| --- | --- |
| Formulaire de contact | Validation en JavaScript puis de nouveau côté serveur, jeton CSRF, redirection après envoi |
| Newsletter | E-mail valide et consentement obligatoires |
| Bandeau cookies | Le script de mesure d'audience n'est chargé qu'après accord ; refuser est aussi simple qu'accepter |
| Menu mobile | Repliable sous 768 px, `aria-expanded`, fermeture avec Échap |
| Accordéon FAQ | Une question ouverte à la fois, boutons reliés aux panneaux par `aria-controls` |
| Carrousel des avis | Boutons, flèches du clavier, compteur, défilement en boucle |
| Lien actif et apparitions | `IntersectionObserver`, animations coupées avec `prefers-reduced-motion` |

## Sécurité et RGPD

- En-têtes HTTP : Content-Security-Policy (ressources du site uniquement), `X-Frame-Options`, `X-Content-Type-Options`, `Referrer-Policy`
- Jeton CSRF sur les deux formulaires, cookie de session `HttpOnly` et `SameSite=Lax`
- Validation côté serveur de toutes les saisies, échappement automatique par Jinja (XSS)
- Aucun script en ligne, aucune ressource tierce : la police est hébergée avec le site
- Aucune donnée personnelle stockée : une demande valide est transmise au webhook Make s'il est configuré, sinon elle n'est pas conservée
- Consentement : case newsletter non cochée par défaut, mesure d'audience anonyme et sans cookie, chargée seulement après accord

## Configuration

Variables d'environnement, toutes facultatives :

| Variable | Rôle |
| --- | --- |
| `SECRET_KEY` | Clé de signature de la session (générée au démarrage si absente) |
| `MAKE_WEBHOOK_URL` | Webhook Make qui reçoit les demandes de contact valides |
| `TALLY_FORM_URL` | Formulaire Tally proposé en complément du formulaire de contact |

## Déploiement

L'application est prête pour un hébergeur Python (Render, Railway…) :

1. `requirements.txt` liste les dépendances de production (Flask, gunicorn).
2. `Procfile` donne la commande de démarrage : `gunicorn app:app`.
3. Chez l'hébergeur : relier le dépôt GitHub, puis définir les variables d'environnement (`SECRET_KEY`, et si besoin `MAKE_WEBHOOK_URL`, `TALLY_FORM_URL`).
4. L'hébergeur fournit l'adresse en HTTPS. Le mode debug reste désactivé en production.

## Démo statique

GitHub Pages ne peut pas exécuter Flask. `python freeze.py` exporte la page dans `build/` ; cet export est publié sur la branche `gh-pages`. Dans la démo, les formulaires sont validés en JavaScript et n'envoient rien.

## Qualité mesurée

Audit Lighthouse du 20 décembre 2026, en local : performance 99 (mobile) et 100 (ordinateur), accessibilité 100, bonnes pratiques 100. Le score SEO est volontairement bas, la page portant `noindex`.

## Contenus et crédits

Les textes et les photos viennent du site officiel. Les réponses de la FAQ sont reformulées, et le second écran du carrousel est un cas type présenté comme une illustration, pas un témoignage.
Police Rubik, The Rubik Project Authors, licence SIL Open Font License 1.1.
