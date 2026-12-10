# Perfekcyjna Czystość (Oleśnica) — strona premium

| Etap | Status | Data | Chat |
|---|---|---|---|
| 1 Ekstrakcja | done | 2026-12-10 | strona premium test |
| 2 Brand book | done | 2026-12-10 | strona premium test |
| 3 Zdjęcia Flow | done | 2026-12-10 | strona premium test |
| 4 Projekt UX/UI | done | 2026-12-10 | strona premium test |
| 5 Budowa | in-progress | 2026-12-10 | strona premium test |
| 6 Zamówienia | todo (pominięty w TEST) | | |
| 7 QA + deploy | todo | | |

## Ustalenia stałe
- Podgląd testu: https://fabianadrianw.github.io/Web_test/
- Tryb: TEST
- Hosting testu: GitHub Pages
- Repo: github.com/FabianAdrianW/Web_test (nazwa nadana przez Fabiana zamiast `test-<slug>-site`)
- Slug: perfekcyjna-czystosc
- Tryb zamówień: wycena (formularz: zakres, metraż, termin; cena „od” orientacyjna, firma potwierdza)
- Domena: brak; test na GitHub Pages, potem *.pages.dev
- Hosting docelowy: Cloudflare Pages (+ D1 + Pages Functions)
- Tryb brand booka: LITE
- Hasło: Wracasz do domu, perfekcyjnie czystego. (wybór Fabiana)
- Archetyp: Opiekun + Twórca
- Paleta: niebo #42A7F5, słońce #F5D24A, głęboki błękit #1B5E9E, jasny len #F7F5F0, granat #14263A (+ łupek #566273, mgła #DCE3EA, szyba #E8F3FD)
- Kroje: Literata 600 + Onest 400/500/600 (OFL, cyrylica)
- Logo: plakietka z FB (`brand/logo/`)
- NIE: klient nie podał zakazów (hipoteza: bez stockowych rękawic, baniek, „profesjonalnie/kompleksowo”)
- Języki: PL (domyślny), UA, EN — trzy wersje strony (`/`, `/ua/`, `/en/`), hreflang

## Decyzje (log)
- 2026-12-10 [5] v2 „Zawieszki” odrzucona (kicz: tła, zawieszki, przejścia, hero zasłania napis). v3 „warstwy”: arkusze sticky, indeks usług z podglądem, płaskie tła. Szczegóły: DESIGN.md.
- 2026-12-10 [4] Fabian odrzucił v1 („wygląda jak szablon”). Przebudowa wg generator-wizytowek: kombinacja A „Zawieszki na klamce” (rekomendowana). Szczegóły: DESIGN.md.
- 2026-12-10 [5] Trzy wersje językowe PL/UA/EN z jednego generatora (`tools/build_site.py`, teksty `design/copy.json`).
- 2026-12-10 [3] Flow: projekt „gru 10 - 16:08”, Nano Banana 3, 2K, 15 slotów × 2 warianty; wybrano 15, pobrane za zgodą Fabiana. Sceny ilustracyjne. Wideo hero pominięte (D).
- 2026-12-10 [2] Fabian: hasło „Wracasz do domu, perfekcyjnie czystego.”, kierunek moodboardu OK.
- 2026-12-10 [1] Fabian zaakceptował hipotezy (Opiekun + Twórca, wordmark, len + błękit, forma „Ty”) i dodał wersje UA i EN.
- 2026-12-10 [1] Tryb zamówień: wycena. Domena: podgląd.
- 2026-12-10 [1] Ekstrakcja z FB, Google Maps i wyszukiwarki przez Chrome Fabiana — brak strony WWW firmy.
- 2026-12-10 [2] Logo klienta z Facebooka zostaje (prośba Fabiana). Wordmark z etapu 2 odłożony do `brand/_archive/`. Paleta strony wyprowadzona z logo (niebo #42A7F5, słońce #F5D24A).
- 2026-12-10 [2] Ceny „od” z cennika firmy na FB (mieszkanie 120, dom 250, remont 50/h, biuro 100, ogród 50).

## Hipotezy otwarte
- Archetyp: Opiekun + Twórca.
- Cena mycia okien nieznana (ucięta na grafice).
- Obszar: powiat oleśnicki.

## Następny krok
- Etap 5: Fabian włącza GitHub Pages (Settings → Pages → Source: GitHub Actions), akceptacja podglądu.

## Brakujące kadry
- (brak)
