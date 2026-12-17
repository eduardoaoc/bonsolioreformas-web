/* ---------- Lenis: scroll suave ---------- */
if (window.Lenis && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const lenis = new Lenis({ duration: 1.2, smoothWheel: true, syncTouch: false });
  function raf(time) {
    lenis.raf(time);
    requestAnimationFrame(raf);
  }
  requestAnimationFrame(raf);

  document.addEventListener('click', (e) => {
    const a = e.target.closest('a[href^="#"]');
    if (!a || e.detail === 0 || a.classList.contains('skip')) return;
    const id = a.getAttribute('href').slice(1);
    const target = id ? document.getElementById(id) : null;
    if (target || id === 'top') {
      e.preventDefault();
      const offset = id === 'contacto' ? -document.querySelector('[data-nav]').offsetHeight - 12 : 0;
      lenis.scrollTo(target || 0, { duration: 1.2, offset });
    }
  });
}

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

// A prévia de opiniões só existe no ambiente local, antes dos reveals.
const reviewPreview = document.getElementById('reviews-preview');
if (reviewPreview && (['localhost', '127.0.0.1', '[::1]'].includes(location.hostname) || location.protocol === 'file:')) {
  reviewPreview.replaceWith(reviewPreview.content);
}

/* ---------- Entradas e contadores ---------- */
const motion = matchMedia('(prefers-reduced-motion: reduce)');
(() => {
  const animate = !motion.matches && 'IntersectionObserver' in window;

  function splitTitle(title) {
    const text = title.textContent;
    title.setAttribute('aria-label', text);
    let order = 0;
    function animatedPart(text) {
      const span = document.createElement('span');
      span.className = 'intro-letter';
      span.style.setProperty('--order', order++);
      span.textContent = text;
      return span;
    }
    function splitWord(word) {
      if (!word.trim()) return word;
      const group = document.createElement('span');
      group.className = 'intro-word';
      group.setAttribute('aria-hidden', 'true');
      for (const letter of word) group.append(animatedPart(letter));
      return group;
    }
    // Keep italic words intact so the font retains its kerning.
    for (const node of [...title.childNodes]) {
      if (node.nodeType === Node.TEXT_NODE) {
        node.replaceWith(...node.textContent.split(/(\s+)/).map(splitWord));
      } else if (node.matches?.('.editorial')) {
        node.setAttribute('aria-hidden', 'true');
        node.replaceChildren(...node.textContent.split(/(\s+)/).map(word => word.trim() ? animatedPart(word) : word));
      }
    }
  }

  function countTogether(group) {
    const counters = [...group.querySelectorAll('[data-count]')].map(el => {
      const text = el.textContent;
      const target = Number(text.match(/\d+/)[0]);
      el.setAttribute('aria-label', text);
      return { el, text, target };
    });
    const start = performance.now();
    function step(now) {
      const t = motion.matches ? 1 : Math.min(1, Math.max(0, now - start) / 1500);
      const progress = 1 - (1 - t) ** 3;
      for (const { el, text, target } of counters) {
        const value = text.replace(/\d+/, digits => {
          const number = String(Math.round(target * progress));
          return digits.startsWith('0') ? number.padStart(digits.length, '0') : number;
        });
        if (el.textContent !== value) el.textContent = value;
      }
      if (t < 1) requestAnimationFrame(step);
    }
    step(start);
  }

  document.querySelectorAll('[data-reveal]').forEach(el => {
    if (el.dataset.reveal === 'grupo') {
      el.querySelectorAll('.pill, h2, p, .btn').forEach(child => child.classList.add('rv'));
    } else {
      if (animate && el.dataset.reveal === 'intro') splitTitle(el.querySelector('h2'));
      el.classList.add('rv');
    }
  });

  const items = document.querySelectorAll('.rv');
  if (!animate) {
    items.forEach(el => el.classList.add('is-in'));
    return;
  }
  const io = new IntersectionObserver(entries => {
    for (const { target, isIntersecting } of entries) {
      if (!isIntersecting) continue;
      io.unobserve(target);
      target.classList.add('is-in');
      if (target.dataset.reveal === 'stats') countTogether(target);
    }
  }, { rootMargin: '0px 0px -12% 0px' });
  items.forEach(el => io.observe(el));
  document.documentElement.classList.add('js');
  motion.addEventListener('change', ({ matches }) => {
    if (matches) {
      io.disconnect();
      items.forEach(el => el.classList.add('is-in'));
    }
  });
})();

/* ---------- Destaque dos resultados ---------- */
(() => {
  const build = document.querySelector('[data-build]');
  if (!build) return;
  const images = build.querySelectorAll('.build-stage img');
  function show(index) {
    images.forEach((image, i) => image.classList.toggle('is-active', i === index));
  }
  build.querySelectorAll('.stat').forEach((stat, index) => {
    stat.addEventListener('pointerenter', () => show(index));
  });
  build.querySelector('.stats').addEventListener('pointerleave', () => show(0));
})();

/* ---------- FAQ: solo un acordeón abierto a la vez ---------- */
(() => {
  const items = document.querySelectorAll('.faq-item');
  items.forEach((item) => {
    item.addEventListener('toggle', () => {
      if (item.open) items.forEach((other) => other !== item && (other.open = false));
    });
  });
})();

/* ---------- Sobreposição progressiva dos projetos ---------- */
(() => {
  const stack = document.querySelector('[data-stack]');
  if (!stack || !('IntersectionObserver' in window)) return;
  const cards = [...stack.querySelectorAll('[data-pcard]')];
  if (!cards.length) return;
  let frame = 0;

  function update() {
    frame = 0;
    // A origem da escala é o topo. A altura de layout permanece constante.
    const top = cards.map(card => card.getBoundingClientRect().top);
    const height = cards[0].offsetHeight;
    const peek = parseFloat(getComputedStyle(stack).getPropertyValue('--peek'));
    const sticky = getComputedStyle(cards[0]).position === 'sticky';
    let depth = 0;
    for (let i = cards.length - 2; i >= 0; i--) {
      const overlap = (height - (top[i + 1] - top[i])) / (height - peek);
      if (sticky) depth += Math.max(0, Math.min(1, overlap));
      cards[i].style.setProperty('--scale', 1 - depth * .035);
      cards[i].style.setProperty('--shade', Math.min(.82, depth * .29));
    }
  }
  function schedule() {
    if (!frame) frame = requestAnimationFrame(update);
  }
  new IntersectionObserver(([entry]) => {
    if (entry.isIntersecting) {
      addEventListener('scroll', schedule, { passive: true });
      schedule();
    } else {
      removeEventListener('scroll', schedule);
    }
  }).observe(stack);
  addEventListener('resize', schedule);
  motion.addEventListener('change', schedule);
})();
