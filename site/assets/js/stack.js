// stack.js — arkusze sticky: wysoki arkusz przewija się do końca i dopiero wtedy przykleja (top = 100svh − wysokość)
export function initStack() {
  const sheets = [...document.querySelectorAll('.sheet')];
  if (!sheets.length) return;
  const set = () => sheets.forEach(s => s.style.setProperty('--stick', Math.min(0, innerHeight - s.offsetHeight) + 'px'));
  set();
  addEventListener('resize', set, { passive: true });
  if ('ResizeObserver' in window) { const ro = new ResizeObserver(set); sheets.forEach(s => ro.observe(s)); }
}
