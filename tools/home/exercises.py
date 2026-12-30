"""The five hourly desk moves as cartoons (blog post two-minute-hourly-desk-reset).
python3 tools/home/exercises.py OUTDIR   writes ex-chin, ex-blades, ex-twist, ex-sitstand, ex-hip (.svg the man, -b.svg the woman)
The owner asked on 30 Dec 2026 for models here, not the doctors' faces."""
import sys,os,io,contextlib
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D)
with contextlib.redirect_stdout(io.StringIO()): exec(open('/home/claude/m/anim.py').read())
import cari
MODEL=[dict(skin='#edbd98',line='#b97a58',hair='#33231f',shirt='#a9d3ec'),dict(skin='#f7d2b4',line='#c98a68',hair='#5a3524',shirt='#f6b3a6')]
def mhead(w):
    """a made-up person: chin at 0,0, looking a little to the left like the doctors' heads"""
    m=MODEL[w];q=lambda d,s=INK,k=3.4:P(d,s=s,w=k)
    back=f'<circle cx="31" cy="-88" r="15" fill="{m["hair"]}" stroke="{INK}" stroke-width="4"/>' if w else ''
    hair=('M-30 -46C-38 -82 -20 -102 6 -101C32 -100 42 -78 36 -46L30 -40C31 -56 28 -64 20 -73C8 -66 -8 -64 -18 -68C-25 -62 -28 -56 -30 -46Z' if w else 'M-30 -54C-36 -80 -24 -98 -4 -99C4 -105 26 -100 33 -86C38 -76 36 -62 33 -48L28 -52C29 -62 26 -68 21 -73C8 -78 -8 -70 -23 -74C-28 -68 -29 -62 -30 -54Z')
    return (back+P('M29 -52C38 -57 43 -48 39 -39C36 -32 31 -31 28 -33Z',m['skin'],w=4)
     +P('M-28 -60C-31 -40 -28 -20 -16 -7C-9 1 3 2 11 -4C24 -13 31 -30 32 -52C33 -82 18 -90 0 -90C-18 -90 -26 -80 -28 -60Z',m['skin'],w=4)
     +'<ellipse cx="-19" cy="-25" rx="6" ry="4" fill="#ff8f80" opacity=".45"/><ellipse cx="17" cy="-26" rx="7" ry="4.500" fill="#ff8f80" opacity=".45"/>'
     +f'<g class="blink"><ellipse cx="-15" cy="-41" rx="3.600" ry="5" fill="{INK}"/><ellipse cx="9" cy="-41" rx="3.800" ry="5" fill="{INK}"/><circle cx="-16.200" cy="-43" r="1.300" fill="#fff"/><circle cx="7.800" cy="-43" r="1.300" fill="#fff"/>'+(q('M-19 -44l-4 -3M13.500 -44l4 -3',k=2.6) if w else '')+'</g>'
     +q('M-21 -54Q-15 -58 -9 -54M3 -54Q10 -59 17 -54',m['hair'],3.6)+q('M-6 -38C-10 -31 -11 -28 -5 -28',m['line'],2.8)+P('M-13 -20Q-3 -17 9 -21Q6 -9 -3 -9Q-11 -10 -13 -20Z','#fff',w=3)
     +P(hair,m['hair'],w=4))
sk=lambda h=0:f'<g transform="rotate({h})">'+skull('smile')+'</g>'   # scene() leaves out the first pose's head angle
GR='#2f8f6b'
def arrow(d,head,cls='ar'):
    q=lambda c,w:f'<path d="{d}{head}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    return f'<g class="{cls}">{q("#fff",17)}{q(GR,9)}</g>'
def on(d,a,b,cls='ar'): return f'.{cls}{{animation:{cls} {d}s linear infinite}}@keyframes {cls}{{0%,{a}%{{opacity:0}}{a+5}%,{b}%{{opacity:1}}{b+5}%,100%{{opacity:0}}}}'
def zoom(k,x,y,s): return f'<g transform="translate({300-k*x:g},{200-k*y:g}) scale({k})">{s}</g>'
X={}
desk0=f'<path d="M300 222H700M320 222V352" fill="none" {O} style="stroke-width:10"/>'+g(322,215,laptop)
seat=FL+sh(230,356,160)+g(204,279,chair)
LAP=dict(ft=(48,75),bt=(36,75),fh=(44,-16),bh=(38,-14))
# 1 chin tuck: the head glides back level, neck long
f0=dict(LAP,c=4.4,h=-31,t=.5);f1=dict(LAP,c=-1.7,h=12,t=-.3)
s=scene(196,274,[('0%,22%,100%',f0),('46%,76%',f1)],5,sk(f0['h']))
X['chin']=(zoom(1.8,246,164,seat+s[0]+desk0+arrow('M312 140H276','M289 127L276 140L289 153')),s[1]+on(5,20,78))
# 2 shoulder blades: elbows go back; the round window shows the back
ARM=dict(ft=(48,75),bt=(36,75));b0=dict(ARM,t=1.3,c=.6,h=-8,fa=(-6,-88),ba=(-2,-88));b1=dict(ARM,t=-.7,l=-.3,c=-.4,h=4,fa=(54,-96),ba=(50,-96))
s=scene(196,274,[('0%,18%,100%',b0),('42%,74%',b1)],5,sk(b0['h']))
blade=lambda q:f'<g transform="scale({q},1)"><path class="arm" d="M62 -34C80 -28 84 0 82 62" fill="none" {O} style="stroke-width:30"/><path d="M62 -34C80 -28 84 0 82 62" fill="none" stroke="#ffffff" stroke-width="21" stroke-linecap="round"/><g class="{"sr" if q>0 else "sl_"}"><path d="M20 -26Q40 -40 52 -32Q50 -14 40 4Q32 24 24 26Q18 2 20 -26Z" fill="#ffe3a6" {O}/><path d="M22 -14L50 -26" {O} style="stroke-width:4"/></g></g>'
spin=''.join(f'<rect x="-6" y="{y}" width="12" height="11" rx="3" fill="#efa3b4" stroke="{INK}" stroke-width="3"/>' for y in range(-52,74,14))
win=g(462,132,f'<clipPath id="cw"><circle r="98"/></clipPath><circle r="98" fill="#dff0ea"/><g clip-path="url(#cw)"><path d="M-20 -66V-54Q-24 -46 -60 -40L-54 100H54L60 -40Q24 -46 20 -54V-66" fill="#ffffff" {O}/>{blade(1)}{blade(-1)}{spin}<path d="M-26 -110H26V-70Q0 -56 -26 -70Z" fill="#4a2e24" {O}/>'+arrow('M50 48H22','M34 36L22 48L34 60')+arrow('M-50 48H-22','M-34 36L-22 48L-34 60')+f'</g><circle r="98" fill="none" {O} style="stroke-width:6"/>')
X['blades']=(zoom(1.1,256,190,seat+s[0])+win,s[1]+on(5,16,76)+'.sr,.sl_{animation:sr 5s ease-in-out infinite}@keyframes sr{0%,18%,100%{transform:translateX(9px) rotate(-7deg)}42%,74%{transform:translateX(-10px)}}')
# 3 seated twist: legs stay, the upper body turns to face us
def side(p):
    q=solve(p);save=list(V)
    for i,(h,w,r,b) in enumerate(save): V[i]=(h,w,r,b+q.get(r,0))
    U=SHOULDER+1;farm=limb(*SH,*q['fa'],'','',A1,A2,hand());barm=limb(*SH,*q['ba'],'','',A1,A2,hand())
    bk=limb(0,0,*q['bl'],'','',L1,L2,shoe(),'',q['bo']);fr=limb(1,2,*q['fl'],'','',L1,L2,shoe(),'',q['fo'])
    up=chain('b',barm,upto=U)+chain('out')+chain('main')+chain('x')+chain('h',hd=skull('smile'))+chain('f',farm,upto=U)
    V[:]=save;return up,bk,HIPS+fr
u_,lb_,lf_=side(dict(LAP,fh=(46,-22),bh=(40,-18)))
fr=front('smile',L=(5,-3),R=(-3,-4),legs='<g></g>')
fr=fr.replace('class="tb"','').replace('class="fh"','class="fh"')
X['twist']=(zoom(1.12,252,204,seat+g(196,274,lb_)+f'<g class="ua"><g transform="translate(196,274)">{u_}</g></g>'+g(196,274,lf_)+f'<g class="ub"><g transform="translate(194,32)">{fr}</g></g>'+arrow('M388 128C410 190 370 216 322 212','M340 194L322 212L340 230')),
 '.ua{transform-origin:200px 0;animation:ua 6s linear infinite}@keyframes ua{0%,20%{transform:none;opacity:1;animation-timing-function:ease-in}30%{transform:scaleX(.7);opacity:1}30.1%,83.9%{transform:scaleX(.7);opacity:0}84%{transform:scaleX(.7);opacity:1;animation-timing-function:ease-out}94%,100%{transform:none;opacity:1}}'
 '.ub{transform-origin:196px 0;animation:ub 6s linear infinite}@keyframes ub{0%,29.9%{transform:scaleX(.72);opacity:0}30%{transform:scaleX(.72);opacity:1;animation-timing-function:ease-out}42%,72%{transform:none;opacity:1;animation-timing-function:ease-in}84%{transform:scaleX(.72);opacity:1}84.1%,100%{transform:scaleX(.72);opacity:0}}'
 '.fh{transform-origin:0 0;animation:fh 6s ease-in-out infinite}@keyframes fh{0%,34%,80%,100%{transform:none}48%,70%{transform:translateX(-5px) rotate(-4deg)}}'+on(6,18,72))
# 4 sit to stand, arms out in front, no hands on the chair
F=dict(ft=(32,75),bt=(20,75))
ss=dict(F,fh=(62,-66),bh=(56,-62));sl=dict(F,x=4,r=30,l=1,h=-24,fh=(98,-44),bh=(92,-40));su=dict(F,x=22,y=-18,fh=(82,-84),bh=(76,-80));sm=dict(F,x=22,y=2,r=22,h=-16,fh=(104,-56),bh=(98,-52))
s=scene(196,274,[('0%,10%,100%',ss),('24%',sl),('36%',sm),('48%,62%',su),('76%',sm),('88%',sl)],5,skull('smile'))
X['sitstand']=(zoom(1,262,190,seat+s[0]+arrow('M372 262V170','M354 188L372 170L390 188','au')+arrow('M372 170V262','M354 244L372 262L390 244','ad')),s[1]+on(5,14,46,'au')+on(5,64,92,'ad'))
# 5 hip stretch: long step, tailbone tucked, hip moves forward
h0=dict(ft=(40,80),bt=(-40,80),x=-8,fh=(12,-14),bh=(8,-14),fe=1,be=1,l=-1.4);h1=dict(ft=(40,80),bt=(-40,80),x=9,y=1,r=-4,l=1.4,h=3,fh=(28,-10),bh=(24,-10),fe=1,be=1)
s=scene(270,269,[('0%,16%,100%',h0),('42%,76%',h1)],5,skull('smile'))
X['hip']=(zoom(1.04,276,190,FL+sh(272,356,170)+f'<path d="M424 222H640M440 222V352" fill="none" {O} style="stroke-width:10"/>'+s[0]+f'<g class="ar"><circle cx="290" cy="284" r="17" fill="#ff8a3c" opacity=".45"/><circle cx="290" cy="284" r="9" fill="#ffb35c"/></g>'+arrow('M322 262H372','M356 246L372 262L356 278')),s[1]+on(5,14,78))
X['slouch']=SC['desk']   # the sitting-badly cartoon, with a model
def build(k,w):
    b,c=X[k];b=one(b,0);h=cari.head(0,'smile','');assert h in b;m=MODEL[w]
    b=b.replace(h,mhead(w)).replace(SHIRT,m['shirt']).replace(BSK,m['skin']).replace(BSD,m['skin']).replace(cari.SHADE,'#0000001a').replace('#d6cad4','#ffffff66').replace('#cfc3cf','#ffffff88').replace('#b9a9b4','#ffffff')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 400"><style>{COM}{fix(c)}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>{b}</svg>'
if __name__=='__main__':
    o=sys.argv[1];os.makedirs(o,exist_ok=True)
    for k in X:
        for w in(0,1): open(f'{o}/ex-{k}{"-b" if w else ""}.svg','w').write(build(k,w))
    print(list(X))
