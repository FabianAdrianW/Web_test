import json,base64,sys
sys.path.insert(0,'/home/claude/tools'); from fontcss import css
R='/home/claude/web_test/brand/'
c=json.load(open(R+'brandbook.config.json')); T=c['tokens']['color']
logo='data:image/png;base64,'+base64.b64encode(open(R+'logo/logo-badge-256.png','rb').read()).decode()
icons={k:open(R+f'icons/{k}.svg').read() for k in ['punktualnosc','detal','sprzet','dom','zaufanie','jezyki','termin']}
inames={'punktualnosc':'Punktualność','detal':'Dokładność','sprzet':'Własny sprzęt','dom':'Dom','zaufanie':'Zaufanie','jezyki':'Trzy języki','termin':'Termin'}
roof='<svg class="roof" viewBox="0 0 60 20" aria-hidden="true"><path d="M2 18 30 3l28 15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def frame(cls,label,detail,desc):
    return f'<figure class="ph {cls}"><div class="ph-in"><span class="ph-desc">{desc}</span></div><figcaption><b>{label}</b><i>{detail}</i></figcaption></figure>'
pal=''.join(f'<div class="sw" style="--c:{T[k]}"><span></span><b>{c["tokens"]["color_names"][k]}</b><code>{T[k]}</code></div>' for k in c['tokens']['palette5'])
method=''.join(f'<li>{m}</li>' for m in c['method'])
iconrow=''.join(f'<div class="ic">{v}<span>{inames[k]}</span></div>' for k,v in icons.items())
persp=''.join(frame('p45',x['label'],x['meaning'].split(':')[0].rstrip('.'),f'Kadr 4:5 · {x["label"].lower()}') for x in c['contexts'])
html=f'''<!DOCTYPE html><html lang="pl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Perfekcyjna Czystość — moodboard v1</title><style>{css(subsets=('latin','latin-ext','cyrillic'))}
.pc-moodboard{{--mb-sky:{T['sky']};--mb-sun:{T['sun']};--mb-accent:{T['accent']};--mb-paper:{T['paper']};--mb-ink:{T['ink']};--mb-muted:{T['muted']};--mb-line:{T['line']};--mb-surface:{T['surface']};
 font-family:Onest,system-ui,sans-serif;color:var(--mb-ink);background:#d9dde2;margin:0;padding:24px 0}}
.pc-moodboard *{{box-sizing:border-box}}
.sheet{{width:min(210mm,100%);min-height:297mm;margin:0 auto 24px;background:var(--mb-paper);padding:14mm 13mm 10mm;display:flex;flex-direction:column;gap:7mm;position:relative}}
.over{{display:flex;justify-content:space-between;font-size:8.5pt;letter-spacing:.14em;text-transform:uppercase;color:var(--mb-muted);border-bottom:1px solid var(--mb-line);padding-bottom:3mm}}
.head{{display:grid;grid-template-columns:auto 1fr;gap:6mm;align-items:center}}
.head img{{width:30mm;height:30mm;border-radius:50%}}
h1{{font-family:Literata,serif;font-weight:600;font-size:30pt;line-height:1.05;margin:0;letter-spacing:-.01em}}
.thesis{{border-left:2px solid var(--mb-sun);padding-left:4mm;margin:3mm 0 0;font-size:10.5pt;max-width:120mm;color:var(--mb-muted)}}
.roof{{width:16mm;color:var(--mb-sun);display:block;margin-bottom:2mm}}
.mosaic{{display:grid;grid-template-columns:repeat(12,1fr);grid-auto-rows:34mm;gap:2.5mm}}
.ph{{margin:0;position:relative;overflow:hidden;border-radius:3px;background:linear-gradient(160deg,#fff 0%,var(--mb-surface) 55%,#cfe6fb 100%)}}
.ph::before{{content:"";position:absolute;left:0;top:0;bottom:0;width:38%;background:linear-gradient(90deg,rgba(255,255,255,.9),rgba(255,255,255,0));}}
.ph::after{{content:"";position:absolute;right:8%;top:14%;width:12%;height:5%;background:var(--mb-sun);border-radius:2px;transform:rotate(-4deg);opacity:.95}}
.ph-in{{position:absolute;inset:0;display:flex;align-items:flex-start;justify-content:flex-start;padding:3mm}}
.ph-desc{{font-size:7.5pt;color:var(--mb-muted);max-width:70%;z-index:1}}
.ph figcaption{{position:absolute;left:0;right:0;bottom:0;padding:6mm 3mm 2.5mm;background:linear-gradient(0deg,rgba(20,38,58,.78),rgba(20,38,58,0));color:#fff;display:flex;flex-direction:column;z-index:2}}
.ph b{{font-size:7pt;letter-spacing:.14em;text-transform:uppercase;font-weight:600}}
.ph i{{font-family:Literata,serif;font-style:normal;font-size:9.5pt}}
.m-main{{grid-column:1/8;grid-row:span 2}} .m-s1{{grid-column:8/13}} .m-s2{{grid-column:8/13}} .m-q{{grid-column:span 3}}
.method{{background:var(--mb-ink);color:var(--mb-paper);border-radius:3px;padding:4mm 5mm;display:flex;gap:4mm;align-items:center}}
.method small{{font-size:7.5pt;letter-spacing:.14em;text-transform:uppercase;color:var(--mb-sun);white-space:nowrap}}
.method ol{{list-style:none;display:flex;flex-wrap:wrap;gap:2mm 0;margin:0;padding:0;font-size:9pt}}
.method li+li::before{{content:"→";margin:0 2.5mm;color:var(--mb-sky)}}
.pal{{display:grid;grid-template-columns:repeat(5,1fr);gap:2.5mm}}
.sw span{{display:block;height:16mm;background:var(--c);border-radius:3px;border:1px solid var(--mb-line)}}
.sw b{{display:block;font-size:8.5pt;margin-top:1.5mm}} .sw code{{font-size:8pt;color:var(--mb-muted)}}
.foot{{margin-top:auto;display:flex;justify-content:space-between;font-size:7.5pt;color:var(--mb-muted);border-top:1px solid var(--mb-line);padding-top:2.5mm}}
h2{{font-family:Literata,serif;font-weight:600;font-size:20pt;margin:0;line-height:1.1}}
.persp{{display:grid;grid-template-columns:repeat(4,1fr);gap:2.5mm}} .p45{{aspect-ratio:4/5}}
.lbl{{font-size:8pt;letter-spacing:.14em;text-transform:uppercase;color:var(--mb-muted);margin:0 0 2.5mm}}
.icons{{display:grid;grid-template-columns:repeat(7,1fr);gap:2mm;color:var(--mb-accent)}}
.ic{{display:flex;flex-direction:column;align-items:center;gap:1.5mm;font-size:7.5pt;color:var(--mb-ink);text-align:center;border:1px solid var(--mb-line);border-radius:3px;padding:3mm 1mm;background:#fff}}
.ic svg{{width:9mm;height:9mm;color:var(--mb-accent)}}
.type{{display:grid;grid-template-columns:1.2fr 1fr;gap:6mm}}
.type .d{{font-family:Literata,serif;font-weight:600;font-size:34pt;line-height:1}}
.type p{{font-size:10pt;line-height:1.55;margin:2mm 0 0}}
.rule{{background:var(--mb-surface);border-radius:3px;padding:4mm;font-size:9.5pt}}
.rule b{{display:block;font-size:7.5pt;letter-spacing:.14em;text-transform:uppercase;color:var(--mb-accent);margin-bottom:1.5mm}}
@media (max-width:720px){{.sheet{{min-height:0;padding:20px}}.mosaic{{grid-template-columns:1fr;grid-auto-rows:150px}}.mosaic>*{{grid-column:auto!important;grid-row:auto!important}}.pal{{grid-template-columns:repeat(3,1fr)}}.persp{{grid-template-columns:1fr 1fr}}.icons{{grid-template-columns:repeat(4,1fr)}}.type{{grid-template-columns:1fr}}h1{{font-size:28px}}.method{{flex-direction:column;align-items:flex-start}}}}
@page{{size:A4;margin:0}}
@media print{{.pc-moodboard{{background:none;padding:0}}.sheet{{margin:0;width:210mm;height:297mm;min-height:0;page-break-after:always;break-after:page;overflow:hidden}}}}
</style></head><body class="pc-moodboard">
<section class="sheet">
<div class="over"><span>Perfekcyjna Czystość / JDG / sprzątanie domów · Oleśnica</span><span>Brand book 1.0 / Moodboard</span></div>
<div class="head"><img src="{logo}" alt="Logo Perfekcyjna Czystość"><div>{roof}<h1>Wracasz do domu,<br>perfekcyjnie czystego.</h1>
<p class="thesis">Klient kupuje chwilę, kiedy otwiera drzwi: świeże powietrze, niebo w czystej szybie i nic do poprawiania. Ekipa przyjeżdża punktualnie i z własnym sprzętem.</p></div></div>
<div class="mosaic">
{frame('m-main','Dom gotowy','Wracasz, jest czysto','Hero 16:9 · jasny salon w późnym porannym świetle z okna po lewej, żółta ściereczka złożona na parapecie, wolne miejsce na tekst po prawej')}
{frame('m-s1','Okno','Szyba bez smug','Dłoń z żółtą ściereczką na szybie, za nią błękit nieba')}
{frame('m-s2','Detal','Piekarnik jak nowy','Szyba piekarnika w świetle dziennym, ręka w rękawicy')}
{frame('m-q','Sprzęt','Przywozimy wszystko','Skrzynka ze środkami przy drzwiach')}
{frame('m-q','Ekipa','Sprawdzamy razem','Dwie kobiety przy pracy, nie patrzą w obiektyw')}
{frame('m-q','Kuchnia','Na błysk','Blat i fronty w świetle dnia')}
{frame('m-q','Przeprowadzka','Można się wprowadzać','Kartony, czyste okno, pusta jasna podłoga')}
</div>
<div class="method"><small>Metoda</small><ol>{method}</ol></div>
<div><p class="lbl">Paleta z logo</p><div class="pal">{pal}</div></div>
<div class="foot"><span>Perfekcyjna Czystość · system marki · projekt do oceny właścicielskiej</span><span>1 / 2</span></div>
</section>
<section class="sheet">
<div class="over"><span>Perfekcyjna Czystość / fundament</span><span>Brand book 1.0 / Moodboard</span></div>
<div>{roof}<h2>Jeden standard. Cztery domy klientów.</h2></div>
<div class="persp">{persp}</div>
<div><p class="lbl">Słownik symboli</p><div class="icons">{iconrow}</div></div>
<div class="type"><div><p class="lbl">Literata 600 · nagłówki</p><div class="d">Czysty dom</div><p class="lbl" style="margin-top:4mm">Onest 400 · tekst</p><p>Sprzątamy mieszkania i domy w Oleśnicy. Przyjeżdżamy punktualnie, z odkurzaczem, mopami i środkami. Mówimy po polsku, ukraińsku i angielsku.</p><p style="font-family:Literata,serif">Українська: Прибирання квартир і будинків в Олесниці.</p></div>
<div class="rule"><b>Reguła języka</b>Sytuacja klienta → co zrobimy → co zobaczysz po powrocie → następny krok<br><br><b>Ton</b>TAK: ciepły, dokładny, spokojny<br>NIE: krzykliwy, korporacyjny, tani<br><br><b>Rekwizyt</b>Żółta lniana ściereczka w każdym kadrze, w kolorze domu z logo.</div></div>
<div class="foot"><span>Sceny ilustracyjne, nie przedstawiają pracowników firmy. Logo: materiał klienta.</span><span>2 / 2</span></div>
</section></body></html>'''
open(R+'moodboard/Perfekcyjna_Moodboard_v1_Responsive.html','w').write(html)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':900,'height':1200})
    pg.goto('file://'+R+'moodboard/Perfekcyjna_Moodboard_v1_Responsive.html'); pg.wait_for_timeout(400)
    pg.pdf(path=R+'moodboard/Perfekcyjna_Moodboard_v1_Dwa_Arkusze.pdf',format='A4',print_background=True,margin={'top':'0','bottom':'0','left':'0','right':'0'})
    pg.screenshot(path='/tmp/mb_desk.png',full_page=True)
    pg.set_viewport_size({'width':375,'height':800}); pg.screenshot(path='/tmp/mb_mob.png',full_page=False)
    b.close()
print('ok')
