# motion — wszystkie animacje

Charakter: Opiekun (miękko, wolno, jak zasłona) + Twórca (precyzyjne zatrzymanie, bez odbić). Easing `--ease: cubic-bezier(.22,.61,.36,1)`, `--ease-out: cubic-bezier(.16,1,.3,1)`. Czasy: `--t-micro: 220ms`, `--t-in: 560ms`. Tylko transform, opacity, clip-path. Bez GSAP/Lenis (CSS + ~6 KB JS).

| Element | Wyzwalacz | Właściwości | Od → do | Czas | Easing | Opóźnienie/stagger | Reduced motion |
|---|---|---|---|---|---|---|---|
| Hero: etykieta | load | opacity, translateY | 0,16px → 1,0 | 560 | ease-out | 0 | opacity tylko |
| Hero: h1 + hasło | load | opacity, translateY (po słowach) | 0,24px → 1,0 | 640 | ease-out | 120 + 50/słowo | opacity |
| Hero: zdjęcie | load | clip-path | inset(0 0 100% 0) → inset(0) | 900 | ease | 200 | brak animacji |
| Hero: CTA + karta ceny | load | opacity, translateY | 0,16px → 1,0 | 560 | ease-out | 700 / 820 | opacity |
| Navbar → scrolled | scroll > 80 | bg, blur, height | — | 220 | ease | — | kolor |
| Navbar → hidden/visible | kierunek scrolla | translateY | 0 ↔ -100% | 320 | ease | — | brak (zawsze widoczny) |
| Wskaźnik linku | sekcja w widoku | transform, width | — | 420 | ease | — | skok |
| Menu mobilne | burger | opacity + clip-path panelu, linki translateY | 0 → 1 | 420 | ease-out | linki 40 ms | opacity |
| Burger → X | burger | rotate kresek | 0 → ±45° | 220 | ease | — | natychmiast |
| Reveal sekcji (tekst) | IO 15% | opacity, translateY | 0,20px → 1,0 | 560 | ease-out | 60 ms | widoczne od razu |
| Reveal zdjęć | IO 15% | clip-path | inset(0 0 100% 0) → inset(0) | 900 | ease | 0 | widoczne |
| Linia dachu (motyw) | IO | stroke-dashoffset | 100% → 0 | 700 | ease | 120 | narysowana |
| Count-up liczb | IO | tekst | 0 → wartość | 900 | ease-out | 80 | wartość od razu |
| Kafelek hover | pointer | translateY, shadow, img scale, tilt ≤4° | — | 420 / img 900 | ease | — | tylko cień |
| Kafelek: dach nad tytułem | hover/focus | stroke-dashoffset | 100% → 0 | 420 | ease | — | widoczny statycznie |
| Drawer | otwarcie | translateX (desktop) / translateY (mobile), backdrop opacity | 100% → 0 | 520 | ease-out | — | opacity |
| Akordeon | toggle | grid-template-rows | 0fr → 1fr | 420 | ease | — | natychmiast |
| CTA primary | pointer | translate (magnes ≤6 px), tło od kursora (scale circle) | — | 220 / 420 | ease | — | brak |
| Link | hover | background-size | 0 → 100% | 320 | ease | — | podkreślenie stałe |
| Sticky bar | hero poza widokiem | translateY | 100% → 0 | 420 | ease-out | — | opacity |
| Toast | po wysyłce | translateY, opacity | 16px,0 → 0,1 | 320 | ease-out | — | opacity |
| Przejście sekcji | IO | dach (separator SVG) rysuje się | — | 700 | ease | — | narysowany |

`prefers-reduced-motion: reduce`: globalnie `animation/transition-duration: 0.01ms` poza kolorem i opacity; klasy reveal od razu `is-in`.
