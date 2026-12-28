(() => {
  const index = document.querySelector('.legal-index details');
  const wide = matchMedia('(min-width: 880px)');
  const links = [...index.querySelectorAll('a')];
  const sections = links.map(link => document.getElementById(link.hash.slice(1)));
  const adapt = () => { index.open = wide.matches; };
  adapt();
  wide.addEventListener('change', adapt);
  index.addEventListener('click', event => {
    if (!wide.matches && event.target.closest('a')) index.open = false;
  });

  function highlight() {
    const active = sections.findLastIndex(section => section.getBoundingClientRect().top <= innerHeight * .35);
    links.forEach((link, i) => {
      if (i === Math.max(active, 0)) link.setAttribute('aria-current', 'location');
      else link.removeAttribute('aria-current');
    });
  }
  highlight();
  addEventListener('scroll', highlight, { passive: true });
  addEventListener('resize', highlight);
})();
