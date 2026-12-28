(() => {
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const map = document.querySelector('.coverage');
  const dialog = document.querySelector('.detail');

  function connectMap() {
    const paths = [...map.querySelectorAll('.connections path')];
    const pins = map.querySelectorAll('.stops use');
    let frame;
    function render() {
      frame = 0;
      const box = map.getBoundingClientRect();
      const center = box.top + box.height / 2;
      const progress = reduced.matches ? 1 : (innerHeight * .89 - center) / (innerHeight * .48);
      paths.forEach((path, i) => {
        const fraction = Math.min(1, Math.max(0, progress * paths.length - i));
        path.style.strokeDashoffset = 1 - fraction;
        path.style.opacity = fraction > 0 ? 1 : 0;
        const pin = pins[i];
        const lit = fraction >= 1;
        if (lit && pin.style.opacity === '0' && !reduced.matches) {
          pin.animate({ filter: ['drop-shadow(0 0 6px #f2b705)', 'drop-shadow(0 0 30px #ffc107)', 'drop-shadow(0 0 14px #f2b705)'] }, 550);
        }
        pin.style.opacity = lit ? 1 : 0;
      });
    }
    function queue() {
      if (!frame) frame = requestAnimationFrame(render);
    }
    new IntersectionObserver(([entry]) => {
      if (entry.isIntersecting) addEventListener('scroll', queue, { passive: true });
      else removeEventListener('scroll', queue);
      queue();
    }).observe(map);
    addEventListener('resize', queue);
    reduced.addEventListener('change', queue);
    render();
  }
  if (map && 'IntersectionObserver' in window) connectMap();

  // A linha e as quatro etapas compartilham a mesma posição de rolagem.
  const process = document.querySelector('#proceso .proceso');
  if (process && 'IntersectionObserver' in window) {
    const steps = [...process.children];
    let frame = 0, visible = false, horizontal, start, length, stops;
    let progress = 0, previousTime = 0;

    function measure() {
      const rail = getComputedStyle(process, '::before');
      horizontal = parseFloat(rail.width) > parseFloat(rail.height);
      start = parseFloat(rail.top);
      length = parseFloat(horizontal ? rail.width : rail.height);
      stops = steps.map(step => (horizontal ? step.offsetLeft : step.offsetTop) / length);
      schedule();
    }

    function update(time) {
      frame = 0;
      const y = process.getBoundingClientRect().top + start;
      const distance = horizontal ? innerHeight * .58 : length;
      const trigger = innerHeight * (horizontal ? .81 : .66);
      const target = Math.min(1, Math.max(0, (trigger - y) / distance));
      const elapsed = Math.min(50, time - previousTime);
      previousTime = time;
      // Limita o avanço nos saltos rápidos para preservar a sequência.
      if (reduced.matches || !visible) progress = reduced.matches ? 1 : target;
      else progress += Math.sign(target - progress) * Math.min(Math.abs(target - progress), elapsed / 700);
      process.style.setProperty('--progress', progress);
      steps.forEach((step, i) => {
        step.classList.toggle('is-active', progress > 0 && progress >= stops[i]);
      });
      if (!reduced.matches && Math.abs(target - progress) > .0001) schedule();
    }
    function schedule() {
      if (!frame) frame = requestAnimationFrame(update);
    }

    process.classList.add('is-tracking');
    measure();
    new IntersectionObserver(([entry]) => {
      visible = entry.isIntersecting;
      if (visible) addEventListener('scroll', schedule, { passive: true });
      else removeEventListener('scroll', schedule);
      schedule();
    }).observe(process);
    if ('ResizeObserver' in window) new ResizeObserver(measure).observe(process);
    addEventListener('resize', measure);
    reduced.addEventListener('change', schedule);
  }

  // Mantém o título inicial para leitores de tela e pausa fora da hero.
  const city = document.querySelector('.hero-city');
  if (city && map && 'IntersectionObserver' in window) {
    const names = [...map.querySelectorAll('.map-labels text')].map(el => el.textContent);
    const title = city.closest('h1');
    title.setAttribute('aria-label', title.textContent.trim().replace(/\s+/g, ' '));
    let index = 0, erasing = true, visible = false, timer;
    function type() {
      const next = names[index];
      const length = city.textContent.length + (erasing ? -1 : 1);
      city.textContent = next.slice(0, length);
      const done = length === next.length;
      city.parentElement.classList.toggle('is-writing', !done);
      city.classList.toggle('typing', !done);
      let delay = erasing ? 43 + Math.random() * 43 : 82 + Math.random() * 100;
      if (!length) {
        index = (index + 1) % names.length;
        erasing = false;
        delay = 260;
      } else if (done) {
        erasing = true;
        delay = 2200;
      }
      timer = setTimeout(type, delay);
    }
    function reset() {
      clearTimeout(timer);
      index = 0;
      erasing = true;
      city.textContent = names[0];
      city.classList.remove('typing');
      city.parentElement.classList.remove('is-writing');
      if (visible && !document.hidden && !reduced.matches) timer = setTimeout(type, 3000);
    }
    new IntersectionObserver(([entry]) => {
      visible = entry.isIntersecting;
      reset();
    }).observe(title);
    document.addEventListener('visibilitychange', reset);
    reduced.addEventListener('change', reset);
  }

  function enableDetails() {
    const projects = [...document.querySelectorAll('.pcard')];
    const content = dialog.querySelector('.detail-media');
    const close = dialog.querySelector('.detail-close');
    function addOpener(card, media, photo) {
      if (!photo) return;
      const name = card.querySelector('h3').textContent;
      const button = document.createElement('button');
      button.type = 'button';
      button.className = 'expand';
      button.setAttribute('aria-label', 'Ampliar: ' + name);
      button.setAttribute('aria-haspopup', 'dialog');
      button.innerHTML = '<svg aria-hidden="true" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M2 12v6h6M12 2h6v6M2 18 18 2"/></svg>';
      media.append(button);
      button.addEventListener('click', () => {
        const origin = media.getBoundingClientRect();
        const image = photo.cloneNode();
        image.loading = 'eager';
        image.src = photo.currentSrc || photo.src;
        content.replaceChildren(image);
        dialog.querySelector('h2').textContent = name;
        dialog.querySelector('p').textContent = card.querySelector('.t-small, .chip-line').textContent;
        dialog.showModal();
        dialog.scrollTop = 0;
        if (reduced.matches) return;
        const box = dialog.getBoundingClientRect();
        const dx = origin.left + origin.width / 2 - box.left - box.width / 2;
        const dy = origin.top + origin.height / 2 - box.top - box.height / 2;
        const scale = Math.min(.9, origin.width / box.width, origin.height / box.height);
        dialog.animate([
          { transform: 'translate(' + dx + 'px,' + dy + 'px) scale(' + scale + ')', opacity: .35 },
          { transform: 'none', opacity: 1 }
        ], { duration: 440, easing: 'cubic-bezier(.22,1,.36,1)' });
      });
    }
    document.querySelectorAll('.servicios .card').forEach((card, i) => {
      addOpener(card, card, projects[i]?.querySelector('img'));
    });
    projects.forEach(card => addOpener(card, card.querySelector('.pmon'), card.querySelector('img')));
    close.addEventListener('click', () => dialog.close());
    dialog.querySelector('a').addEventListener('click', () => dialog.close());
    dialog.addEventListener('click', event => {
      if (event.target !== dialog) return;
      const box = dialog.getBoundingClientRect();
      if (event.clientX < box.left || event.clientX > box.right ||
          event.clientY < box.top || event.clientY > box.bottom) dialog.close();
    });
  }
  if (dialog?.showModal) enableDetails();

  // Feedback curto, sem loop permanente.
  const buttons = 'button:not(.cookie-notice button, .cookie-manage), .btn, .pcard-link, .hero-scroll, .faq-q, [data-cta]';
  function pulse(button) {
    if (reduced.matches) return;
    const target = button.matches('.expand') ? button.querySelector('svg') : button;
    target.animate({ scale: [1, .97, 1.045, 1] }, { duration: 430, easing: 'ease-out' });
  }
  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver(entries => {
      entries.forEach(entry => {
        if (!entry.isIntersecting) return;
        observer.unobserve(entry.target);
        pulse(entry.target);
      });
    }, { threshold: .8 });
    document.querySelectorAll(buttons).forEach(button => observer.observe(button));
  }
  document.addEventListener('click', event => {
    const button = event.target.closest(buttons);
    if (!button || reduced.matches) return;
    pulse(button);
    button.querySelectorAll('.nav-burger span, .faq-q svg').forEach(icon => {
      icon.animate({ filter: ['blur(0)', 'blur(3px)', 'blur(0)'] }, 240);
    });
  });

  // Amortece o limite do rodapé sem bloquear a rolagem nativa.
  const footer = document.querySelector('.contato');
  let atEnd = false, bounce;
  function rebound() {
    if (reduced.matches || dialog?.open || bounce?.playState === 'running') return;
    bounce = footer.animate(
      { translate: ['0 0', '0 -24px', '0 4px', '0 -2px', '0 0'] },
      { duration: 600, easing: 'ease-out' }
    );
  }
  addEventListener('scroll', () => {
    const remaining = document.documentElement.scrollHeight - innerHeight - scrollY;
    if (remaining > 36) atEnd = false;
    if (remaining <= 1 && !atEnd) {
      atEnd = true;
      rebound();
    }
  }, { passive: true });
  addEventListener('wheel', event => {
    if (atEnd && event.deltaY > 0 && !event.ctrlKey) rebound();
  }, { passive: true });
})();
