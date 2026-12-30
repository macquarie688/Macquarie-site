"""The five hourly desk moves as cartoons (blog post two-minute-hourly-desk-reset).
python3 tools/home/exercises.py OUTDIR   writes ex-chin, ex-blades, ex-twist, ex-sitstand, ex-hip (.svg Dr Disney, -b.svg Dr Ayden)"""
import sys,os,io,contextlib
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D)
with contextlib.redirect_stdout(io.StringIO()): exec(open('/home/claude/m/anim.py').read())
import swapfaces as W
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
X['chin']=(zoom(1.5,246,146,seat+s[0]+desk0+arrow('M322 118H280','M295 103L280 118L295 133')),s[1]+on(5,20,78))
# 2 shoulder blades: elbows go back; the round window shows the back
ARM=dict(ft=(48,75),bt=(36,75));b0=dict(ARM,t=1.3,c=.6,h=-8,fa=(-6,-88),ba=(-2,-88));b1=dict(ARM,t=-.7,l=-.3,c=-.4,h=4,fa=(54,-96),ba=(50,-96))
s=scene(196,274,[('0%,18%,100%',b0),('42%,74%',b1)],5,sk(b0['h']))
blade=lambda q:f'<g transform="scale({q},1)"><path class="arm" d="M62 -34C80 -28 84 0 82 62" fill="none" {O} style="stroke-width:30"/><path d="M62 -34C80 -28 84 0 82 62" fill="none" stroke="#fff" stroke-width="21" stroke-linecap="round"/><g class="{"sr" if q>0 else "sl_"}"><path d="M20 -26Q40 -40 52 -32Q50 -14 40 4Q32 24 24 26Q18 2 20 -26Z" fill="#ffe3a6" {O}/><path d="M22 -14L50 -26" {O} style="stroke-width:4"/></g></g>'
spin=''.join(f'<rect x="-6" y="{y}" width="12" height="11" rx="3" fill="#efa3b4" stroke="{INK}" stroke-width="3"/>' for y in range(-52,74,14))
win=g(462,132,f'<clipPath id="cw"><circle r="98"/></clipPath><circle r="98" fill="#dff0ea"/><g clip-path="url(#cw)"><path d="M-20 -66V-54Q-24 -46 -60 -40L-54 100H54L60 -40Q24 -46 20 -54V-66" fill="#fff" {O}/>{blade(1)}{blade(-1)}{spin}<path d="M-26 -110H26V-70Q0 -56 -26 -70Z" fill="{HAIR}" {O}/>'+arrow('M50 48H22','M34 36L22 48L34 60')+arrow('M-50 48H-22','M-34 36L-22 48L-34 60')+f'</g><circle r="98" fill="none" {O} style="stroke-width:6"/>')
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
def build(k,w):
    b,c=X[k];s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 400"><style>{COM}{fix(c)}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>{one(b,w)}</svg>'
    if w: s=s.replace(BSK,SK[1]).replace(BSD,SD[1])
    W.used=set();W.log=[]
    t=W.heads(s.replace('<g><path d="M-36 -74C-49','<g class="ha"><path d="M-36 -74C-49').replace('<g><path d="M-41 -76C-50','<g class="hb"><path d="M-41 -76C-50'))
    assert t!=s;i=t.index('>')+1;return W.css(t[:i]+W.defs()+t[i:])
if __name__=='__main__':
    o=sys.argv[1];os.makedirs(o,exist_ok=True)
    for k in X:
        for w in(0,1): open(f'{o}/ex-{k}{"-b" if w else ""}.svg','w').write(build(k,w))
    print(list(X))
