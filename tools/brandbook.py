import json,base64,sys,html as h
sys.path.insert(0,'/home/claude/tools'); from fontcss import css
R='/home/claude/web_test/brand/'
c=json.load(open(R+'brandbook.config.json')); T=c['tokens']['color']; N=c['tokens']['color_names']
logo='data:image/png;base64,'+base64.b64encode(open(R+'logo/logo-badge-256.png','rb').read()).decode()
def L(x):
    x=x.lstrip('#');v=[int(x[i:i+2],16)/255 for i in (0,2,4)];v=[a/12.92 if a<=.03928 else ((a+.055)/1.055)**2.4 for a in v];return .2126*v[0]+.7152*v[1]+.0722*v[2]
def cr(a,b): a,b=L(a),L(b);return (max(a,b)+.05)/(min(a,b)+.05)
def tbl(rows,head=('Wymaganie','Konsekwencja wykonawcza')):
    return '<table><thead><tr>'+''.join(f'<th>{x}</th>' for x in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in r)+'</tr>' for r in rows)+'</tbody></table>'
icons={k:open(R+f'icons/{k}.svg').read() for k in ['punktualnosc','detal','sprzet','dom','zaufanie','jezyki','termin']}
inames={'punktualnosc':'Punktualność — co do minuty','detal':'Dokładność — każdy kąt','sprzet':'Własny sprzęt — nic nie szykujesz','dom':'Dom — Twoja przestrzeń','zaufanie':'Zaufanie — klucz w dobrych rękach','jezyki':'Trzy języki — PL, UA, EN','termin':'Termin — gotowe na konkretny dzień'}
pairs=[('ink','paper'),('muted','paper'),('accent','paper'),('white','accent'),('ink','sky'),('ink','sun'),('ink','surface'),('accent','surface'),('paper','ink'),('sun','ink'),('white','sky')]
contrast=tbl([[f'{N[a]} na {N[b]}',f'{cr(T[a],T[b]):.2f}:1','✓ AA' if cr(T[a],T[b])>=4.5 else ('tylko duży tekst / grafika' if cr(T[a],T[b])>=3 else '✗ nie dla tekstu')] for a,b in pairs],('Para','Kontrast','Wynik'))
sw=''.join(f'<div class="sw"><span style="background:{T[k]}"></span><b>{N[k]}</b><code>{T[k]}</code></div>' for k in ['sky','sun','accent','paper','ink','muted','line','surface'])
offer=tbl([[o['name'],o['short'],(f"od {o['price']} {o['unit']}" if o['price'] else o['unit'])] for o in c['offer']],('Usługa','Krótko (kafelek)','Cena'))
ctx=tbl([[x['label'],x['meaning']] for x in c['contexts']],('Kontekst','Znaczenie'))
pairs_v=tbl([[a,b] for a,b in c['voice']['pairs']],('Zamiast','Piszemy'))
ch=[
('01','Strategia / istota','Istota marki i zdanie marki','Dom gotowy na Twój powrót. Klient kupuje chwilę, kiedy otwiera drzwi i niczego nie musi poprawiać.',
 f'<p class="big">{c["brand"]["promise"]}</p><p>Hasło łączy nazwę firmy z efektem dla klienta. Każdy tekst, zdjęcie i animacja na stronie ma je potwierdzać: czysto, spokojnie, gotowe.</p>'+tbl([['Cel istnienia','Więcej wolnego czasu w czystym domu.'],['Misja','Sprzątamy dokładnie, punktualnie, z własnym sprzętem, w trzech językach.'],['Wizja','Pierwszy telefon w powiecie oleśnickim, gdy dom ma być gotowy na konkretny dzień.'],['Rola','Zaufana osoba, która ma klucz do Twojego domu.']],('Poziom','Definicja')),
 [['Hasło w hero, stopce, podpisie e-maila','Jedno brzmienie wszędzie, bez wariantów.'],['Efekt przed pracą','Zdjęcia pokazują gotowy dom częściej niż sprzątanie.']]),
('01a','Strategia / archetyp','Archetyp i dusza marki','Opiekun (główny) i Twórca (wspierający). Konkurencja zajmuje Władcę i Towarzysza.',
 '<p>Opiekun: klienci piszą o zaangażowaniu i o Pani Yulii z imienia. Twórca: najczęstsze słowa w opiniach to dokładność i szczegół. Cień Opiekuna (słodkość, zdrobnienia) i cień Twórcy (techniczny dystans) omijamy konkretem: liczby, terminy, efekt.</p><p><b>Metafora:</b> dom i okno. <b>Motyw:</b> żółta linia dachu z logo. <b>Rekwizyt:</b> żółta lniana ściereczka w każdym kadrze. <b>Schemat sekcji:</b> etykieta → nagłówek → zdanie → wezwanie.</p>',
 [['Ton ciepły i konkretny','Zero zdrobnień i superlatywów poza hasłem.'],['Test duszy','Zasłonięte logo na 3 zrzutach: rozpoznajemy markę po dachu, palecie i rekwizycie.']]),
('02','Klient / konteksty','Klient i konteksty','Cztery sytuacje, w których ktoś szuka sprzątania w Oleśnicy.',ctx+'<p><b>Metoda:</b> '+' → '.join(c['method'])+'</p>',
 [['Klient chce ceny w 30 s','Ceny „od” widoczne na kafelkach, formularz wyceny w 4 krokach.'],['Bariera zaufania','Ocena 5,0 z 21 opinii Google przy każdym CTA.']]),
('03','Rynek / pozycja','Pozycja na rynku','Lokalnie nikt nie ma dopracowanej strony. Konkurencja to wizytówki Google i ogłoszenia.',
 tbl([['Cleaning Systems','4,9 (22)','Władca, „kompleksowo”'],['Pszczółki','5,0 (12)','Towarzysz/Błazen'],['TJ GROUP','5,0 (2)','Władca'],['Perfect Clean','strona WP','szeroka oferta, szablon']],('Konkurent','Google','Archetyp / uwaga'))+'<p><b>Luka:</b> efekt dla domownika, wycena online od ręki, obsługa po ukraińsku i angielsku.</p>',
 [['Wyróżnik: 3 języki','Przełącznik PL/UA/EN w nawigacji, osobne adresy /ua/, /en/.']]),
('04','Oferta','Oferta i ceny','Ceny „od” z cennika firmy (Facebook, lipiec 2026).',offer+f'<p class="note">{c["pricing_note"]}</p>',
 [['Kafelek ≤ 12 słów','Szczegóły w szufladzie (drawer).'],['Cena z cennika','Zmiana ceny = zmiana w config, nie w HTML.']]),
('05','Komunikacja / ton','Tone of voice','Ciepły, dokładny, spokojny. Nie krzykliwy, nie korporacyjny, nie tani.',
 pairs_v+'<p><b>Słowa zakazane:</b> '+', '.join(c['voice']['banned'])+'.</p><p><b>Reguła języka:</b> '+c['voice']['rule']+'. <b>Forma:</b> Ty.</p>',
 [['Jedna forma zwracania się','„Ty” na całej stronie, w UA „ти”, w EN „you”.']]),
('06','Identyfikacja / logo','Logotyp',"Logo klienta z Facebooka zostaje. Używamy go jako okrągłej plakietki z nazwą tekstem obok.",
 f'<div class="logos"><img src="{logo}" alt="Logo"><div class="lock"><img src="{logo}" alt=""><span>Perfekcyjna<br>Czystość</span></div><div class="lock dark"><img src="{logo}" alt=""><span>Perfekcyjna<br>Czystość</span></div></div><p>Minimalny rozmiar 40 px. Pole ochronne 25% średnicy. Nie zmieniamy kolorów, nie obracamy, nie przycinamy postaci. Wektoryzacja logo w backlogu (obecnie raster 960 px).</p>',
 [['Logo rastrowe','Na stronie PNG/WebP 2× rozmiaru, favicon z wersji 32/180 px.'],['Biały napis na niebie 2,6:1','Nazwa firmy zawsze też tekstem obok plakietki.']]),
('07','Identyfikacja / kolor','Paleta i kontrast','Kolory wynikają z logo: niebo i słońce. Do tekstu używamy głębokiego błękitu i granatu.',f'<div class="pal">{sw}</div>'+contrast,
 [['Tekst na niebie','Zawsze granat, nigdy biel.'],['Słońce','Tylko motyw, akcenty, rekwizyt. Nie jako tekst na jasnym tle.']]),
('08','Identyfikacja / typografia','Kroje i hierarchia','Literata 600 do nagłówków, Onest do tekstu. Obie OFL, z cyrylicą.',
 '<div class="ty"><p class="t-d">Czysty dom</p><p class="t-h2">Sprzątamy mieszkania i domy</p><p class="t-b">Przyjeżdżamy punktualnie, z odkurzaczem, mopami i środkami. Ty nic nie szykujesz.</p><p class="t-l">ETYKIETA SEKCJI</p><p class="t-b" lang="uk">Прибирання квартир і будинків в Олесниці.</p></div>'+tbl([[k,v] for k,v in c['tokens']['type_scale'].items()],('Poziom','Rozmiar')),
 [['Etykieta','Onest 600, 12 px, uppercase, tracking .14em.'],['Nagłówki','Do 8 słów.']]),
('09','Obraz / zdjęcia','Art direction','Późny ranek, światło z okna po lewej, dąb, len, rośliny. Żółta ściereczka w każdym kadrze.',
 '<p>Osoby są fikcyjne i nie patrzą w obiektyw. Zero tekstu i logo w obrazie. Unikamy klisz: bańki, uśmiech do kamery, gumowe rękawice na pierwszym planie. Zdjęcia realizacji klientki z FB mogą trafić do galerii po jej zgodzie.</p><p>Karty kadrów: <code>brand/image_prompts.md</code>.</p>',
 [['Wspólny świat','Jeden stały blok promptu w Google Flow.'],['Adnotacja','„Zdjęcia: sceny ilustracyjne” w stopce.']]),
('10','Cyfrowe','Środowisko cyfrowe','Strona w trzech językach z wyceną online. Google i Facebook prowadzą na stronę.',
 '<p>Strona: hero z hasłem, ocena Google, oferta z szufladami, metoda w 4 krokach, opinie, FAQ, wycena. Social: posty z realizacjami w kadrze 4:5, jasne tło, żółty dach jako znak serii.</p><p><b>Bio:</b> Sprzątamy mieszkania i domy w Oleśnicy i okolicy. Własny sprzęt, punktualnie, PL/UA/EN. Wycena: 577 313 847.</p>',
 [['Wycena = główne działanie','CTA „Wyceń sprzątanie” w navbarze i sticky barze.']]),
('11','Druk','Materiały drukowane','Wizytówka i ulotka korzystają z tej samej palety i plakietki.',
 '<p>Wizytówka 85×55: przód jasny len, plakietka + nazwa, tył granat z hasłem i telefonem. Ulotka A5: hasło, 6 usług z cenami „od”, kod QR do wyceny.</p>',
 [['Druk CMYK','Niebo i słońce sprawdzić na próbniku przed nakładem.']]),
('12','Wdrożenie','Tokeny i wdrożenie','Strona czyta wszystko z brandbook.config.json.',
 '<pre>'+h.escape(json.dumps(c['tokens']['color'],indent=1))+'</pre><p>Ruch: '+c['motion']['character']+' Czasy '+'–'.join(map(str,c['motion']['duration_ms']))+' ms, easing '+c['motion']['easing']+'.</p>',
 [['Zero hexów poza tokens.css','Kontrola w QA etapu 5.']]),
]
msgs=f'''<section class="ch" id="komunikaty"><p class="kick">GOTOWE KOMUNIKATY</p><h2>Do skopiowania</h2>
<dl><dt>Hasło</dt><dd>{c["brand"]["promise"]}</dd>
<dt>Opis w 1 zdaniu</dt><dd>Sprzątamy mieszkania i domy w Oleśnicy i okolicy, punktualnie i z własnym sprzętem.</dd>
<dt>Opis w 3 zdaniach</dt><dd>Sprzątamy mieszkania, domy, biura i mieszkania po remoncie w Oleśnicy i okolicy. Przyjeżdżamy punktualnie, z odkurzaczem, mopami i środkami, więc niczego nie szykujesz. Mówimy po polsku, ukraińsku i angielsku.</dd>
<dt>Odpowiedź na opinię</dt><dd>Dziękujemy! Cieszymy się, że mieszkanie wygląda tak, jak chciałaś. Do zobaczenia przy następnym sprzątaniu. Yuliia</dd>
<dt>Stopka e-mail</dt><dd>Yuliia Vulko · Perfekcyjna Czystość<br>Wracasz do domu, perfekcyjnie czystego.<br>577 313 847 · Oleśnica i okolice</dd></dl></section>'''
toc=''.join(f'<li><a href="#c{n}">{n} {t}</a></li>' for n,_,t,_,_,_ in ch)
body=''.join(f'<section class="ch" id="c{n}"><p class="kick">{n} · {s.upper()}</p><h2>{t}</h2><p class="lead">{l}</p>{x}{tbl(r)}</section>' for n,s,t,l,x,r in ch)
doc=f'''<!DOCTYPE html><html lang="pl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Perfekcyjna Czystość — Brand Book v1</title><style>{css(subsets=('latin','latin-ext','cyrillic'))}
:root{{--sky:{T['sky']};--sun:{T['sun']};--accent:{T['accent']};--paper:{T['paper']};--ink:{T['ink']};--muted:{T['muted']};--line:{T['line']};--surface:{T['surface']}}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--paper);color:var(--ink);font:400 16px/1.6 Onest,system-ui,sans-serif}}
.cover{{min-height:100vh;display:grid;align-content:center;gap:24px;padding:8vw;background:var(--ink);color:var(--paper)}}
.cover img{{width:120px;border-radius:50%}}.cover h1{{font:600 clamp(2.4rem,6vw,4.6rem)/1.05 Literata,serif;margin:0}}
.cover p{{color:#c9d3de;max-width:46ch}}.roof{{width:64px;color:var(--sun)}}
nav{{padding:40px 8vw;border-bottom:1px solid var(--line)}}nav ol{{columns:2;gap:40px;padding-left:18px}}nav a{{color:var(--accent)}}
.ch{{padding:56px 8vw;border-bottom:1px solid var(--line);max-width:1100px;break-before:page}}
.kick{{font-size:12px;font-weight:600;letter-spacing:.14em;color:var(--muted);margin:0}}
h2{{font:600 clamp(1.8rem,3.4vw,2.6rem)/1.1 Literata,serif;margin:8px 0 12px}}.lead{{font-size:1.15rem;color:var(--muted);max-width:60ch;border-left:2px solid var(--sun);padding-left:14px}}
.big{{font:600 clamp(1.6rem,3vw,2.2rem)/1.2 Literata,serif}}
table{{width:100%;border-collapse:collapse;margin:20px 0;font-size:.95rem}}th,td{{text-align:left;padding:9px 10px;border-bottom:1px solid var(--line);vertical-align:top}}th{{font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted)}}
.pal{{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}}.sw span{{display:block;height:70px;border-radius:3px;border:1px solid var(--line)}}.sw b{{display:block;font-size:.9rem}}.sw code{{font-size:.8rem;color:var(--muted)}}
.logos{{display:flex;flex-wrap:wrap;gap:24px;align-items:center}}.logos>img{{width:120px;border-radius:50%}}
.lock{{display:flex;align-items:center;gap:12px;padding:16px 20px;border:1px solid var(--line);border-radius:3px}}.lock img{{width:56px;border-radius:50%}}.lock span{{font:600 1.15rem/1.1 Literata,serif}}.lock.dark{{background:var(--ink);color:var(--paper)}}
.ty .t-d{{font:600 4rem/1 Literata,serif;margin:0}}.ty .t-h2{{font:600 2rem/1.15 Literata,serif;margin:12px 0}}.ty .t-l{{font-size:12px;font-weight:600;letter-spacing:.14em}}
.note{{font-size:.9rem;color:var(--muted)}}pre{{background:var(--surface);padding:16px;border-radius:3px;font-size:.85rem;overflow:auto}}
dl dt{{font-size:12px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);margin-top:18px}}dl dd{{margin:4px 0 0;font-size:1.05rem}}
.icons{{display:flex;flex-wrap:wrap;gap:14px;color:var(--accent)}}.icons div{{display:flex;align-items:center;gap:8px;font-size:.9rem;color:var(--ink)}}.icons svg{{width:28px;height:28px;color:var(--accent)}}
@media(max-width:720px){{.pal{{grid-template-columns:1fr 1fr}}nav ol{{columns:1}}table{{font-size:.85rem}}}}
@page{{size:A4;margin:14mm 0}}@media print{{.cover{{min-height:270mm}}.ch{{padding:10mm 16mm}}}}
</style></head><body>
<header class="cover"><img src="{logo}" alt="Logo Perfekcyjna Czystość"><svg class="roof" viewBox="0 0 60 20" aria-hidden="true"><path d="M2 18 30 3l28 15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg><p style="letter-spacing:.14em;font-size:12px;margin:0">BRAND BOOK 1.0 · LITE · 2026-12</p><h1>{c["brand"]["promise"]}</h1><p>Perfekcyjna Czystość · sprzątanie mieszkań i domów · Oleśnica i okolice. System marki do oceny właścicielskiej.</p></header>
<nav><p class="kick">SPIS TREŚCI</p><ol>{toc}<li><a href="#komunikaty">Gotowe komunikaty</a></li></ol></nav>
{body.replace('<p>Minimalny rozmiar','<div class="icons">'+''.join(f'<div>{v}<span>{inames[k]}</span></div>' for k,v in icons.items())+'</div><p>Minimalny rozmiar')}{msgs}
<footer style="padding:40px 8vw;font-size:.85rem;color:var(--muted)">Sceny na zdjęciach są ilustracyjne. Logo: materiał klienta (Facebook). Kroje: SIL OFL 1.1. Źródła: brand/01_intake.md, 02_research.md.</footer></body></html>'''
open(R+'brandbook/Perfekcyjna_Brand_Book_v1.html','w').write(doc)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':900});pg.goto('file://'+R+'brandbook/Perfekcyjna_Brand_Book_v1.html');pg.wait_for_timeout(400)
    pg.pdf(path=R+'brandbook/Perfekcyjna_Brand_Book_v1.pdf',format='A4',print_background=True)
    pg.set_viewport_size({'width':375,'height':800});pg.screenshot(path='/tmp/bb_mob.png');b.close()
print('ok')
