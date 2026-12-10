# components — anatomia, stany, ARIA

Tokeny: `site/assets/css/tokens.css` (z `brandbook.config.json`). Radius 3px. Fokus: `outline 2px var(--accent)`, offset 3px.

## Navbar (`.nav`)
Anatomia: logo-plakietka 40 px + nazwa (Literata) · linki sekcji · przełącznik PL/UA/EN · CTA „Wyceń sprzątanie” · burger (<1024).
Stany: `top` (przezroczysty nad hero) · `scrolled` (>80 px: wysokość 64→56, `backdrop-filter: blur(14px)`, tło paper 85%, linia 1 px) · `hidden` (scroll w dół >240 px: translateY(-100%)) · `menu-open`.
Aktywny link: przesuwany wskaźnik (`.nav__ind`, transform + width) wg sekcji w widoku.
ARIA: `<nav aria-label>`; burger `<button aria-expanded aria-controls="menu">`; panel `role="dialog" aria-modal="true"`, focus trap, Esc, przywrócenie fokusu. Przełącznik języka: `<a hreflang lang>` z `aria-current="true"` dla bieżącego.
Mobile: pełnoekranowy panel granatowy, linki stagger 40 ms, burger → X (dwie kreski rotate).

## Kafelek oferty (`.tile`)
Anatomia: zdjęcie 4:5 w masce · linia dachu (ukryta) · nazwa (h3) · krótko (≤12 słów) · cena „od” · przycisk „Szczegóły”.
Stany: default · hover (`pointer:fine`): translateY(-4px), cień, zdjęcie scale(1.04), dach rysuje się nad tytułem, tilt ≤4° · focus-visible = hover · active: translateY(-1px).
Cały kafelek nie jest linkiem; przycisk „Szczegóły” otwiera drawer (`aria-haspopup="dialog" aria-controls="drawer"`).

## Drawer (`.drawer`)
`<dialog>` z `showModal()`; desktop: z prawej 480 px; mobile (<614 px): bottom sheet 88 svh z uchwytem.
Treść: zdjęcie, nazwa, cena, lista szczegółów (ikona dachu jako punktor), CTA „Wyceń tę usługę” → `zamow.html?usluga=<id>`.
Zamykanie: Esc, klik w tło, przycisk X. Fokus wraca na przycisk. URL: `#oferta/<id>` (otwarcie z hasha przy wejściu).
Stany: closed · opening (translateX 100%→0 / translateY 100%→0, 520 ms) · open · closing.

## Akordeon (`.faq details`)
`<details><summary>` + `.faq__a` z `grid-template-rows: 0fr→1fr` (420 ms). Ikona plus → minus (dach obrócony). Stany: closed/open/hover/focus-visible.

## Przyciski
- `.btn--primary`: tło accent, biały tekst; hover: tło wypełniane od strony kursora (`--x`), magnetyzm ≤6 px (`pointer:fine`); active scale(.98); disabled 50% + `aria-disabled`; loading: spinner (border) + tekst „Wysyłanie…”.
- `.btn--secondary`: obrys 1 px ink, hover tło surface.
- `.link`: podkreślenie rysowane od lewej (`background-size 0→100%`).
Min. wysokość 48 px (44 na mobile minimum).

## Sticky bar (mobile, <1024)
Pojawia się po wyjściu hero z widoku (IntersectionObserver). Dwa przyciski: „Wyceń” (primary) / „Zadzwoń” (secondary). `padding-bottom: env(safe-area-inset-bottom)`. Ukryty, gdy widać sekcję CTA końcowe (nie dubluje akcji).

## Kroki formularza (`.wizard`)
Pasek postępu (4 segmenty, `aria-valuenow`), fieldset na krok, `legend`, maks. 6 pól. Walidacja inline na blur i przy „Dalej”, błąd pod polem (`aria-describedby`, `aria-invalid`), fokus na pierwszy błąd. Szkic w `sessionStorage` (try/catch). Podsumowanie z ceną orientacyjną liczoną z `data-price` (serwer liczy osobno, etap 6). Honeypot `company`. Miejsce na Turnstile (`.cf-turnstile`, puste w teście).
Stany wysyłki: sending (przycisk zablokowany) · success (toast + panel „Dziękujemy”) · 404 → panel „Formularz w budowie” · błąd sieci → komunikat, dane zostają.

## Toast (`.toast`)
`role="status" aria-live="polite"`, dół ekranu, 4 s, wjazd translateY.

## Stopka
Granat. Logo + hasło · Kontakt (tel, mail, obszar) · Na stronie (kotwice) · Język. Linia prawna + „Zdjęcia: sceny ilustracyjne.” + polityka.
