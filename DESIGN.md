# DESIGN.md — Perfekcyjna Czystość (Oleśnica)

Podmiot: sprzątanie mieszkań, domów, biur, po remoncie, ogród; JDG Yuliia Vulko. Cel: wycena online + telefon. Języki PL / UA / EN.

## Wywołane skille
strona-premium (router), chrome-browser, brand-book, humanizer, design-taste-frontend (copy-lint, lista zakazana), web-build-standards (skala 80%, a11y, SEO), wizytowka-bez-slopu i generator-wizytowek (silnik oryginalności, łamanie schematów). ui-ux-pro-max: pominięty, system wizualny wynika z brand booka (decyzja D).

## Ziarna
1. Żółty dom z logo (kontur dachu) → linia → rysunek planu → dach jako motyw krawędzi i rysowania.
2. Opinie: „lśni”, „okna nigdy tak czyste”, „piekarnik jak nowy” → szyba → przecieranie → efekt „zaparowana szyba przecierana raz”.
3. Hotelowa zawieszka „proszę posprzątać” → oferta jako zawieszki na klamkach.
4. Trzy języki (PL/UA/EN) → trzy wersje strony.
5. Cennik firmy z FB (od 120 zł) → cena na zawieszce przy zdjęciu w hero.
6. Własny sprzęt → taśma ściereczki przecinająca sekcje.

## Kombinacja (A „Zawieszki na klamce”, wybór Fabiana: rekomendowana)
| Oś | Wybór |
|---|---|
| Układ | obiekty z domeny: zawieszki na klamkach + jedna historia wizyty |
| Typografia | szeryf redakcyjny Literata 600 + Onest |
| Kolor | z logo: niebo #42A7F5, słońce #F5D24A; tekst granat #14263A, akcja #1B5E9E, tło len #F7F5F0 |
| Hero | zdjęcie z gigantycznym nagłówkiem + przecierana szyba |
| Sygnatura | żółta ściereczka raz przeciera zaparowaną szybę w hero; zawieszki z ceną |
Złamana konwencja branży: oferta nie jest siatką kart z ikonami, tylko zawieszkami „proszę posprzątać” o różnych szerokościach i obrotach.

## Łamanie schematów (test 5.10)
- Każda sekcja ma własne wcięcia (hero 9vw, oferta 14vw/6vw, proces spad lewy, o nas spad prawy, opinie 20vw, FAQ 7vw, CTA 12vw).
- Nakładanie: zawieszka z ceną zwisa z hero na ofertę; oferta wchodzi na hero (-2,5rem) dachem; proces wchodzi na ofertę falą (-3,5rem); taśma ściereczki przecina granicę proces/o nas; karta „Yuliia i jej ekipa” wisi poniżej zdjęcia.
- Kształtne przejścia (3): dach (clip-path), fala przetarcia (mask SVG), ząbki ściereczki (mask SVG).
- Skala: gigantyczny kontur domu z logo przycięty prawą krawędzią w ofercie; nagłówek hero do 6,1rem.
- Grafiki tła (≥3): len proceduralny (oferta), smugi światła z okna (proces), linie rzutu mieszkania (o nas), ciemny len (CTA). Wszystkie proceduralne/SVG, abstrakcyjne.
- Ruch: jedna scena na starcie (przecieranie szyby 1,7 s). Bez wjeżdżania sekcji. Hover tylko na przyciskach.

## Tokeny
Z `brand/brandbook.config.json` → `site/assets/css/tokens.css` (jasny + ciemny). Radius 3px, zawieszki 2,2rem u góry.

## CTA
Navbar: telefon (ikona; numer przy ≥1400px) + „Wyceń sprzątanie”. Hero: Wyceń + telefon. Oferta: ostatnia zawieszka (ciemna) = CTA. Proces/O nas: taśma. CTA końcowe: duży numer + Wyceń. Telefon: sticky bar po hero.

## Zdjęcia i grafiki
- Logo: klient (Facebook), plakietka 960 px.
- Zdjęcia: Google Flow (Nano Banana 3), sceny ilustracyjne z fikcyjnymi osobami, adnotacja w stopce. Uwaga: generator-wizytowek zakazuje AI dla ludzi i wnętrz; strona-premium (etap 3) zakłada Flow. W teście zostaje Flow; przed produkcją do decyzji: zdjęcia realizacji klientki z FB (po zgodzie) lub sesja.
- Generowane proceduralnie: `bg-linen*.webp`, `bg-cloth.webp` (numpy), SVG dachu, fali, ząbków, planu.

## Odstępstwa od briefu strona-premium (decyzje Fabiana z 2026-12-10)
- Navbar: stała wysokość, przy scrollu tylko cień (bez chowania i zwężania) — zasada generator-wizytowek.
- Bez reveal sekcji i count-up; bez strzałek w przyciskach i etykiet wersalikami.
- Oferta: zawieszki zamiast kafelków; szczegóły nadal w drawerze („Pełna lista”), 3 kluczowe punkty widoczne bez klikania.

## Do uzupełnienia
NIP, cena mycia okien, potwierdzenie cen i godzin, zgoda na zdjęcia realizacji, wektorowe logo, podpis „Strona: Adrian Wojtasik” (TODO).
