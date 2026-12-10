import sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
F='/home/claude/fonts/node_modules/@fontsource/'
def load(fam,w): return [TTFont(F+f'{fam}/files/{fam}-{s}-{w}-normal.woff2') for s in ('latin','latin-ext')]
def text_path(fonts,txt,size,x0,y0,track=0):
    upm=fonts[0]['head'].unitsPerEm; sc=size/upm; d=[]; x=x0
    for ch in txt:
        f=next(f for f in fonts if ord(ch) in f.getBestCmap())
        gs=f.getGlyphSet(); gn=f.getBestCmap()[ord(ch)]
        pen=SVGPathPen(gs); tp=TransformPen(pen,(sc,0,0,-sc,x,y0)); gs[gn].draw(tp)
        d.append(pen.getCommands()); x+=gs[gn].width*sc+track
    return ' '.join(d), x
lit=load('literata',600); one=load('onest',500)
INK='#1D2528'; ACC='#2A5C99'
def mark(x,y,s,col):
    # roof line + window (2x2) — motif from client logo house
    return (f'<g fill="none" stroke="{col}" stroke-width="{1.6*s/40}" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="M{x} {y+s*0.46} L{x+s/2} {y+s*0.06} L{x+s} {y+s*0.46}"/>'
            f'<rect x="{x+s*0.32}" y="{y+s*0.46}" width="{s*0.36}" height="{s*0.36}"/>'
            f'<path d="M{x+s/2} {y+s*0.46} V{y+s*0.82} M{x+s*0.32} {y+s*0.64} H{x+s*0.68}"/></g>')
def svg(w,h,body,title): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" role="img" aria-label="{title}"><title>{title}</title>{body}</svg>\n'
T='Perfekcyjna Czystość'
for name,ink,acc in [('primary',INK,ACC),('mono',INK,INK),('reverse','#F5F0E8','#F5F0E8')]:
    p1,x1=text_path(lit,'Perfekcyjna',34,62,36)
    p2,x2=text_path(one,'CZYSTOŚĆ',13,63,60,track=3.4)
    w=max(x1,x2)+4
    open(f'/home/claude/web_test/brand/logo/wordmark-{name}.svg','w').write(svg(w,70,mark(4,10,46,acc)+f'<path d="{p1}" fill="{ink}"/><path d="{p2}" fill="{acc}"/>',T))
# one-line variant with roof over C
p1,x1=text_path(lit,'Perfekcyjna ',34,2,46); cx=x1
p2,x2=text_path(lit,'Czystość',34,cx,46)
roof=f'<path d="M{cx-2} 13 L{cx+11} 4 L{cx+24} 13" fill="none" stroke="{ACC}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
open('/home/claude/web_test/brand/logo/wordmark-line.svg','w').write(svg(x2+4,56,roof+f'<path d="{p1} {p2}" fill="{INK}"/>',T))
open('/home/claude/web_test/brand/logo/mark.svg','w').write(svg(48,48,mark(1,1,46,ACC),'Perfekcyjna Czystość — znak'))
print('ok')
