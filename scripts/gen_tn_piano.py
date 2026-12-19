# Draws the grand piano for the tuner look "Inside your piano" section.
import math
def qb(p0,p1,p2,n=60):
    return [((1-t)**2*p0[0]+2*(1-t)*t*p1[0]+t*t*p2[0], (1-t)**2*p0[1]+2*(1-t)*t*p1[1]+t*t*p2[1]) for t in [i/n for i in range(n+1)]]
# inner outline curve points (top boundary as function of x)
inner_pts = qb((76,40),(54,40),(54,62))[::-1]  # not needed
top = [(54,40),(148,40)] + qb((148,40),(186,40),(212,78)) + qb((212,78),(288,200),(432,244)) + qb((432,244),(486,260),(486,300))
def ytop(x):
    best=None
    for (a,b),(c,d) in zip(top,top[1:]):
        if a<=x<=c and c>a:
            return b+(d-b)*(x-a)/(c-a)
    return 300
f=lambda v: f"{v:.1f}".rstrip('0').rstrip('.')
o=[]
o.append('<defs>'
 '<linearGradient id="tnp-case" x1="0" x2="1"><stop offset="0" stop-color="#2e2924"/><stop offset=".45" stop-color="#0f0d0b"/><stop offset="1" stop-color="#26211c"/></linearGradient>'
 '<linearGradient id="tnp-sb" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f3e2bb"/><stop offset="1" stop-color="#dcbd88"/></linearGradient>'
 '<linearGradient id="tnp-pl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e2b65a"/><stop offset=".55" stop-color="#a9792a"/><stop offset="1" stop-color="#cfa14a"/></linearGradient>'
 '<linearGradient id="tnp-wk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fffdf7"/><stop offset="1" stop-color="#e9e2d2"/></linearGradient>'
 '<linearGradient id="tnp-bk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a342e"/><stop offset=".8" stop-color="#0c0a09"/></linearGradient>'
 '<radialGradient id="tnp-sh"><stop offset="0" stop-color="#000" stop-opacity=".32"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>'
 '<clipPath id="tnp-in"><path d="M54 356V62Q54 40 76 40H148Q186 40 212 78Q288 200 432 244Q486 260 486 300V356Z"/></clipPath>'
 '</defs>')
o.append('<ellipse cx="272" cy="412" rx="250" ry="12" fill="url(#tnp-sh)"/>')
# case
o.append('<path d="M40 358V60Q40 26 74 26H150Q196 26 226 70Q300 190 440 232Q500 250 500 300V358Z" fill="url(#tnp-case)"/>')
o.append('<path d="M44 356V61Q44 30 75 30H150Q194 30 222 72Q297 193 439 236Q496 253 496 300" fill="none" stroke="#fff" stroke-opacity=".22" stroke-width="1.4"/>')
# soundboard
o.append('<path d="M54 356V62Q54 40 76 40H148Q186 40 212 78Q288 200 432 244Q486 260 486 300V356Z" fill="url(#tnp-sb)"/>')
g=['<g clip-path="url(#tnp-in)" stroke="#8a5a2b" stroke-opacity=".16" stroke-width=".8">']
for i in range(0,520,9):
    g.append(f'<path d="M{i-60} 360L{i+120} 20"/>')
g.append('</g>'); o.append(''.join(g))
# plate with holes
holes=['M86 74a14 14 0 1 0 .1 0Z','M86 128a10 10 0 1 0 .1 0Z','M140 92a12 12 0 1 0 .1 0Z',
 'M76 170Q76 160 86 160H118Q128 160 128 170V236Q128 246 118 246H86Q76 246 76 236Z',
 'M156 150Q160 140 170 146L232 196Q240 204 232 212L222 222Q214 228 206 222L156 176Q150 168 156 150Z',
 'M262 232Q268 224 278 228L380 266Q390 270 386 280L382 286Q378 292 368 290H270Q260 290 260 280Z']
o.append('<path fill-rule="evenodd" fill="url(#tnp-pl)" stroke="#5e4212" stroke-opacity=".8" stroke-width="1.5" d="M62 348V66Q62 48 80 48H146Q180 48 204 84Q282 208 428 254Q478 268 478 300V348Z '+' '.join(holes)+'"/>')
# bolts
for (x,y) in [(110,62),(70,280),(180,250),(250,236),(400,292),(120,258),(330,298),(150,130)]:
    o.append(f'<circle cx="{x}" cy="{y}" r="2.4" fill="#5a4318"/>')
# treble bridge
bp=[(x,ytop(x)+20) for x in range(206,476,4)]
o.append('<path d="M'+' L'.join(f'{f(a)} {f(b)}' for a,b in bp)+'" fill="none" stroke="#6e4220" stroke-width="7" stroke-linecap="round"/>')
o.append('<path d="M'+' L'.join(f'{f(a)} {f(b-2)}' for a,b in bp)+'" fill="none" stroke="#a36a3a" stroke-width="1.4" stroke-linecap="round"/>')
o.append('<path d="M98 96L190 120" stroke="#6e4220" stroke-width="7" stroke-linecap="round"/><path d="M98 94L190 118" stroke="#a36a3a" stroke-width="1.4" stroke-linecap="round"/>')
# steel strings
s=['<g stroke-width="1">']
x=150
while x<=474:
    y=ytop(x)+7
    if x<212: y=max(y,56)
    s.append(f'<path d="M{f(x+.9)} 306V{f(y)}" stroke="#3d2c10" stroke-opacity=".28"/><path d="M{f(x)} 306V{f(y)}" stroke="#fdfcf8"/>'); x+=3.2
s.append('</g>'); o.append(''.join(s))
# copper bass strings, overstrung at an angle
c=['<g stroke-linecap="round">']
for i in range(16):
    x0=70+i*5.6; x1=96+i*7.2
    c.append(f'<path d="M{f(x0)} 300L{f(x1)} 58" stroke="#8c4f22" stroke-width="2.4"/><path d="M{f(x0)} 300L{f(x1)} 58" stroke="#d08a4e" stroke-width=".9"/>')
c.append('</g>'); o.append(''.join(c))
# dampers
d=[]
x=66
while x<470:
    d.append(f'<rect x="{f(x)}" y="278" width="5" height="16" rx="1" fill="#1b1714"/><rect x="{f(x)}" y="278" width="5" height="4" rx="1" fill="#4a423a"/>')
    x+=6.6
o.append(''.join(d))
o.append('<rect x="62" y="296" width="416" height="4" fill="#9e2b25"/>')
# pin field band
o.append('<rect x="62" y="300" width="416" height="48" fill="#b88d3d" opacity=".35"/>')
p=[]
for row,(yy,off) in enumerate([(312,0),(324,3.3),(336,0)]):
    x=70+off
    while x<474:
        p.append(f'<circle cx="{f(x)}" cy="{yy}" r="2.1" fill="#ece8df" stroke="#5a5550" stroke-width=".6"/>')
        x+=6.6
o.append(''.join(p))
# fallboard and keyboard
o.append('<rect x="40" y="352" width="460" height="10" fill="#0c0a09"/><rect x="40" y="358" width="16" height="46" rx="2" fill="url(#tnp-case)"/><rect x="484" y="358" width="16" height="46" rx="2" fill="url(#tnp-case)"/>')
n=28; w=428/n; k=[]
for i in range(n):
    x=56+i*w
    k.append(f'<rect x="{f(x)}" y="362" width="{f(w)}" height="42" fill="url(#tnp-wk)" stroke="#8d857a" stroke-width=".7"/>')
for i in range(n-1):
    if i%7 in (0,1,3,4,5):
        x=56+(i+1)*w-4.6
        k.append(f'<rect x="{f(x)}" y="362" width="9.2" height="26" rx="1.2" fill="url(#tnp-bk)"/>')
o.append(''.join(k))
o.append('<rect x="40" y="404" width="460" height="6" rx="2" fill="#0c0a09"/>')
SVG=''.join(o)
print(SVG)  # paste into TN_PIANO in v2.py
spots={"keys":(270,384),"action":(130,286),"pins":(410,324),"strings":(330,236),"case":(330,166)}
