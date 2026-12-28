/* ---------- Nav: estado ao rolar + menu mobile ---------- */
(() => {
  const nav = document.querySelector('[data-nav]');
  let scrolled = false;
  const onScroll = () => {
    const isScrolled = scrollY > 24;
    if (isScrolled !== scrolled) {
      scrolled = isScrolled;
      nav.classList.toggle('is-scrolled', scrolled);
    }
  };
  addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  const burger = document.querySelector('[data-burger]');
  const menu = document.querySelector('[data-menu]');
  const links = [...menu.querySelectorAll('a')];
  let locked = [];

  const setOpen = (open) => {
    burger.setAttribute('aria-expanded', String(open));
    burger.setAttribute('aria-label', open ? 'Cerrar el menú' : 'Abrir el menú');
    menu.classList.toggle('is-open', open);
    menu.inert = !open;
    document.documentElement.style.overflow = open ? 'hidden' : '';
    locked.forEach((el) => (el.inert = false));
    locked = open
      ? [...document.body.children, ...burger.parentElement.children].filter(
          (el) => el instanceof HTMLElement && el !== nav && el !== menu && el !== burger && !el.inert
        )
      : [];
    locked.forEach((el) => (el.inert = true));
    if (open) links[0]?.focus();
  };

  burger.addEventListener('click', () => setOpen(!menu.classList.contains('is-open')));
  menu.addEventListener('click', (e) => {
    if (e.target.closest('a')) setOpen(false);
  });
  addEventListener('keydown', (e) => {
    if (!menu.classList.contains('is-open')) return;
    if (e.key === 'Escape') {
      setOpen(false);
      burger.focus();
    }
  });
  matchMedia('(min-width: 900px)').addEventListener('change', (e) => {
    if (e.matches) setOpen(false);
  });
})();
