# Marrakea — page d'accueil

Intégration front-end de la page d'accueil de Marrakea, conciergerie de location courte durée à Marrakech.
Projet réalisé pour le titre professionnel Développeur web et web mobile, bloc 1 (front-end).

Le site d'origine, [marrakeahome.com](https://www.marrakeahome.com), est construit sur Wix. Ce dépôt en est la version codée à la main, à partir d'une maquette Figma.

## Démarche

1. Zoning, wireframe et maquette finale dans Figma : [fichier Figma](https://www.figma.com/design/CjYPcRB3tCGEfZUfYgAoaC)
2. Intégration statique en HTML et CSS, approche mobile first
3. Partie dynamique en JavaScript natif

## Structure du projet

```
index.html          page unique, neuf sections
css/style.css       charte en variables CSS, mise en page Flexbox et Grid
js/main.js          menu mobile, accordéon, carrousel, validation des formulaires
assets/img/         photos du site
```

## Fonctionnalités

| Fonctionnalité | Fichier | Détail |
| --- | --- | --- |
| Menu mobile | `js/main.js` | Menu repliable sous 768 px, état exposé par `aria-expanded` |
| Accordéon FAQ | `js/main.js` | Une question ouverte à la fois, utilisable au clavier |
| Carrousel des avis | `js/main.js` | Boutons précédent et suivant, en boucle |
| Formulaire de contact | `js/main.js` | Validation de chaque champ, messages d'erreur sous le champ |
| Newsletter | `js/main.js` | E-mail valide et consentement obligatoires |

## Responsive

Trois paliers : mobile (base), tablette à partir de 768 px, ordinateur à partir de 1024 px. La maquette de référence fait 1440 px de large.

## Sécurité et données personnelles

- Les saisies sont affichées avec `textContent`, jamais `innerHTML` : aucun code saisi n'est exécuté (XSS).
- La validation côté navigateur aide l'utilisateur mais ne protège pas un serveur : elle devra être refaite côté serveur.
- Le site est statique : les formulaires n'envoient aucune donnée. L'envoi réel relève du back-end (bloc 2).
- La case de consentement de la newsletter n'est pas cochée par défaut.
- Aucune dépendance JavaScript externe. Seule la police Rubik est chargée depuis Google Fonts.

## Lancer le site

Ouvrir `index.html` dans un navigateur. Aucune installation n'est nécessaire.

## Reste à faire

- Remplacer le second avis du carrousel, qui est un contenu d'exemple
- Pages « Politique de confidentialité » et « Conditions d'utilisation »
- Envoi réel du formulaire (back-end)
