/* ==========================================================================
   Marrakea — page behaviours
   1. Mobile menu   2. FAQ accordion   3. Reviews carousel
   4. Contact form validation   5. Newsletter form
   6. Active menu link   7. Sections revealed on scroll
   No library: vanilla JavaScript only.
   ========================================================================== */

/* ---------- 1. Mobile menu ---------- */
const menuButton = document.querySelector('.nav-toggle');
const menu = document.querySelector('#menu');

function closeMenu() {
  menu.classList.remove('is-open');
  menuButton.setAttribute('aria-expanded', 'false');
}

menuButton.addEventListener('click', () => {
  const isOpen = menu.classList.toggle('is-open');
  // aria-expanded exposes the state of the menu to screen readers
  menuButton.setAttribute('aria-expanded', isOpen);
});

// The Escape key closes the menu and gives the focus back to the button
document.addEventListener('keydown', (event) => {
  if (event.key === 'Escape' && menu.classList.contains('is-open')) {
    closeMenu();
    menuButton.focus();
  }
});

// Clicking a link closes the menu (useful on mobile after navigating)
menu.querySelectorAll('a').forEach((link) => link.addEventListener('click', closeMenu));

/* ---------- 2. FAQ accordion ---------- */
const faqButtons = document.querySelectorAll('.accordion__button');

faqButtons.forEach((button) => {
  button.addEventListener('click', () => {
    const wasOpen = button.getAttribute('aria-expanded') === 'true';

    // Close every question, then open the clicked one
    faqButtons.forEach((otherButton) => {
      otherButton.setAttribute('aria-expanded', 'false');
      document.getElementById(otherButton.getAttribute('aria-controls')).hidden = true;
    });

    if (!wasOpen) {
      button.setAttribute('aria-expanded', 'true');
      document.getElementById(button.getAttribute('aria-controls')).hidden = false;
    }
  });
});

/* ---------- 3. Reviews carousel ---------- */
const carousel = document.querySelector('.carousel');
const slides = document.querySelectorAll('.slide');
const slideCounter = document.querySelector('#carousel-count');
let currentSlide = 0;

function showSlide(newIndex) {
  slides[currentSlide].classList.remove('is-active');
  // The modulo makes the carousel loop: after the last slide comes the first
  currentSlide = (newIndex + slides.length) % slides.length;
  slides[currentSlide].classList.add('is-active');
  slideCounter.textContent = `${currentSlide + 1} / ${slides.length}`;
}

slideCounter.textContent = `1 / ${slides.length}`;
document.querySelector('[data-carousel="previous"]').addEventListener('click', () => showSlide(currentSlide - 1));
document.querySelector('[data-carousel="next"]').addEventListener('click', () => showSlide(currentSlide + 1));

// Keyboard: left and right arrows when the carousel has the focus
carousel.tabIndex = 0;
carousel.addEventListener('keydown', (event) => {
  if (event.key === 'ArrowLeft') showSlide(currentSlide - 1);
  if (event.key === 'ArrowRight') showSlide(currentSlide + 1);
});

/* ---------- 4. Contact form validation ----------
   The same rules are checked again on the server (app/models/contact.py):
   client-side validation helps the user, it never replaces the server. */
const EMAIL_PATTERN = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
const PHONE_PATTERN = /^\+?[0-9 .-]{8,20}$/;

// Each rule returns an error message, or an empty string when the field is valid
const validationRules = {
  last_name: (value) => (value.length >= 2 ? '' : 'Indiquez votre nom (2 caractères minimum).'),
  first_name: (value) => (value.length >= 2 ? '' : 'Indiquez votre prénom (2 caractères minimum).'),
  email: (value) => (EMAIL_PATTERN.test(value) ? '' : 'Indiquez une adresse e-mail valide.'),
  phone: (value) => (value === '' || PHONE_PATTERN.test(value) ? '' : 'Indiquez un numéro de téléphone valide.'),
  message: (value) => (value.length >= 10 ? '' : 'Votre message doit contenir au moins 10 caractères.'),
};

function validateField(field) {
  const errorMessage = validationRules[field.name](field.value.trim());
  const errorElement = document.getElementById(`${field.id}-error`);

  // textContent (not innerHTML): the text is never parsed as HTML,
  // so a typed script can never be executed (XSS)
  errorElement.textContent = errorMessage;
  field.setAttribute('aria-invalid', errorMessage !== '');
  return errorMessage === '';
}

const contactForm = document.querySelector('#contact-form');
const successMessage = document.querySelector('#form-success');
const contactFields = Array.from(contactForm.elements).filter((element) => validationRules[element.name]);

// Character counter of the message
const messageCounter = document.querySelector('#message-counter');
function updateMessageCounter() {
  messageCounter.textContent = `${contactForm.message.value.length} / ${contactForm.message.maxLength} caractères`;
}
contactForm.message.addEventListener('input', updateMessageCounter);
updateMessageCounter();

// Validate each field when the user leaves it
contactFields.forEach((field) => field.addEventListener('blur', () => validateField(field)));

contactForm.addEventListener('submit', (event) => {
  const results = contactFields.map(validateField);
  const isFormValid = results.every(Boolean);

  if (!isFormValid) {
    event.preventDefault();
    successMessage.hidden = true;
    contactFields[results.indexOf(false)].focus(); // bring the user back to the first invalid field
    return;
  }

  // Static demo (GitHub Pages): there is no server, so nothing is sent.
  // With Flask, the form is submitted normally and validated again on the server.
  if (contactForm.dataset.staticExport) {
    event.preventDefault();
    successMessage.textContent = `Merci ${contactForm.first_name.value.trim()}, votre demande est valide (démonstration : aucune donnée envoyée).`;
    successMessage.hidden = false;
    contactForm.reset();
    updateMessageCounter();
  }
});

/* ---------- 5. Newsletter form ---------- */
const newsletterForm = document.querySelector('#newsletter-form');
const newsletterMessage = document.querySelector('#newsletter-message');

newsletterForm.addEventListener('submit', (event) => {
  if (!EMAIL_PATTERN.test(newsletterForm.email.value.trim())) {
    event.preventDefault();
    newsletterMessage.textContent = 'Indiquez une adresse e-mail valide.';
    return;
  }
  if (!newsletterForm.consent.checked) {
    event.preventDefault();
    newsletterMessage.textContent = 'Cochez la case pour confirmer votre inscription.';
    return;
  }
  if (newsletterForm.dataset.staticExport) {
    event.preventDefault();
    newsletterMessage.textContent = 'Inscription valide (démonstration : aucune donnée envoyée).';
    newsletterForm.reset();
  }
});

/* ---------- 6. Active menu link ----------
   IntersectionObserver tells us when a section crosses the middle of the
   screen: the matching menu link is then underlined. */
const menuLinks = document.querySelectorAll('.nav__list a[data-section]');

const sectionObserver = new IntersectionObserver((entries) => {
  entries.forEach((entry) => {
    if (!entry.isIntersecting) return;
    menuLinks.forEach((link) => {
      const isCurrent = link.dataset.section === entry.target.id;
      link.classList.toggle('is-current', isCurrent);
      // aria-current announces the current section to screen readers
      if (isCurrent) link.setAttribute('aria-current', 'true');
      else link.removeAttribute('aria-current');
    });
  });
}, { rootMargin: '-50% 0px -50% 0px' });

menuLinks.forEach((link) => sectionObserver.observe(document.getElementById(link.dataset.section)));

/* ---------- 7. Sections revealed on scroll ---------- */
const revealObserver = new IntersectionObserver((entries) => {
  entries.forEach((entry) => {
    if (entry.isIntersecting) {
      entry.target.classList.add('is-visible');
      revealObserver.unobserve(entry.target); // the animation only plays once
    }
  });
}, { threshold: 0.1 });

document.querySelectorAll('.reveal').forEach((section) => revealObserver.observe(section));
