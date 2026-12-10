# design.md — Perfekcyjna Czystość

Źródło prawdy dla etapów 3–7. Tokeny w `brandbook.config.json`.

## Wygląd
- Tło strony: Jasny len `#F7F5F0`. Sekcje „oddechu”: Szyba `#E8F3FD`. Jedna sekcja ciemna (CTA końcowe): Granat nocny `#14263A`.
- Tekst: Granat nocny `#14263A` (14,1:1 na lnie). Tekst pomocniczy: Łupek `#566273` (5,7:1).
- Akcja (przyciski, linki): Głęboki błękit `#1B5E9E` (6,1:1 na lnie, biały tekst na nim 6,7:1).
- Niebo `#42A7F5`: tylko duże powierzchnie i grafika; tekst na niebie zawsze granatowy (5,9:1), nigdy biały (2,6:1).
- Słońce `#F5D24A`: motyw dachu, podkreślenia, gwiazdki ocen, rekwizyt w zdjęciach. Tekst na słońcu granatowy (10,4:1). Słońce nigdy jako kolor tekstu na jasnym tle.
- Kroje: Literata 600 (nagłówki), Onest 400/500/600 (tekst, UI). OFL 1.1. Subsety latin, latin-ext, cyrillic (wersja UA).
- Radius 3px wszędzie. Linie 1px `#DCE3EA`. Cienie tylko na podniesionym kafelku: `0 18px 40px -24px rgba(20,38,58,.35)`.
- Logo: okrągła plakietka z FB (min. 40 px) + nazwa tekstem Literata. Nie przerysowujemy, nie zmieniamy kolorów, nie kładziemy na zdjęciu bez tła.

## Motyw
Żółta linia dachu z logo (kąt rozwarty). Miejsca: nad etykietą sekcji, rysowanie przy wejściu sekcji, strzałka/hover kafelka (dach „wskakuje” nad tytuł), separator sekcji, favicon. Nowe dekoracje tylko z tego motywu.

## Kompozycja
Siatka 12 kolumn, łamana. Wzorzec przesunięć: `2-6 / 7-bleed` · `bleed-6 / 8-12` · karta `3-11` nachodzi na zdjęcie · `1-5 / 6-bleed`. Spady naprzemiennie. Maks. 2 sekcje pod rząd z tym samym wcięciem. Maks. 1 sekcja wyśrodkowana. Rytm pionowy 96 / 160 / 120 px (mobile ~60%).

## Ruch (gramatyka)
Charakter: Opiekun = miękko i wolno, jak odsłanianie zasłony; Twórca = precyzyjne zatrzymanie, zero odbić.
- Czasy: wejścia 450–650 ms, mikrointerakcje 220 ms.
- Easing: `cubic-bezier(.22,.61,.36,1)`; wyjścia `cubic-bezier(.16,1,.3,1)`.
- Zdjęcia: `clip-path: inset(0 0 100% 0)` → `inset(0)` (zasłona z góry). Tekst: opacity + translateY 20px, stagger 60 ms.
- Unikać: bounce, obrotów, parallaxu > 0.15, animacji > 900 ms.
- `prefers-reduced-motion`: tylko zmiany koloru i opacity.

## Dostępność
WCAG 2.1 AA. Focus: obrys 2px Głęboki błękit + offset 3px. Cele dotykowe ≥ 44px. Język strony w `lang` (pl, uk, en) i `hreflang`.

## Decyzje
| Decyzja | Powód |
|---|---|
| Logo klienta zostaje | Prośba Fabiana; rozpoznawalne z FB i Google. |
| Paleta z logo + jasny len | Spójność z logo, a len zabiera „sterylny” charakter czystego błękitu. |
| Literata + Onest | Cyrylica dla wersji UA, ciepły szeryf (Opiekun), czytelny grotesk (Twórca). |
| Żółta ściereczka w kadrach | Kolor domu z logo, łączy zdjęcia AI z marką. |
| Ceny „od” z cennika FB | Dane firmy (S), nie szacunek. |
