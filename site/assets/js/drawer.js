// drawer.js — szczegóły oferty w <dialog>; hash #oferta/<id>; fokus wraca na przycisk
export function initDrawer() {
  const dlg = document.getElementById('drawer');
  if (!dlg || typeof dlg.showModal !== 'function') return;
  const data = JSON.parse(document.getElementById('offer-data').textContent);
  let opener = null;
  const fill = id => {
    const o = data[id]; if (!o) return false;
    dlg.querySelector('[data-d="name"]').textContent = o.name;
    dlg.querySelector('[data-d="price"]').textContent = o.price;
    const pic = dlg.querySelector('[data-d="img"]');
    pic.innerHTML = o.picture;
    const ul = dlg.querySelector('[data-d="list"]');
    ul.innerHTML = o.details.map(d => `<li><svg viewBox="0 0 60 20" aria-hidden="true"><path d="M2 18 30 3l28 15" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg><span></span></li>`).join('');
    [...ul.querySelectorAll('span')].forEach((s, i) => (s.textContent = o.details[i]));
    dlg.querySelector('[data-d="cta"]').href = o.href;
    return true;
  };
  const open = (id, btn) => {
    if (!fill(id)) return;
    opener = btn || document.querySelector(`[data-offer="${id}"]`);
    dlg.showModal();
    document.body.style.overflow = 'hidden';
    history.replaceState(null, '', '#oferta/' + id);
    dlg.querySelector('.drawer__close').focus();
  };
  const close = () => {
    if (!dlg.open) return;
    dlg.classList.add('is-closing');
    const done = () => {
      dlg.classList.remove('is-closing'); dlg.close();
      document.body.style.overflow = '';
      history.replaceState(null, '', location.pathname + location.search + '#oferta');
      opener && opener.focus();
    };
    matchMedia('(prefers-reduced-motion: reduce)').matches ? done() : setTimeout(done, 300);
  };
  document.querySelectorAll('[data-offer]').forEach(b => b.addEventListener('click', () => open(b.dataset.offer, b)));
  dlg.querySelector('.drawer__close').addEventListener('click', close);
  dlg.addEventListener('cancel', e => { e.preventDefault(); close(); });
  dlg.addEventListener('click', e => { if (e.target === dlg) close(); });
  const m = location.hash.match(/^#oferta\/([\w-]+)/);
  if (m) setTimeout(() => open(m[1]), 300);

  // hover kafelka: tilt ≤4° tylko przy pointer:fine
  if (matchMedia('(hover:hover) and (pointer:fine)').matches && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    document.querySelectorAll('.tile').forEach(t => {
      t.addEventListener('pointermove', e => {
        const r = t.getBoundingClientRect();
        const x = (e.clientX - r.left) / r.width - 0.5, y = (e.clientY - r.top) / r.height - 0.5;
        t.style.setProperty('--ry', (x * 4).toFixed(2) + 'deg');
        t.style.setProperty('--rx', (-y * 4).toFixed(2) + 'deg');
      });
      t.addEventListener('pointerleave', () => { t.style.removeProperty('--rx'); t.style.removeProperty('--ry'); });
    });
  }
}
