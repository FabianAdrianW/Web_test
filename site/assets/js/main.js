// main.js — punkt wejścia (moduły ES)
import { initNav } from './nav.js';
import { initReveal } from './reveal.js';
import { initDrawer } from './drawer.js';
import { initAccordion } from './accordion.js';
import { initMagnetic } from './magnetic.js';

document.documentElement.classList.add('js');
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
initNav();
initReveal(reduce);
initDrawer();
initAccordion();
if (!reduce) initMagnetic();
if (document.querySelector('[data-wizard]')) import('./order-form.js').then(m => m.initOrderForm());
