/* ==========================================================================
   Marrakea — comportements de la page
   1. Menu mobile   2. Accordéon FAQ   3. Carrousel des avis
   4. Validation du formulaire de contact   5. Inscription à la newsletter
   Aucune bibliothèque : JavaScript natif uniquement.
   ========================================================================== */

/* ---------- 1. Menu mobile ---------- */
const boutonMenu = document.querySelector('.nav-toggle');
const menu = document.querySelector('#menu');

boutonMenu.addEventListener('click', () => {
  const ouvert = menu.classList.toggle('is-open');
  // aria-expanded indique l'état du menu aux lecteurs d'écran
  boutonMenu.setAttribute('aria-expanded', ouvert);
});

// Un clic sur un lien referme le menu (utile sur mobile après navigation)
menu.querySelectorAll('a').forEach((lien) => {
  lien.addEventListener('click', () => {
    menu.classList.remove('is-open');
    boutonMenu.setAttribute('aria-expanded', 'false');
  });
});

/* ---------- 2. Accordéon de la FAQ ---------- */
const boutonsFaq = document.querySelectorAll('.accordion__button');

boutonsFaq.forEach((bouton) => {
  bouton.addEventListener('click', () => {
    const dejaOuvert = bouton.getAttribute('aria-expanded') === 'true';

    // On referme toutes les questions, puis on ouvre celle cliquée
    boutonsFaq.forEach((autre) => {
      autre.setAttribute('aria-expanded', 'false');
      document.getElementById(autre.getAttribute('aria-controls')).hidden = true;
    });

    if (!dejaOuvert) {
      bouton.setAttribute('aria-expanded', 'true');
      document.getElementById(bouton.getAttribute('aria-controls')).hidden = false;
    }
  });
});

/* ---------- 3. Carrousel des avis ---------- */
const avis = document.querySelectorAll('.slide');
let indexAvis = 0;

function afficherAvis(nouvelIndex) {
  avis[indexAvis].classList.remove('is-active');
  // Le modulo fait boucler : après le dernier avis on revient au premier
  indexAvis = (nouvelIndex + avis.length) % avis.length;
  avis[indexAvis].classList.add('is-active');
}

document.querySelector('[data-carousel="prev"]').addEventListener('click', () => afficherAvis(indexAvis - 1));
document.querySelector('[data-carousel="next"]').addEventListener('click', () => afficherAvis(indexAvis + 1));

/* ---------- 4. Validation du formulaire de contact ---------- */
const REGEX_EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
const REGEX_TELEPHONE = /^\+?[0-9 .-]{8,20}$/;

// Chaque règle renvoie un message d'erreur, ou une chaîne vide si le champ est valide
const regles = {
  nom: (v) => (v.length >= 2 ? '' : 'Indiquez votre nom (2 caractères minimum).'),
  prenom: (v) => (v.length >= 2 ? '' : 'Indiquez votre prénom (2 caractères minimum).'),
  email: (v) => (REGEX_EMAIL.test(v) ? '' : 'Indiquez une adresse e-mail valide.'),
  telephone: (v) => (v === '' || REGEX_TELEPHONE.test(v) ? '' : 'Indiquez un numéro de téléphone valide.'),
  message: (v) => (v.length >= 10 ? '' : 'Votre message doit contenir au moins 10 caractères.'),
};

function validerChamp(champ) {
  const erreur = regles[champ.name](champ.value.trim());
  const zoneErreur = document.getElementById(`${champ.id}-erreur`);

  // textContent (et non innerHTML) : le texte n'est jamais interprété comme du HTML,
  // ce qui écarte toute injection de script (XSS)
  zoneErreur.textContent = erreur;
  champ.setAttribute('aria-invalid', erreur !== '');
  return erreur === '';
}

const formulaire = document.querySelector('#contact-form');
const messageSucces = document.querySelector('#form-succes');
const champs = Array.from(formulaire.elements).filter((element) => regles[element.name]);

// Validation au fil de la saisie, quand on quitte un champ
champs.forEach((champ) => champ.addEventListener('blur', () => validerChamp(champ)));

formulaire.addEventListener('submit', (evenement) => {
  evenement.preventDefault(); // pas de rechargement de la page

  const resultats = champs.map(validerChamp);
  const toutEstValide = resultats.every(Boolean);

  if (!toutEstValide) {
    messageSucces.hidden = true;
    champs[resultats.indexOf(false)].focus(); // on ramène l'utilisateur au premier champ en erreur
    return;
  }

  // Le site est statique (bloc 1, front-end) : aucune donnée n'est envoyée.
  // L'envoi réel se fera côté serveur, avec une seconde validation, dans le bloc 2.
  messageSucces.textContent = `Merci ${formulaire.prenom.value.trim()}, votre demande est prête à être envoyée.`;
  messageSucces.hidden = false;
  formulaire.reset();
});

/* ---------- 5. Inscription à la newsletter ---------- */
const newsletter = document.querySelector('#newsletter-form');
const messageNewsletter = document.querySelector('#newsletter-message');

newsletter.addEventListener('submit', (evenement) => {
  evenement.preventDefault();

  if (!REGEX_EMAIL.test(newsletter.email.value.trim())) {
    messageNewsletter.textContent = 'Indiquez une adresse e-mail valide.';
    return;
  }
  if (!newsletter.consentement.checked) {
    messageNewsletter.textContent = 'Cochez la case pour confirmer votre inscription.';
    return;
  }

  messageNewsletter.textContent = 'Inscription enregistrée (démonstration : aucune donnée envoyée).';
  newsletter.reset();
});
