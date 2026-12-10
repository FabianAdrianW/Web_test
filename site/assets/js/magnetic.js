// magnetic.js — magnetyczny hover (≤6 px) i tło wypełniane od kursora, tylko pointer:fine
export function initMagnetic() {
  if (!matchMedia('(hover:hover) and (pointer:fine)').matches) return;
  document.querySelectorAll('.btn--primary').forEach(b => {
    b.addEventListener('pointerenter', e => setXY(b, e));
    b.addEventListener('pointermove', e => {
      const r = b.getBoundingClientRect();
      const dx = (e.clientX - r.left - r.width / 2) / (r.width / 2);
      const dy = (e.clientY - r.top - r.height / 2) / (r.height / 2);
      b.style.transform = `translate(${(dx * 6).toFixed(1)}px, ${(dy * 4).toFixed(1)}px)`;
    });
    b.addEventListener('pointerleave', e => { setXY(b, e); b.style.transform = ''; });
  });
}
function setXY(b, e) {
  const r = b.getBoundingClientRect();
  b.style.setProperty('--x', e.clientX - r.left + 'px');
  b.style.setProperty('--y', e.clientY - r.top + 'px');
}
