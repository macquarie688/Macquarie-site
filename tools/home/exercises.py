"""The five hourly desk moves as cartoons (blog post two-minute-hourly-desk-reset).
python3 tools/home/exercises.py OUTDIR   writes ex-chin, ex-blades, ex-twist, ex-sitstand, ex-hip (.svg the man, -b.svg the woman)
The owner asked on 30 Dec 2026 for models here, not the doctors' faces."""
import sys,os,io,contextlib
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D)
def _slim(t):   # leaner arms and legs than the doctors' cartoons
    for a,b in(('ln(l1,28,INK)+ln(l1,20,SHIRT),ln(l2-9,28,INK)+ln(l2-9,20,SHIRT)','ln(l1,24.5,INK)+ln(l1,17,SHIRT),ln(l2-9,23,INK)+ln(l2-9,15.5,SHIRT)'),('re=ln(l1,20,SHIRT)','re=ln(l1,17,SHIRT)'),
      ('ln(l1,32,INK)+ln(l1,24,PANT),ln(l2-6,29,INK)+ln(l2-6,21,PANT);re=ln(l1,24,PANT)','ln(l1,28.5,INK)+ln(l1,21,PANT),ln(l2-6,24.5,INK)+ln(l2-6,17,PANT);re=ln(l1,21,PANT)'),("P('M-14 -6H14V5H-14Z',SHIRT,w=4)+P('M-11 -.500H11'","P('M-11.500 -6H11.500V5H-11.500Z',SHIRT,w=3.8)+P('M-9 -.500H9'")):
        assert t.count(a)==1,a;t=t.replace(a,b)
    return t
with contextlib.redirect_stdout(io.StringIO()): exec(_slim(open('/home/claude/m/anim.py').read()))
def trunk(i):
    if i<5: return 5+.5*i,21+.75*i,SHIRT
    if i<17: k=(i-5)/11;return 8+1.6*math.sin(math.pi*k)-5*k,24.7+1.4*math.sin(math.pi*min(1,k*1.15))-4.6*k*k,SHIRT
    return 3+.3*(i-17),10.5,BSD
HIPS=f'<path class="pf" d="M-28 -23L21.500 -17L22.500 0A23 23 0 0 1 -4 22A26 26 0 0 1 -29 0Z" fill="{PANT}" stroke="{INK}" stroke-width="4.200" stroke-linejoin="round"/>'
BELT=P('M-27 -14L19 -8',s='#4b434a',w=1.800)
import cari
MODEL=[dict(skin='#f0c4a0',sh='#dba27c',line='#a9694a',hair='#2c1d1b',hi='#5b4038',iris='#4a2c1c',lip='#c97a68',shirt='#2f6f9f'),
       dict(skin='#fae0c6',sh='#ecc09a',line='#b97a62',hair='#251a1f',hi='#7a5a5c',brow='#33262a',iris='#3a2219',lip='#d9596a',shirt='#e8798a')]
def mhead(w):
    """a made-up person: chin at 0,0, looking a little to the left like the doctors' heads"""
    m=MODEL[w];q=lambda d,s=INK,k=3.4:P(d,s=s,w=k);f=lambda d,c,o=1:f'<path d="{d}" fill="{c}"'+(f' opacity="{o}"' if o!=1 else '')+'/>'
    if w:
        back=(P('M16 -97C30 -118 64 -110 66 -82C67 -64 56 -54 60 -38C63 -26 73 -22 76 -9C65 -5 55 -9 50 -18C49 -11 51 -5 54 0C42 -4 35 -20 38 -40C41 -56 38 -70 22 -80Z',m['hair'],w=3.8)
              +q('M40 -99C54 -98 58 -84 55 -70C52 -56 50 -48 54 -34C56 -26 61 -20 66 -14M45 -88C50 -78 46 -66 44 -52C43 -40 43 -28 46 -18',m['hi'],2.2)+P('M27 -101C34 -99 38 -92 37 -84L30 -82C31 -89 28 -94 23 -96Z','#f2a3ad',w=3))
        face='M-27 -58C-29 -40 -25 -23 -15 -10C-10 -3 -5 0 -1 0C5 0 12 -6 18 -13C27 -25 31 -40 31 -56C31 -82 17 -91 1 -91C-17 -91 -26 -80 -27 -58Z'
        hair='M-29 -43C-39 -80 -25 -109 5 -109C35 -108 43 -80 36 -48L31 -41C33 -58 27 -72 11 -85C5 -76 -10 -74 -19 -67C-25 -61 -28 -53 -29 -43Z'
        shine=q('M8 -90C-2 -84 -15 -83 -23 -73M3 -100C-9 -99 -19 -92 -25 -82M17 -92C27 -84 33 -72 34 -58',m['hi'],2.2)+P('M31 -47C37 -37 30 -28 35 -13C28 -18 25 -31 28 -46Z',m['hair'],w=2)+P('M-28 -50C-34 -39 -28 -31 -33 -18C-27 -23 -24 -36 -26 -50Z',m['hair'],w=2)
    else:
        back='';face='M-28 -58C-30 -44 -29 -30 -25 -20C-22 -11 -13 -2 -5 0C2 1 10 -3 17 -10C26 -19 31 -36 32 -54C33 -82 18 -92 0 -92C-20 -92 -28 -80 -28 -58Z'
        hair='M-29 -54C-33 -64 -34 -74 -30 -82C-40 -100 -20 -114 0 -109C8 -116 30 -110 36 -92C40 -78 37 -62 33 -46L29 -46C30 -56 29 -64 25 -73C10 -68 -8 -71 -20 -81C-25 -74 -28 -64 -29 -54Z'
        shine=q('M-22 -88C-20 -100 -6 -104 4 -99M0 -86C10 -84 20 -86 28 -94M10 -104C20 -104 29 -97 31 -86',m['hi'],2.4)
    y=-43;L,R=(-14.5,6.6),(10,7.2);eyes=''
    for x,r in(L,R):
        h=8.5 if w else 7.5
        eyes+=(f(f'M{x-r} {y+1.5}Q{x-1} {y-h-1.5} {x+r} {y}Q{x+1} {y+(8.5 if w else 6.5)} {x-r} {y+1.5}Z','#fff')+f'<ellipse cx="{x-.6}" cy="{y-(.6 if w else .2)}" rx="{4.3 if w else 3.8}" ry="{5 if w else 4.2}" fill="{m["iris"]}"/><circle cx="{x-.6}" cy="{y}" r="2.200" fill="#170d0b"/><circle cx="{x-2}" cy="{y-2}" r="1.500" fill="#fff"/>'
              +q(f'M{x-r-.5} {y+1.6}Q{x-1} {y-h-2} {x+r+.5} {y-.4}','#1d1210',2.3 if w else 2.2))
    if w: eyes+=q(f'M{L[0]-L[1]-.3} {y+.8}l-3 -2.200M{R[0]+R[1]+.3} {y-.6}l3.600 -2.600','#1d1210',2)
    br=(f('M-23 -55C-18 -57.500 -12 -58 -7 -57L-7.300 -55C-12 -56 -18 -55.500 -23 -55Z',m['brow'])+f('M3 -57C9 -58.500 16 -58.500 21.500 -55.500C16 -56.500 9 -56.500 3.300 -55Z',m['brow'])) if w else (f('M-24 -53C-19 -59.500 -11 -59.500 -6 -56L-7 -52.500C-12 -55 -18 -55 -24 -53Z',m['hair'])+f('M2 -56C8 -61 17 -60.500 23 -54C16 -56.500 9 -56.500 3 -52.500Z',m['hair']))
    nose=q('M-7 -31C-8.500 -28.500 -7 -26.500 -3 -27.500',m['line'],1.9) if w else q('M-5 -38C-6.500 -33 -9 -30 -8.500 -28C-7 -25.800 -3.500 -26 -1.500 -27.500',m['line'],2)
    mouth=(f('M-13 -18.500C-9 -20 -6 -20 -3 -19C1 -20.200 5 -20.400 10 -20C6 -9.500 -9 -8.500 -13 -18.500Z',m['lip'])+f('M-10.500 -17.700C-4 -16.700 2 -17 7.500 -18.600C4 -12.600 -7 -12 -10.500 -17.700Z','#fff')) if w else (f('M-12 -18C-6 -16.500 3 -16.700 9 -19.500C6 -10.500 -8 -9 -12 -18Z','#fff')+q('M-13 -18.500C-6 -16.700 3 -16.900 10.500 -20.500',m['line'],2.2)+q('M-9.500 -13C-6 -9.500 2 -10 5.500 -14.500',m['line'],2))
    ck=f'<ellipse cx="-19" cy="-28" rx="5.500" ry="3.500" fill="#ff7f7a" opacity="{.42 if w else .2}"/><ellipse cx="17" cy="-29" rx="6.500" ry="3.800" fill="#ff7f7a" opacity="{.42 if w else .2}"/>'
    side=f('M31 -58C31 -40 27 -24 18 -13C12 -6 5 -1 0 -1C12 -12 20 -30 22 -54Z',m['sh'],.45)
    top_=f('M-26 -64C-18 -58 6 -60 17 -73C24 -68 28 -62 30 -54L30 -76L10 -90L-20 -86Z',m['sh'],.45)
    ear=P('M29 -50C37 -56 43 -48 39 -38C36 -31 31 -29 28 -32Z',m['skin'],w=3.6)+q('M33 -46C37 -46 37 -40 34 -37',m['line'],1.8)+('<circle cx="34" cy="-29" r="2.400" fill="#ffd36b" stroke="#a9742a" stroke-width="1"/>' if w else '')
    return back+ear+f(face,m['skin'])+side+('' if w else top_)+P(face,w=3.6)+ck+f'<g class="blink">{eyes}</g>'+br+nose+mouth+P(hair,m['hair'],w=3.6)+shine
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
X['phone']=SC['phone'];X['slouch']=SC['desk']   # the sitting-badly cartoon, with a model
def build(k,w):
    b,c=X[k];b=one(b,0);h=cari.head(0,'smile','');assert h in b;m=MODEL[w]
    b=b.replace(h,mhead(w)).replace('V186L-37 200V223H37V200L39 186V','V180L-33 203V223H33V203L39 180V').replace('M-38 225L-41 328H-5L-1 270H1L5 328H41L38 225Z','M-34 225L-37 328H-6L-1 270H1L6 328H37L34 225Z').replace('M-38 221H38V230H-38Z','M-34 221H34V230H-34Z').replace('M-35 229.500H35','M-31 229.500H31').replace(SHIRT,m['shirt']).replace(BSK,m['skin']).replace(BSD,m['skin']).replace(cari.SHADE,'#0000001a').replace('#d6cad4','#ffffff66').replace('#cfc3cf','#ffffff88').replace('#b9a9b4','#ffffff')
    if w: b=b.replace('#4a2e24',m['hair'])
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 400"><style>{COM}{fix(c)}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>{b}</svg>'
if __name__=='__main__':
    o=sys.argv[1];os.makedirs(o,exist_ok=True)
    for k in X:
        for w in(0,1): open(f'{o}/ex-{k}{"-b" if w else ""}.svg','w').write(build(k,w))
    print(list(X))
