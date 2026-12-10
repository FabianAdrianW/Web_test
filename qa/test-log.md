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

## Etap 3 — 2026-12-10
- Zadziałało: labs.google/fx/tools/flow przekierowuje na flow.google.com; tryb Obraz, Nano Banana 3, 2K, 0 punktów; kolejka wielu promptów naraz (Enter); proporcje 16:9 / 4:5 / 3:2 / 21:9 w menu. Pobieranie: grid → klik obrazu → „Pobierz multimedia” (1028,37) → „2K Rozmiar oryginalny” (1047,85), między nimi czekać 1 s.
- Zacięło się: długi skrypt JS z pętlą pobierania przekroczył 45 s limitu CDP i zawiesił się na menu → robić pętlę w browser_batch z prawdziwymi kliknięciami. Po wpisaniu długiego promptu pole się rozrasta i kliknięcie w ustawienia trafia w kafelek → po wpisaniu zawsze Enter, nie klik. Pobrane pliki mają nazwy z opisu Flow → mapowanie po kolejności mtime.
- Czas: ~20 min (generowanie ~2 min dla 30 obrazów).
- Do poprawy w instrukcji: dopisać te koordynaty/kroki, krótszy stały blok promptu (~400 znaków) wystarcza na spójność.

## Etap 4 — 2026-12-10
- Zadziałało: copy w JSON → generator 3 języków; Playwright zrzuty 1440/375 ze stanami.
- Zacięło się: v1 zbudowana wg briefu etapu 4 (reveal, kafelki, 4 stany navbara) → Fabian: „wygląda jak szablon”. Brief etapu 4 kłóci się z generator-wizytowek (zakaz reveal, stała wysokość navbara, obiekty zamiast kart, kształtne przejścia). IntersectionObserver nie widzi elementu z clip-path inset(100%) → zasłonę trzeba dawać na dziecko.
- Do poprawy w instrukcji: etap 4 musi od razu uruchomić silnik oryginalności (ziarna, 3 kombinacje, łamanie schematów 5.1–5.10) i usunąć z briefu reveal sekcji / zmienny navbar; pytanie o kombinację opisać prostym językiem z miniaturą (Fabian: „nic z tego nie rozumiem”).
- Czas: ~60 min (w tym przebudowa).

## Etap 5 — 2026-12-10
- Zadziałało: statyczny HTML/CSS/JS, fonty self-hosted z cyrylicą, AVIF/WebP srcset, JSON-LD, sitemap z hreflang, `_headers`/`_redirects` pod Cloudflare, workflow GitHub Pages.
- Zacięło się: body overflow przez element na `offset-path` (ściereczka) i obróconą taśmę → `html{overflow-x:clip}` + wrapper z `overflow:clip`; `[hidden]` nadpisywany przez `.btn{display}` → globalne `[hidden]{display:none!important}`; nagłówek UA (cyrylica w Literata szersza) łamał słowo → osobny rozmiar dla `lang=uk`.

## Etap 5, v3 — 2026-12-10
- Fabian odrzucił dosłowne motywy branżowe (zawieszki, tekstury, kształtne przejścia) jako kicz. Wniosek do skilla: „łamanie schematów” robić kompozycją, ruchem przewijania i typografią, nie rekwizytami; pokazywać 1 kierunek z miniaturą zamiast tabeli 3 kombinacji.
- Arkusze sticky: wysoki arkusz potrzebuje `top = 100svh − wysokość` (JS + ResizeObserver); IntersectionObserver nie działa do sticky bara (hero zostaje „widoczne” pod arkuszami) → liczyć z pozycji scrolla. Zrzut full-page nic nie pokazuje przy sticky → `tools/scrollshots.py` (zrzuty viewportu co N px).
