import base64
F='/home/claude/fonts/node_modules/@fontsource/'
UR={'latin':'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+2074,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD','latin-ext':'U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+1E00-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF','cyrillic':'U+0301,U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116'}
def css(embed=True, subsets=('latin','latin-ext'), prefix='', fams=(('literata','Literata',(400,600)),('onest','Onest',(400,500,600)))):
    out=''
    for fam,name,ws in fams:
        for w in ws:
            for s in subsets:
                fn=f'{fam}-{s}-{w}-normal.woff2'
                src=('data:font/woff2;base64,'+base64.b64encode(open(F+fam+'/files/'+fn,'rb').read()).decode()) if embed else prefix+fn
                out+=f"@font-face{{font-family:'{name}';font-style:normal;font-weight:{w};font-display:swap;src:url({src}) format('woff2');unicode-range:{UR[s]}}}\n"
    return out
