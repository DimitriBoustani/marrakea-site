# Marrakea — page d'accueil

Intégration front-end de la page d'accueil de Marrakea, conciergerie de location courte durée à Marrakech.
Projet réalisé pour le titre professionnel Développeur web et web mobile, bloc 1 (front-end).

**Démo en ligne : https://dimitriboustani.github.io/marrakea-site/**

Le site officiel, [marrakeahome.com](https://www.marrakeahome.com), a été créé avec Wix. Ce dépôt en est la version codée à la main, à partir d'une maquette Figma. La démo demande aux moteurs de recherche de ne pas l'indexer, pour ne pas concurrencer le site officiel.

## Démarche

1. Zoning, wireframe et maquette finale dans Figma : [fichier Figma](https://www.figma.com/design/CjYPcRB3tCGEfZUfYgAoaC)
2. Intégration statique en HTML et CSS, approche mobile first
3. Partie dynamique en JavaScript natif
4. Tests, validation du HTML et audit Lighthouse

## Structure du projet

```
index.html          page unique, neuf sections
404.html            page d'erreur servie par GitHub Pages
css/style.css       charte en variables CSS, mise en page Flexbox et Grid
js/init.js          signale au CSS que JavaScript est actif
js/main.js          menu, accordéon, carrousel, formulaires, lien actif, apparitions
assets/img/         photos au format WebP, en deux largeurs
assets/fonts/       police Rubik (fichier variable WOFF2)
assets/favicon.svg  icône du site
```

## Fonctionnalités

| Fonctionnalité | Détail |
| --- | --- |
| Menu mobile | Repliable sous 768 px, état exposé par `aria-expanded`, fermeture avec Échap |
| Lien actif | Le lien de la section affichée est souligné (`IntersectionObserver`) |
| Accordéon FAQ | Une question ouverte à la fois, boutons reliés aux panneaux par `aria-controls` |
| Carrousel des avis | Boutons précédent et suivant, flèches du clavier, compteur, défilement en boucle |
| Formulaire de contact | Validation champ par champ, messages d'erreur sous le champ, compteur de caractères |
| Newsletter | E-mail valide et consentement obligatoires |
| Apparition des sections | Animation au défilement, désactivée si l'utilisateur réduit les animations |

## Responsive

Trois paliers : mobile (base), tablette à partir de 768 px, ordinateur à partir de 1024 px. La maquette de référence fait 1440 px de large. Les photos existent en deux largeurs et le navigateur choisit la plus adaptée (`srcset`).

## Accessibilité

- Structure sémantique : `header`, `nav`, `main`, `section`, `footer`, un seul `h1`
- Lien d'évitement vers le contenu, contour visible au clavier
- Champs étiquetés, erreurs annoncées (`aria-live`) et champs marqués `aria-invalid`
- Animations coupées avec `prefers-reduced-motion`
- Sans JavaScript, tout le contenu reste lisible

## Sécurité et données personnelles

- Politique de sécurité du contenu (CSP) : seuls les fichiers du site sont autorisés, aucun script en ligne
- Les saisies sont affichées avec `textContent`, jamais `innerHTML` : aucun code saisi n'est exécuté (XSS)
- La validation côté navigateur aide l'utilisateur mais ne protège pas un serveur : elle devra être refaite côté serveur
- Le site est statique : les formulaires n'envoient aucune donnée. L'envoi réel relève du back-end (bloc 2)
- La case de consentement de la newsletter n'est pas cochée par défaut
- Aucune dépendance externe : la police est hébergée avec le site, aucun service tiers n'est appelé
- Liens externes ouverts avec `rel="noopener noreferrer"`

## Qualité mesurée

Audit Lighthouse du 20 décembre 2026, en local :

| Catégorie | Mobile | Ordinateur |
| --- | --- | --- |
| Performance | 99 | 100 |
| Accessibilité | 100 | 100 |
| Bonnes pratiques | 100 | 100 |
| SEO | 63 | 63 |

Le score SEO est volontairement bas : la page porte `noindex`, ce que Lighthouse pénalise.
Le HTML est validé sans erreur avec html-validate.

## Lancer le site

Ouvrir `index.html` dans un navigateur, ou lancer un serveur local :

```
python -m http.server 8000
```

## Contenus

Les textes et les photos viennent du site officiel. Les réponses de la FAQ sont reformulées, et le second écran du carrousel est un cas type présenté comme une illustration, pas un témoignage.

## Crédits

Police Rubik, The Rubik Project Authors, licence SIL Open Font License 1.1.
