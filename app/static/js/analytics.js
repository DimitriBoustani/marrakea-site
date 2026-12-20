// Anonymous audience measurement, loaded only after consent (see consent.js).
// It sends one "page viewed" signal to the site's own server: no cookie,
// no identifier, no third party.
(() => {
  const endpoint = document.querySelector('#app-config').dataset.visitEndpoint;
  if (!endpoint) return; // static demo: there is no server to count the visit
  fetch(endpoint, { method: 'POST', keepalive: true }).catch(() => {
    // A failed measurement must never disturb the visitor
  });
})();
