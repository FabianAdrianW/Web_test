// accordion.js — <details> z animacją wysokości (grid-rows); otwarte z hasha
export function initAccordion() {
  const items = document.querySelectorAll('.faq details');
  items.forEach(d => {
    d.querySelector('summary').setAttribute('aria-controls', d.querySelector('.faq__a').id);
    const sync = () => d.querySelector('summary').setAttribute('aria-expanded', d.open ? 'true' : 'false');
    sync(); d.addEventListener('toggle', sync);
  });
  const id = location.hash.slice(1);
  if (id) { const t = document.getElementById(id); if (t && t.tagName === 'DETAILS') t.open = true; }
}
