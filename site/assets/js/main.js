// main.js — punkt wejścia (moduły ES)
import { initNav } from './nav.js';
import { initReveal } from './reveal.js';
import { initDrawer } from './drawer.js';
import { initAccordion } from './accordion.js';
import { initMagnetic } from './magnetic.js';
import { initStack } from './stack.js';
import { initPreview } from './preview.js';

document.documentElement.classList.add('js');
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
initNav();
initReveal(reduce);
initDrawer();
initAccordion();
initStack();
initPreview();
if (!reduce) initMagnetic();
if (document.querySelector('[data-wizard]')) import('./order-form.js').then(m => m.initOrderForm());
