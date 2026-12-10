# Log testu skilla `strona-premium`

## Etap 1 — 2026-12-10
- Zadziałało: Chrome na FB (get_page_text zwraca pustkę → `innerText` z `[role=main]` przez javascript_tool działa); Google Maps: lista konkurencji z `[role=feed] a.hfpxzc`, opinie z `div.jftiEf .wiI7pd`.
- Zacięło się: FB przy pierwszym `get_page_text` zwraca tylko licznik powiadomień (strona się jeszcze renderowała). Posty FB mają tekst lokalizacji pocięty znakami zerowej szerokości → filtrować linie. Okno Messengera użytkownika wchodzi do wyników `div[dir=auto]` → zawężać do `[role=main]`.
- zlotafirma.pl: URL z wyników Google daje 404 (WebFetch i Chrome).
- Repo puste bez commitów — klon działa, ale `git log` daje fatal (normalne).
- Do poprawy w instrukcji: dopisać gotowe selektory FB/Maps do etapu 1; pytania startowe (tryb zamówień, domena, zakazy) w trybie TEST zadawać razem z punktem akceptacji, gdy Fabian dał już linki i repo.
- Czas: ~15 min.

## Etap 2 — 2026-12-10
- Zadziałało: fonty z npm @fontsource (OFL, z cyrylicą) osadzane base64; moodboard i brand book z jednego configu (tools/*.py), PDF przez Playwright (2 strony moodboardu OK).
- Zacięło się: Fabian w trakcie zmienił decyzję o logo (wziąć z FB) → wordmark do archiwum, paleta przeliczona z logo. Pobranie obrazu z FB: javascript_tool blokuje zwrot base64 i URL z query → zadziałało: fetch w karcie + <a download> → Pobrane → device_stage_files.
- Grafika cennika na FB jest kwadratowym kadrem dłuższego plakatu: cena mycia okien ucięta.
- Do poprawy w instrukcji: w etapie 1 od razu przejrzeć zakładkę Zdjęcia na FB (cennik, logo, realizacje) i zapytać, czy logo klienta zostaje; dopisać metodę pobierania obrazów z FB.
- Czas: ~25 min.
