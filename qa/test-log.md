# Log testu skilla `strona-premium`

## Etap 1 — 2026-12-10
- Zadziałało: Chrome na FB (get_page_text zwraca pustkę → `innerText` z `[role=main]` przez javascript_tool działa); Google Maps: lista konkurencji z `[role=feed] a.hfpxzc`, opinie z `div.jftiEf .wiI7pd`.
- Zacięło się: FB przy pierwszym `get_page_text` zwraca tylko licznik powiadomień (strona się jeszcze renderowała). Posty FB mają tekst lokalizacji pocięty znakami zerowej szerokości → filtrować linie. Okno Messengera użytkownika wchodzi do wyników `div[dir=auto]` → zawężać do `[role=main]`.
- zlotafirma.pl: URL z wyników Google daje 404 (WebFetch i Chrome).
- Repo puste bez commitów — klon działa, ale `git log` daje fatal (normalne).
- Do poprawy w instrukcji: dopisać gotowe selektory FB/Maps do etapu 1; pytania startowe (tryb zamówień, domena, zakazy) w trybie TEST zadawać razem z punktem akceptacji, gdy Fabian dał już linki i repo.
- Czas: ~15 min.
