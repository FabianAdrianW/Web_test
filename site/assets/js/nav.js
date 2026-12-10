// nav.js — 4 stany navbara, wskaźnik aktywnej sekcji, menu mobilne z focus trap, sticky bar
export function initNav() {
  const nav = document.querySelector('.nav');
  if (!nav) return;
  let lastY = scrollY, ticking = false;
  const update = () => {
    const y = scrollY;
    nav.classList.toggle('is-scrolled', y > 80);
    const menuOpen = document.body.classList.contains('menu-open');
    nav.classList.toggle('is-hidden', !menuOpen && y > 240 && y > lastY + 2);
    if (y < lastY - 2 || y < 240) nav.classList.remove('is-hidden');
    lastY = y; ticking = false;
  };
  addEventListener('scroll', () => { if (!ticking) { requestAnimationFrame(update); ticking = true; } }, { passive: true });
  update();
  nav.addEventListener('focusin', () => nav.classList.remove('is-hidden'));

  // wskaźnik aktywnego linku
  const links = [...nav.querySelectorAll('.nav__links a[href^="#"]')];
  const ind = nav.querySelector('.nav__ind');
  const moveInd = a => {
    if (!ind) return;
    if (!a) { ind.style.width = '0'; return; }
    ind.style.width = a.offsetWidth - 26 + 'px';
    ind.style.transform = `translateX(${a.offsetLeft + 13}px)`;
  };
  const secs = links.map(a => document.querySelector(a.getAttribute('href'))).filter(Boolean);
  if (secs.length) {
    const io = new IntersectionObserver(es => {
      es.forEach(e => {
        if (e.isIntersecting) {
          const a = links.find(l => l.getAttribute('href') === '#' + e.target.id);
          links.forEach(l => l.removeAttribute('aria-current'));
          if (a) { a.setAttribute('aria-current', 'location'); moveInd(a); }
        }
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    secs.forEach(s => io.observe(s));
  }

  // menu mobilne
  const btn = document.querySelector('.burger');
  const menu = document.getElementById('menu');
  if (btn && menu) {
    const closeBtn = menu.querySelector('.menu__close');
    const focusables = () => [...menu.querySelectorAll('a,button')].filter(el => el.offsetParent !== null);
    const open = () => {
      menu.classList.add('is-open'); menu.removeAttribute('inert');
      btn.setAttribute('aria-expanded', 'true'); document.body.classList.add('menu-open');
      document.body.style.overflow = 'hidden';
      setTimeout(() => (focusables()[0] || menu).focus(), 60);
    };
    const close = (restore = true) => {
      menu.classList.remove('is-open'); menu.setAttribute('inert', '');
      btn.setAttribute('aria-expanded', 'false'); document.body.classList.remove('menu-open');
      document.body.style.overflow = '';
      if (restore) btn.focus();
    };
    btn.addEventListener('click', () => (btn.getAttribute('aria-expanded') === 'true' ? close() : open()));
    closeBtn && closeBtn.addEventListener('click', () => close());
    menu.addEventListener('click', e => { if (e.target.closest('a[href^="#"]')) close(false); });
    menu.addEventListener('keydown', e => {
      if (e.key === 'Escape') close();
      if (e.key === 'Tab') {
        const f = focusables(); if (!f.length) return;
        const first = f[0], last = f[f.length - 1];
        if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    });
  }

  // sticky bar: po przewinięciu poza CTA hero, ukryty przy ciemnym arkuszu kontaktu (arkusze są sticky, więc liczymy z pozycji scrolla)
  const bar = document.querySelector('.sticky');
  const ctas = document.querySelector('.hero3__ctas');
  const closeSec = document.querySelector('.close3');
  if (bar && ctas) {
    const limit = () => ctas.offsetTop + ctas.offsetHeight + (ctas.offsetParent ? ctas.offsetParent.offsetTop : 0);
    const set = () => {
      const past = scrollY > limit();
      const atClose = closeSec && closeSec.getBoundingClientRect().top < innerHeight * 0.85;
      bar.classList.toggle('is-on', past && !atClose);
    };
    addEventListener('scroll', set, { passive: true }); set();
  }
}
