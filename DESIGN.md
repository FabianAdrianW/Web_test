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

## Kierunek v3 „warstwy” (2026-12-10, po odrzuceniu v2 „Zawieszki” jako kiczu)
Fabian: elementy mają wyglądać jak dopracowane przez profesjonalnego designera, przejścia estetyczne, strona nie statyczna. Wybrana rekomendacja „warstwy”.
| Oś | Wybór |
|---|---|
| Układ | arkusze sekcji nasuwające się przy przewijaniu (sticky stacking, zaokrąglone górne rogi, miękki cień); każda sekcja z własnym wcięciem |
| Typografia | Literata 600 (duże nagłówki, ciasny tracking) + Onest |
| Kolor | płaskie arkusze: jasny len → biel → bardzo jasny błękit → granat kontaktu; akcja #1B5E9E, akcent żółty z logo tylko w cienkich liniach i gwiazdkach |
| Hero | nagłówek w całości nad zdjęciem (bez nachodzenia), szerokie zdjęcie 21:9 wysunięte do prawej krawędzi, chip „5,0 w Google” w stylu matowego szkła |
| Sygnatura | indeks usług: duże wiersze z ceną, zdjęcie usługi płynie przy kursorze, rozwinięcie szczegółów w wierszu |
Złamana konwencja: oferta jako indeks (lista z ceną i podglądem), nie siatka kart.

Ruch (wszystko sterowane scrollem, wyłączane przy reduced-motion): arkusz pod spodem lekko się pomniejsza i przygasa (`animation-timeline: view()`), zdjęcie hero osiada ze skali 1,07, linia postępu kroków wypełnia się. Hover: podgląd zdjęcia w ofercie, przyciski (magnes, wypełnienie).
Usunięte z v2: tekstury lnu, zawieszki, kontur domu, przejścia dach/fala/ząbki, taśma, efekt szyby.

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
