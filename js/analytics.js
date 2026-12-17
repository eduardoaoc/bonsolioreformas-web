/* Optional, consent-gated events. Nothing is sent without a configured ID and explicit consent. */
(() => {
  const configEl = document.getElementById('bonsolio-analytics-config');
  if (!configEl) return;
  const { ga4_id: ga, gtm_id: gtm } = JSON.parse(configEl.textContent);
  let consent = false;
  let loaded = false;
  const events = new Set(['generate_lead', 'whatsapp_click', 'phone_click', 'email_click', 'quote_cta_click', 'view_service', 'view_project', 'view_location', 'form_start', 'form_error', 'before_after_interaction']);
  const dataLayer = () => window.dataLayer ||= [];
  const gtag = (...args) => { dataLayer().push(args); };
  const pageLocation = () => location.origin + location.pathname;
  function load() {
    if (loaded || (!ga && !gtm)) return;
    loaded = true;
    if (ga) {
      gtag('js', new Date());
      gtag('config', ga, { allow_google_signals: false, allow_ad_personalization_signals: false, send_page_view: false, page_location: pageLocation(), page_referrer: '' });
    } else dataLayer().push({ 'gtm.start': Date.now(), event: 'gtm.js' });
    const script = document.createElement('script');
    script.async = true;
    script.src = ga ? `https://www.googletagmanager.com/gtag/js?id=${encodeURIComponent(ga)}` : `https://www.googletagmanager.com/gtm.js?id=${encodeURIComponent(gtm)}`;
    document.head.append(script);
  }
  window.BonsolioAnalytics = Object.freeze({
    // Wire an approved CMP to this method after the user makes an affirmative choice.
    // For GTM, set all tags to require analytics_storage consent in the container.
    setConsent(granted) {
      consent = granted === true;
      if (ga) window[`ga-disable-${ga}`] = !consent;
      if (!ga && !gtm) return;
      if (consent) {
        gtag('consent', 'default', { analytics_storage: 'denied', ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied' });
        gtag('consent', 'update', { analytics_storage: 'granted' });
        load();
      } else if (loaded) {
        gtag('consent', 'update', { analytics_storage: 'denied', ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied' });
      }
    },
    emit(event) {
      if (!consent || (!ga && !gtm) || !events.has(event)) return;
      // Strict allowlist; never forward URL query strings, contact values or form fields.
      if (ga) gtag('event', event, { page_location: pageLocation(), page_referrer: '' });
      else dataLayer().push({ event, page_location: pageLocation(), page_referrer: '' });
    }
  });
  document.addEventListener('click', event => {
    const link = event.target.closest('[data-analytics]');
    if (link) window.BonsolioAnalytics.emit(link.dataset.analytics);
  });
})();
