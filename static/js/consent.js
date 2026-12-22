/* ==========================================================================
   Cookie consent
   The choice is stored in localStorage so the banner is not shown again.
   The audience measurement script is injected ONLY after the user accepts:
   when the user refuses, no script is loaded and no request is sent.
   ========================================================================== */

const CONSENT_KEY = 'cookieConsent';
const cookieBanner = document.querySelector('#cookie-banner');
const appConfig = document.querySelector('#app-config');

// localStorage can be unavailable (private browsing): never let it break the page
function readConsent() {
  try {
    return localStorage.getItem(CONSENT_KEY);
  } catch (error) {
    return null;
  }
}

function storeConsent(value) {
  try {
    localStorage.setItem(CONSENT_KEY, value);
  } catch (error) {
    // The choice simply will not be remembered
  }
}

// The function with a real technical effect: it adds the script to the page
function loadAnalytics() {
  if (document.querySelector('script[data-analytics]')) return; // already loaded
  const script = document.createElement('script');
  script.src = appConfig.dataset.analyticsSrc;
  script.dataset.analytics = 'true';
  document.head.appendChild(script);
}

document.querySelector('#cookie-accept').addEventListener('click', () => {
  storeConsent('accepted');
  cookieBanner.hidden = true;
  loadAnalytics();
});

document.querySelector('#cookie-refuse').addEventListener('click', () => {
  storeConsent('refused');
  cookieBanner.hidden = true;
  // Nothing else to do: no measurement script is loaded
});

// The footer link lets the user change their mind at any time
document.querySelector('#cookie-settings').addEventListener('click', () => {
  cookieBanner.hidden = false;
  cookieBanner.querySelector('button').focus();
});

// On page load: apply the stored choice, or ask for one
const storedConsent = readConsent();
if (storedConsent === 'accepted') {
  loadAnalytics();
} else if (storedConsent !== 'refused') {
  cookieBanner.hidden = false;
}
