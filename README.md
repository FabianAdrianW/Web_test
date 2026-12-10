# Perfekcyjna Czystość — strona premium (w budowie)

Strona firmy sprzątającej Perfekcyjna Czystość z Oleśnicy, budowana w ramach mojego 7-etapowego procesu „strona premium”: od ekstrakcji danych o firmie, przez brand book i zdjęcia generowane w Google Flow, po stronę statyczną z formularzem wyceny i deploy na Cloudflare Pages.

**Podgląd:** https://fabianadrianw.github.io/Web_test/
**Status:** etap 5 z 7 (budowa) — szczegóły i log decyzji w [`PROJECT.md`](PROJECT.md).

> *EN: Work-in-progress website for a cleaning company, built with my 7-stage "premium site" pipeline (data extraction → brand book → AI-generated imagery → UX/UI → static build → quote form on Cloudflare D1 → QA & deploy). Three language versions (PL/UA/EN) generated from one source.*

## Proces

| Etap | Co powstaje | Gdzie |
|---|---|---|
| 1 Ekstrakcja | dane firmy z Facebooka, Map Google i wyszukiwarki | `brand/` |
| 2 Brand book | archetyp, hasło, paleta z logo, kroje, tokeny | `brand/` |
| 3 Zdjęcia | 15 scen ilustracyjnych z Google Flow (Nano Banana 3, 2K) | `assets-src/flow/` |
| 4 UX/UI | projekt i odrzucone kierunki z uzasadnieniem | `design/`, `DESIGN.md` |
| 5 Budowa | strona statyczna PL/UA/EN z jednego generatora | `site/`, `tools/` |
| 6 Zamówienia | formularz wyceny (Pages Functions + D1) | `functions/`, `migrations/` |
| 7 QA i deploy | raporty, test-log, Cloudflare Pages | `qa/` |

## Stack

- Statyczny HTML/CSS/JS, bez frameworka; teksty w `design/copy.json`, generator `tools/build_site.py`
- Trzy wersje językowe (`/`, `/ua/`, `/en/`) z `hreflang`
- Kroje Literata + Onest (OFL), hostowane lokalnie
- Podgląd: GitHub Pages (workflow `.github/workflows/pages.yml`); docelowo Cloudflare Pages + D1

## Budowanie

```bash
python3 tools/build_site.py
```

Gotowa strona trafia do `site/`.
