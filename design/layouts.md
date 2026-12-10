# layouts — kolumny na 1440 / 1024 / 768 / 375

Siatka: `grid-template-columns: [full-start] minmax(var(--gutter),1fr) [content-start] repeat(12, minmax(0, var(--col))) [content-end] minmax(var(--gutter),1fr) [full-end]`; `--col` = (1200 px·z)/12. Klasy: `.bleed-right` (c-start+N → full-end), `.bleed-left`, `.offset-N`, `.overlap-card`.
Progi (×0,8 wg web-build-standards): 614 px (≈768), 819 px (≈1024), 1152 px (≈1440).

| Sekcja | 1440 | 1024 | 768 | 375 | Łamanie osi |
|---|---|---|---|---|---|
| hero | tekst 1–6 (start kol. 2 przez padding), zdjęcie 7→full-end (bleed-right), karta ceny na krawędzi zdjęcia (kol. 6–8, nachodzi) | tekst 1–7, zdjęcie 7→full | tekst full, zdjęcie 4:5 pod tekstem, spad prawy | zdjęcie 4:5 full-bleed u góry, tekst z wcięciem 20 px, karta ceny nachodzi na dół zdjęcia | spad prawy + karta |
| dowód | 4 liczby w kol. 3–12, linia dachu nad każdą | 3–12 | 2×2, kol. 1–12 | 2×2 | start od kol. 3 |
| oferta | nagłówek 1–5 (wysunięty o kolumnę względem siatki kafelków 2–12), kafelki: #1 6 kol. × 2 rzędy, #2–#5 3 kol., #6 6 kol. poziomy | 2 kolumny, #1 pełny | 2 kolumny | 1 kolumna, kafelki naprzemiennie 100% / 88% szerokości (wcięcie lewe/prawe) | nagłówek wysunięty, nierówne kafelki |
| proces | zdjęcie full-start→kol. 6 (bleed-left, 4:5), oś kroków kol. 8–12 | zdjęcie →6, oś 7–12 | zdjęcie full, oś pod spodem | zdjęcie full-bleed 3:2, oś z wcięciem | spad lewy |
| o nas | zdjęcie full-start→kol. 9 (3:2), karta tekstu kol. 8–12 nachodzi -96 px w pionie i 1 kol. w poziomie; drugie zdjęcie (about-02) kol. 10–12 pod kartą | jak 1440, karta 7–12 | zdjęcie full, karta nachodzi -48 px, wcięcie 24 px | zdjęcie full-bleed, karta -32 px, marginesy 16/24 | karta na zdjęciu |
| opinie | wyśrodkowany nagłówek kol. 3–10; 3 karty: 4/5/3 kol. (różne szerokości) | 3 karty po 4 | 1 kolumna | 1 kolumna | jedyne wyśrodkowanie |
| FAQ | nagłówek sticky kol. 1–4, akordeon 6–12 | 1–4 / 5–12 | stack | stack | wąski + szeroki |
| CTA końcowe | zdjęcie 21:9 full-bleed, treść w lewym dolnym rogu kol. 1–6 na panelu granatowym | jak 1440 | panel pod zdjęciem | zdjęcie 4:3 + panel | pełny spad |
| stopka | 4 kolumny | 2×2 | 2×2 | 1 kolumna | — |
| /zamow | formularz kol. 2–8, podsumowanie sticky 9–12 | 1–8 / 9–12 | stack, podsumowanie pod | stack | — |
