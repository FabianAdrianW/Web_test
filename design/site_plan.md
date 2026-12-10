# site_plan — Perfekcyjna Czystość

Rodzaj: usługa lokalna (sprzątanie domów). Główne działanie: **Wyceń sprzątanie** (→ /zamow). Drugie: **Zadzwoń** (`tel:+48577313847`).
Strony × 3 języki: `/`, `/zamow.html`, `/polityka-prywatnosci.html`, `/404.html`; `/ua/…`, `/en/…` (te same pliki). `hreflang` pl/uk/en + x-default.
Uzgodnienie z Taste: h1 nazywa kategorię i miejsce („Sprzątanie mieszkań i domów w Oleśnicy”), hasło marki jest dużym wierszem pod h1 (nie h1).

| # | Sekcja | Cel | Nagłówek | Zdanie | CTA | Slot zdjęcia | Technika kompozycji | Efekt ruchu | Progresywne odsłanianie |
|---|---|---|---|---|---|---|---|---|---|
| 1 | hero | co, gdzie, cena | h1 + hasło | lead (17 słów) | Wyceń / Zadzwoń | hero-desktop, hero-mobile | tekst 2–6, zdjęcie 7–bleed-right, karta „od 120 zł” nachodzi na zdjęcie | sekwencja wejścia ≤1,2 s, zdjęcie zasłoną | — |
| 2 | dowód | zaufanie | (sr-only) „Liczby” | 4 liczby | — | — | pasek przesunięty, start w kol. 3, linia dachu nad liczbami | count-up, rysowanie dachu | — |
| 3 | oferta | wybór usługi | Co posprzątamy | ceny „od” | Szczegóły → drawer, Wyceń tę usługę | offer-* | nagłówek wysunięty (kol. 1–5), siatka: kafelek 1 duży (6 kol. × 2 rzędy), reszta 3 kol. | hover lift + zoom 1.04 + dach nad tytułem, reveal stagger | drawer (desktop prawy, mobile bottom sheet), hash `#oferta/<id>` |
| 4 | proces | jak to działa | Cztery kroki do czystego domu | — | — | process-02 | zdjęcie bleed-left (kol. full–6), oś kroków kol. 8–12 | linia osi rysuje się, stagger kroków | — |
| 5 | o nas | ludzie | Yuliia i jej ekipa | lead | — | about-01, about-02 | szerokie zdjęcie kol. 1–9 ze spadem w lewo, karta tekstu nachodzi (kol. 7–12, -96 px) | zasłona na zdjęciu, karta wjeżdża | — |
| 6 | opinie | dowód | Ocena 5,0 z 21 opinii | 3 cytaty | Zobacz opinie w Google | — | jedyna sekcja wyśrodkowana; karty o różnych szerokościach | stagger | długie cytaty skrócone, bez rozwijania |
| 7 | FAQ | obiekcje | Pytania o sprzątanie | — | — | — | nagłówek sticky kol. 1–4, akordeon kol. 6–12 | grid-rows 0fr→1fr | akordeon `<details>` |
| 8 | CTA końcowe | konwersja | Wycena sprzątania w jednej wiadomości | lead | Wyceń / Zadzwoń | cta-bg | pełnoekranowe zdjęcie, treść w lewym dolnym rogu na granacie | zasłona, przyciski magnetyczne | — |
| 9 | stopka | dane | — | hasło | tel, mail | — | 4 kolumny, granat | podkreślenia rysowane | — |
| W | /zamow | wycena | Wycena sprzątania | 4 kroki | Dalej / Wyślij | process-01 (boczny) | formularz kol. 2–8, podsumowanie sticky kol. 9–12 | pasek postępu | kroki formularza |

Rytm pionowy (desktop): hero → 96 → dowód → 160 → oferta → 120 → proces → 160 → o nas → 96 → opinie → 120 → FAQ → 0 → CTA (pełny spad).
Wcięcia L/P: 2/bleed · 3/3 · 1/1 · bleed/1 · bleed/1+karta · środek · 1/1 · pełny — nigdy 3× to samo.
