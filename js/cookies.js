(() => {
  const notice = document.getElementById('cookie-notice');
  if (!notice) return;
  const controls = document.querySelectorAll('.cookie-manage');
  const closeButton = notice.querySelector('.cookie-close');
  const shownAtKey = 'bonsolio_aviso_mostrado';
  const interval = 48 * 60 * 60 * 1000;
  let opener = null;

  // Clear the previous version's dismissal preference, if present.
  try {
    if (document.cookie.split(';').some(entry => entry.trim() === 'bonsolio_aviso=oculto')) {
      document.cookie = 'bonsolio_aviso=; Max-Age=0; Path=/; SameSite=Lax' +
        (location.protocol === 'https:' ? '; Secure' : '');
    }
  } catch {
    // The notice also works when cookie access is blocked.
  }

  function close() {
    const restoreFocus = opener && notice.contains(document.activeElement);
    notice.hidden = true;
    controls.forEach(button => button.setAttribute('aria-expanded', 'false'));
    if (restoreFocus) opener.focus({ preventScroll: true });
    opener = null;
  }

  function open(button = null) {
    opener = button;
    notice.classList.toggle('is-compact', !button);
    notice.hidden = false;
    controls.forEach(item => item.setAttribute('aria-expanded', 'true'));
    if (opener) closeButton.focus({ preventScroll: true });
  }

  controls.forEach(button => {
    button.parentElement.hidden = false;
    button.addEventListener('click', () => open(button));
  });
  closeButton.addEventListener('click', close);
  notice.querySelector('[data-cookie-dismiss]').addEventListener('click', close);
  notice.querySelector('.cookie-expand').addEventListener('click', () => {
    notice.classList.remove('is-compact');
    closeButton.focus({ preventScroll: true });
  });
  const policy = notice.querySelector('a');
  if (policy.pathname === location.pathname) {
    policy.href = '#uso';
    policy.addEventListener('click', close);
  }
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && !notice.hidden && !notice.inert && !document.querySelector('dialog[open]')) close();
  });
  document.querySelector('.quote-form')?.addEventListener('focusin', close);

  function showIfDue() {
    try {
      const now = Date.now();
      const shownAt = Number(sessionStorage.getItem(shownAtKey));
      const elapsed = now - shownAt;
      if (shownAt > 0 && elapsed >= 0 && elapsed < interval) return;
      sessionStorage.setItem(shownAtKey, String(now));
    } catch {
      // Respect blocked storage without falling back to persistent cookies.
      const navigation = performance.getEntriesByType('navigation')[0];
      if (navigation?.type === 'reload' || navigation?.type === 'back_forward' ||
          document.referrer.startsWith(location.origin + '/')) return;
    }
    open();
  }

  showIfDue();
  window.addEventListener('pageshow', event => {
    if (event.persisted) {
      close();
      showIfDue();
    }
  });
})();
