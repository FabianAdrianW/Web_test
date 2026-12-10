// reveal.js — jeden IntersectionObserver: reveal, zasłona, dach, count-up
export function initReveal(reduce) {
  const els = document.querySelectorAll('[data-reveal],[data-curtain],[data-draw],[data-count],.steps');
  if (reduce || !('IntersectionObserver' in window)) {
    els.forEach(el => el.classList.add('is-in'));
    return;
  }
  const io = new IntersectionObserver(es => {
    es.forEach(e => {
      if (!e.isIntersecting) return;
      const el = e.target;
      el.classList.add('is-in');
      if (el.hasAttribute('data-count')) countUp(el);
      io.unobserve(el);
    });
  }, { rootMargin: '0px 0px -12% 0px', threshold: 0.12 });
  els.forEach(el => io.observe(el));
}
function countUp(el) {
  const target = el.getAttribute('data-count');
  const m = target.match(/^(\d+)([.,](\d+))?(.*)$/);
  if (!m) return;
  const end = parseFloat(m[1] + (m[3] ? '.' + m[3] : ''));
  const dec = m[3] ? m[3].length : 0, sep = m[2] ? m[2][0] : '', suf = m[4] || '';
  const t0 = performance.now(), dur = 900;
  const step = t => {
    const p = Math.min(1, (t - t0) / dur), k = 1 - Math.pow(1 - p, 3);
    let v = (end * k).toFixed(dec);
    if (sep) v = v.replace('.', sep);
    el.textContent = v + suf;
    if (p < 1) requestAnimationFrame(step); else el.textContent = target;
  };
  requestAnimationFrame(step);
}
