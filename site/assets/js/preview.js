// preview.js — zdjęcie usługi podąża za kursorem nad indeksem oferty (tylko pointer:fine, bez reduced-motion)
export function initPreview() {
  const list = document.querySelector('.svc-list');
  const box = document.querySelector('.preview');
  if (!list || !box || !matchMedia('(hover:hover) and (pointer:fine)').matches || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const imgs = Object.fromEntries([...box.querySelectorAll('[data-svc]')].map(el => [el.dataset.svc, el]));
  let x = 0, y = 0, tx = 0, ty = 0, raf = 0;
  const loop = () => {
    x += (tx - x) * 0.18; y += (ty - y) * 0.18;
    box.style.setProperty('--px', x + 'px'); box.style.setProperty('--py', y + 'px');
    raf = Math.abs(tx - x) + Math.abs(ty - y) > 0.5 ? requestAnimationFrame(loop) : 0;
  };
  list.addEventListener('pointermove', e => {
    const w = box.offsetWidth, h = box.offsetHeight;
    tx = Math.min(innerWidth - w - 16, e.clientX + 28); ty = Math.min(innerHeight - h - 16, Math.max(16, e.clientY - h / 2));
    if (!raf) raf = requestAnimationFrame(loop);
  });
  list.querySelectorAll('.svc').forEach(s => {
    const sum = s.querySelector('summary');
    sum.addEventListener('pointerenter', () => {
      Object.values(imgs).forEach(i => i.classList.toggle('is-on', i === imgs[s.dataset.svc]));
      box.classList.add('is-on');
    });
    sum.addEventListener('pointerleave', () => box.classList.remove('is-on'));
  });
  list.addEventListener('pointerleave', () => box.classList.remove('is-on'));
}
