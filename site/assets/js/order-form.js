// order-form.js — wycena w 4 krokach: walidacja inline, szkic w sessionStorage, podsumowanie, wysyłka do /api/orders
export function initOrderForm() {
  const form = document.querySelector('[data-wizard]');
  const T = JSON.parse(document.getElementById('form-i18n').textContent);
  const steps = [...form.querySelectorAll('.fs')];
  const bars = [...document.querySelectorAll('.progress span')];
  const label = document.querySelector('.progress-label');
  const prev = form.querySelector('[data-prev]');
  const next = form.querySelector('[data-next]');
  const send = form.querySelector('[data-send]');
  const panel = document.querySelector('[data-result]');
  const KEY = 'pc-quote-draft';
  let cur = 0;

  // data min = jutro
  const dateIn = form.elements.date;
  if (dateIn) { const t = new Date(); t.setDate(t.getDate() + 1); dateIn.min = t.toISOString().slice(0, 10); }

  // szkic
  try {
    const d = JSON.parse(sessionStorage.getItem(KEY) || 'null');
    if (d) Object.entries(d).forEach(([k, v]) => {
      const els = form.querySelectorAll(`[name="${k}"]`);
      els.forEach(el => {
        if (el.type === 'radio') el.checked = el.value === v;
        else if (el.type === 'checkbox') el.checked = Array.isArray(v) ? v.includes(el.value) : !!v;
        else el.value = v;
      });
    });
  } catch (e) { /* storage niedostępny */ }
  const params = new URLSearchParams(location.search);
  const pre = params.get('usluga');
  if (pre) { const r = form.querySelector(`[name="service"][value="${pre}"]`); if (r) r.checked = true; }

  const data = () => {
    const o = {};
    new FormData(form).forEach((v, k) => {
      if (k === 'extras') (o[k] = o[k] || []).push(v); else o[k] = v;
    });
    return o;
  };
  const save = () => { try { const d = data(); delete d.consent; sessionStorage.setItem(KEY, JSON.stringify(d)); } catch (e) {} };
  form.addEventListener('input', () => { save(); summary(); });
  form.addEventListener('change', () => { save(); summary(); });

  const setErr = (el, msg) => {
    const box = document.getElementById(el.getAttribute('aria-describedby')?.split(' ').find(id => id.startsWith('e-')) || '');
    if (msg) { el.setAttribute('aria-invalid', 'true'); if (box) box.textContent = msg; }
    else { el.removeAttribute('aria-invalid'); if (box) box.textContent = ''; }
  };
  const check = el => {
    const v = (el.value || '').trim();
    let m = '';
    if (el.name === 'service') {
      const any = form.querySelector('[name="service"]:checked');
      const box = document.getElementById('e-service');
      box.textContent = any ? '' : T.err.service;
      return !!any;
    }
    if (el.required && el.type === 'checkbox' && !el.checked) m = el.name === 'consent' ? T.err.consent : T.err.required;
    else if (el.required && !v) m = T.err.required;
    else if (el.name === 'area' && v && (+v < 10 || +v > 1000)) m = T.err.area;
    else if (el.name === 'phone' && v && v.replace(/\D/g, '').length < 9) m = T.err.phone;
    else if (el.name === 'email' && v && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v)) m = T.err.email;
    else if (el.name === 'date' && v && el.min && v < el.min) m = T.err.date;
    setErr(el, m);
    return !m;
  };
  form.addEventListener('focusout', e => { if (e.target.matches('.input,.select,.textarea')) check(e.target); });

  const validStep = i => {
    const fs = steps[i];
    let ok = true, firstBad = null;
    if (fs.querySelector('[name="service"]') && !check(fs.querySelector('[name="service"]'))) { ok = false; firstBad = fs.querySelector('[name="service"]'); }
    fs.querySelectorAll('.input,.select,.textarea,[name="consent"]').forEach(el => {
      if (!check(el)) { ok = false; firstBad = firstBad || el; }
    });
    if (firstBad) firstBad.focus();
    return ok;
  };

  const show = i => {
    cur = i;
    steps.forEach((s, k) => (s.hidden = k !== i));
    bars.forEach((b, k) => b.classList.toggle('is-done', k <= i));
    document.querySelector('.progress').setAttribute('aria-valuenow', String(i + 1));
    label.textContent = `${T.step} ${i + 1} ${T.of} ${steps.length}: ${T.steps[i]}`;
    prev.hidden = i === 0;
    next.hidden = i === steps.length - 1;
    send.hidden = i !== steps.length - 1;
  };
  next.addEventListener('click', () => {
    if (!validStep(cur)) return;
    show(cur + 1);
    steps[cur].querySelector('legend').focus();
  });
  prev.addEventListener('click', () => { show(cur - 1); steps[cur].querySelector('legend').focus(); });

  // podsumowanie (cena orientacyjna; serwer liczy osobno w etapie 6)
  const sumEl = document.querySelector('[data-summary]');
  const summary = () => {
    if (!sumEl) return;
    const d = data();
    const svc = form.querySelector('[name="service"]:checked');
    const set = (k, v) => { const el = sumEl.querySelector(`[data-s="${k}"]`); if (el) el.textContent = v || '—'; };
    set('service', svc ? svc.dataset.name : '');
    set('area', d.area ? d.area + ' m²' : '');
    set('date', d.date || '');
    set('time', d.time ? form.querySelector(`[name="time"] option[value="${d.time}"]`)?.textContent : '');
    set('extras', (d.extras || []).map(x => form.querySelector(`[name="extras"][value="${x}"]`)?.dataset.name).join(', '));
    const p = svc && svc.dataset.price ? `${svc.dataset.price} ${svc.dataset.unit}` : (svc ? svc.dataset.unit : '');
    set('price', p ? (svc.dataset.price ? `${T.estimate} ${p}` : p) : '');
  };
  summary();
  show(0);

  // wysyłka
  const toast = msg => {
    const t = document.querySelector('.toast');
    if (!t) return;
    t.textContent = msg; t.classList.add('is-on');
    setTimeout(() => t.classList.remove('is-on'), 4000);
  };
  form.addEventListener('submit', async e => {
    e.preventDefault();
    if (!validStep(cur)) return;
    if (form.elements.company && form.elements.company.value) return; // honeypot
    const label0 = send.innerHTML;
    send.setAttribute('aria-disabled', 'true'); send.disabled = true;
    send.innerHTML = `<span class="spin" aria-hidden="true"></span>${T.sending}`;
    const err = form.querySelector('[data-neterr]');
    err.textContent = '';
    try {
      const body = data(); body.lang = document.documentElement.lang; body.source = location.pathname;
      const r = await fetch(form.getAttribute('action'), { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
      if (r.status === 404 || r.status === 405) {
        panel.innerHTML = `<div class="notice" role="status"><h2>${T.build_title}</h2><p>${T.build_text}</p></div>`;
        panel.hidden = false; panel.querySelector('h2').setAttribute('tabindex', '-1'); panel.querySelector('h2').focus();
      } else if (r.ok) {
        try { sessionStorage.removeItem(KEY); } catch (x) {}
        form.hidden = true;
        panel.innerHTML = `<div class="notice" role="status"><h2 tabindex="-1">${T.ok_title}</h2><p>${T.ok_text}</p></div>`;
        panel.hidden = false; panel.querySelector('h2').focus();
        toast(T.ok_title);
      } else throw new Error('http ' + r.status);
    } catch (x) {
      err.textContent = T.err_net;
    } finally {
      send.innerHTML = label0; send.removeAttribute('aria-disabled'); send.disabled = false;
    }
  });
}
