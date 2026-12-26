"""Extra activities for the bottom of the animated home page. Run after anim.py is importable; used by rotate.py"""
import math,io,contextlib
src=open('/home/claude/m/anim.py').read()
with contextlib.redirect_stdout(io.StringIO()): exec(src)
ball=lambda c,det:f'<circle r="24" fill="{c}" {O}/>{det}'
soccer=ball('#fff',f'<path d="M0 -9L9 -2L5 8H-5L-9 -2Z" fill="{INK}"/><path d="M0 -9V-23M9 -2L22 -7M5 8L13 19M-5 8L-13 19M-9 -2L-22 -7" stroke="{INK}" stroke-width="3.5"/>')
hoop=ball('#f08a3c',f'<path d="M-24 0H24M0 -24V24M-17 -17Q-5 0 -17 17M17 -17Q5 0 17 17" fill="none" stroke="{INK}" stroke-width="3.5"/>')
tree=lambda x:g(x,0,f'<path d="M0 352V268" {O} style="stroke-width:7"/><path d="M0 276q-36 -8 -32 -38q10 -38 34 -38q36 4 32 40q-6 34 -34 36" fill="#8fc7b0" {O}/>')
S0=dict(ft=(14,93),bt=(-10,93))
OU2='smile>ouch'
def inj(d,a,b,px,py,k='bang'):
    """from a% to b% of the loop: ouch face, red pain mark at (px,py)"""
    css=(f'.f1{{animation:fx {d}s linear infinite}}.f2{{animation:fy {d}s linear infinite}}@keyframes fx{{0%,{a}%{{opacity:1}}{a}.1%,{b}%{{opacity:0}}{b}.1%,100%{{opacity:1}}}}@keyframes fy{{0%,{a}%{{opacity:0}}{a}.1%,{b}%{{opacity:1}}{b}.1%,100%{{opacity:0}}}}'
     f'.ow{{animation:ow {d}s linear infinite}}@keyframes ow{{0%,{a}%{{opacity:0}}{a+2}%,{b-1}%{{opacity:1}}{b}%,100%{{opacity:0}}}}.pp{{animation:pp .7s ease-in-out infinite}}@keyframes pp{{50%{{transform:scale(1.18)}}}}')
    m=''.join(f'<path d="M{34*math.cos(t):.0f} {34*math.sin(t):.0f}L{52*math.cos(t):.0f} {52*math.sin(t):.0f}" stroke="{HOT}" stroke-width="7" stroke-linecap="round"/>' for t in [math.pi*x/4 for x in range(8)])
    return g(px,py,f'<g class="pp"><circle r="26" fill="{HOT}" opacity=".32"/><circle r="14" fill="{HOT}" opacity=".5"/>{m}</g>','ow'),css
def dizzy(x,y): return g(x,y,star(-34,0,10)+star(0,-16,12)+star(34,0,10),'ow')
def pct(ps,a,b):   # squeeze a 0-100 list into a..b
    return [(f'{a+(b-a)*float(t.strip("%"))/100:.4g}%',p) for t,p in ps]
BACK=dict(r=-88,y=72,fl=(-34,58),bl=(-12,22),fa=(-150,-20),ba=(-60,-20),h=8)     # flat on his back
FACE=dict(r=80,y=56,fl=(10,40),bl=(-4,14),fa=(-150,-20),ba=(-120,-30),h=-26)      # face down
def put(k,pre,sc,post,css): SC[k]=(pre+sc[0]+post,sc[1]+css)
# soccer: kicks, slips, lands on his back
m,c=inj(6,42,90,262,322)
goal=f'<path d="M486 354V196H572" fill="none" {O} style="stroke-width:8"/><path d="M486 226H572M486 258H572M486 290H572M486 322H572M512 198V352M540 198V352" stroke="{INK}" stroke-width="2" opacity=".35"/>'
kb=dict(bt=(-6,93),r=2)
K=lambda **k:dict(kb,**k)
put('soccer',goal+FL,scene(222,HIP,[('0%,6%,100%',K(fl=(-8,14),fa=(18,-30),ba=(-34,-30))),('14%',K(fl=(44,58),fa=(-50,-24),ba=(40,-20),r=8,h=-4)),('22%',K(fl=(-60,8),fa=(46,-20),ba=(-62,-20),r=-8,h=6)),('32%',dict(r=-46,x=26,y=-14,fl=(-60,14),bl=(-44,20),fa=(-140,-20),ba=(-110,-20))),('41%,88%',dict(BACK,x=54)),('96%',K(fl=(-8,14),fa=(18,-30),ba=(-34,-30)))],6,skull(OU2)),
 g(296,330,soccer,'kb')+m+dizzy(86,216),c+'.kb{animation:kb 6s linear infinite}@keyframes kb{0%,20%{transform:none}28%{transform:translate(118px,-150px) rotate(240deg)}35%{transform:translate(222px,-62px) rotate(420deg)}39%,90%{transform:translate(216px,0) rotate(460deg)}100%{transform:none}}')
# running: trips over a stone
m,c=inj(6,52,92,306,300)
rc=cyc(40,92,42,88,9,12);rn=pct(rc,0,15)+pct(rc[1:],15,30)+pct(rc[1:],30,44)
put('run',f'<path d="M40 356H560" {O}/><path d="M70 150H140M50 204H150M84 256H138" stroke="{RED}" stroke-width="6" stroke-linecap="round" class="wd"/>',
 scene(200,260,[(t,dict(p,x=-60+90*float(t[:-1])/44)) for t,p in rn]+[('49%',dict(r=44,x=70,y=8,fl=(30,30),bl=(-10,60),fa=(-130,-10),ba=(-110,-10),h=-16)),('54%,90%',dict(FACE,x=96)),('99.9%',dict(rn[0][1],x=-60))],6,skull(OU2),ease='linear',S=.95),
 f'<path d="M286 356q2 -24 24 -24q20 2 24 24Z" fill="#a9a3ab" {O} class="sn"/>'+sun+m+dizzy(480,232),c+f'.wd{{animation:wd 6s linear infinite}}@keyframes wd{{0%,42%{{opacity:1}}48%,96%{{opacity:0}}100%{{opacity:1}}}}.sp{{animation:sp 14s linear infinite}}@keyframes sp{{to{{transform:rotate(360deg)}}}}')
# basketball: lands on a rolled ankle, hops holding it
dr=lambda a,b,y:dict(S0,ft=(20,92),bt=(-16,92),r=9,fa=(a,b),ba=(20,-46),h=-6,y=y)
m,c=inj(6,48,92,284,320)
dd=[]
for i in range(3): dd+=[(f'{i*11:g}%',dr(-44,-34,0)),(f'{i*11+5.5:g}%',dr(-30,-22,5))]
hop=lambda y:dict(bl=(4,4),fl=(-74,58),fa=(-46,-34),ba=(-58,-26),r=14,y=y,h=-16)
put('basketball',FL+f'<path d="M520 354V118" {O} style="stroke-width:9"/><rect x="470" y="66" width="58" height="74" rx="5" fill="#fff" {O}/><path d="M424 134H470" {O} style="stroke-width:7;stroke:{RED}"/><path d="M428 138L436 176H460L466 138M436 176L450 138L460 176" fill="none" stroke="{INK}" stroke-width="3"/>',
 scene(240,HIP,dd+[('33%',dr(-44,-34,0)),('41%',dict(fl=(20,40),bl=(-10,30),r=2,y=-34,fa=(-160,-10),ba=(-150,-20),h=6)),('47%',dict(ft=(26,92),bt=(-12,92),r=20,y=10,fa=(-60,-20),ba=(40,-20),h=-10)),('54%',hop(0)),('60%',hop(-16)),('66%',hop(0)),('72%',hop(-16)),('78%',hop(0)),('84%',hop(-16)),('90%',hop(0)),('100%',dr(-44,-34,0))],6,skull(OU2)),
 g(322,262,hoop,'bb_')+m,c+'.bb_{animation:bb_ 6s infinite linear}@keyframes bb_{0%,11%,22%,33%{transform:none;animation-timing-function:cubic-bezier(.5,0,.9,.6)}5.5%,16.5%,27.5%{transform:translateY(68px);animation-timing-function:cubic-bezier(.1,.4,.5,1)}41%{transform:translate(-14px,-200px)}47%{transform:translate(118px,-140px)}54%{transform:translate(128px,68px)}62%,94%{transform:translate(230px,68px) rotate(240deg)}99.9%{transform:none}}')
# golf: the swing locks his back
club=f'<g transform="translate(2,8) rotate(-14)"><path d="M0 -8V92" {O} style="stroke-width:6"/><path d="M-3 86H20Q24 98 12 99H-3Z" fill="#cfd6dd" {O}/></g>'
gp=lambda a,b,**k:dict(S0,ft=(20,92),bt=(-18,92),fa=(a,b),ba=(a+8,b),**k)
m,c=inj(6,42,92,196,248)
put('golf',f'<path d="M300 353H556" stroke="#8fc7b0" stroke-width="12" stroke-linecap="round"/>'+FL+f'<path d="M520 352V200" {O} style="stroke-width:6"/><path d="M520 202L566 220L520 240Z" fill="{RED}" {O}/>',
 scene(206,HIP,[('0%,6%,100%',gp(-34,-8,r=10,h=-8)),('22%,26%',gp(-222,-46,r=-5,l=-1.4,h=2)),('31%',gp(-34,-8,r=10,h=-8)),('37%,41%',gp(-116,-6,r=-6,l=-1.4,h=6)),('47%',dict(S0,ft=(20,92),bt=(-18,92),fa=(-40,-6),ba=(62,-104),r=30,l=2,h=-14)),('56%',dict(S0,ft=(20,92),bt=(-18,92),fa=(-52,-6),ba=(62,-104),r=36,l=2.4,h=-22)),('66%',dict(S0,ft=(20,92),bt=(-18,92),fa=(-48,-6),ba=(62,-104),r=32,l=2.2,h=-14)),('78%',dict(S0,ft=(20,92),bt=(-18,92),fa=(-52,-6),ba=(62,-104),r=36,l=2.4,h=-22)),('90%',dict(S0,ft=(20,92),bt=(-18,92),fa=(-48,-6),ba=(62,-104),r=32,l=2.2,h=-14))],6,skull(OU2),hold=club),
 g(334,340,f'<circle r="8" fill="#fff" {O} style="stroke-width:4"/>','gb')+m,c+'.gb{animation:gb 6s linear infinite}@keyframes gb{0%,31%{transform:none;opacity:1}42%{transform:translate(120px,-190px)}50%{transform:translate(262px,-250px);opacity:1}50.1%,97%{transform:none;opacity:0}100%{opacity:1}}')
# pickleball: overhead smash, shoulder goes
pad=f'<g transform="translate(2,8) rotate(-20)"><path d="M0 -4V30" {O} style="stroke-width:12"/><rect x="-24" y="28" width="48" height="58" rx="18" fill="#3f8fc0" {O}/><path d="M-13 42V70" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".5"/></g>'
pk=f'<circle r="15" fill="#d8e84a" {O}/><path d="M-6 -5h.1M5 -6h.1M0 3h.1M-7 6h.1M7 5h.1" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
m,c=inj(6,46,92,232,190)
hs=lambda r,h:dict(S0,ft=(20,92),bt=(-20,92),fa=(8,-4),ba=(-44,-122),r=r,h=h)
rl=[('0%,100%',dict(S0,ft=(20,92),bt=(-20,92),fa=(-70,-40),ba=(24,-50))),('9%',dict(S0,ft=(20,92),bt=(-20,92),fa=(-96,-10),ba=(24,-50),r=6)),('18%',dict(S0,ft=(20,92),bt=(-20,92),fa=(-60,-50),ba=(24,-50))),('30%',dict(S0,ft=(20,92),bt=(-20,92),fa=(-205,-60),ba=(-120,-20),r=-8,h=8)),('38%',dict(S0,ft=(20,92),bt=(-20,92),fa=(-150,-6),ba=(-40,-40),r=6,h=0)),('46%',hs(16,-14)),('57%',hs(22,-22)),('68%',hs(16,-14)),('79%',hs(22,-22)),('90%',hs(16,-14))]
put('pickleball',FL+f'<path d="M420 354V262" {O} style="stroke-width:9"/><path d="M420 268L560 284M420 290L560 306M420 312L560 328M420 334L560 348M446 270V354M476 274V354M506 278V354M536 282V354" stroke="{INK}" stroke-width="2.500" opacity=".45"/><path d="M420 266L560 282" stroke="#fff" stroke-width="9"/><path d="M420 261L560 277" {O} style="stroke-width:4"/>',
 scene(214,HIP,rl,6,skull(OU2),hold=pad),g(330,186,pk,'pb')+m,c+'.pb{animation:pb 6s linear infinite}@keyframes pb{0%{transform:translate(150px,-40px)}9%{transform:none}20%{transform:translate(230px,-60px)}28%{transform:translate(120px,-150px)}37%{transform:translate(-36px,-128px)}46%{transform:translate(260px,40px);opacity:1}46.1%,96%{opacity:0;transform:translate(260px,-60px)}100%{opacity:1;transform:translate(150px,-40px)}}')
# badminton: lunges and the knee gives way
rk=f'<g transform="translate(2,8) rotate(-24)"><path d="M0 0V38" {O} style="stroke-width:8"/><ellipse cy="66" rx="21" ry="29" fill="#fff" {O}/><path d="M-8 40V92M8 40V92M-20 57H20M-20 74H20" stroke="{INK}" stroke-width="2.4"/></g>'
bq=dict(ft=(24,91),bt=(-24,91),ba=(20,-60))
m,c=inj(6,46,92,296,308)
kn=lambda h,y:dict(x=22,y=44+y,ft=(58,50-y),bt=(-52,48-y),r=20,fa=(-34,-10),ba=(-52,-10),h=h)
put('badminton',FL,scene(218,263,[('0%,100%',dict(bq,fa=(-104,-46))),('10%',dict(bq,fa=(-196,-74),l=-1.8,t=-1.2,h=-6,x=-5)),('16%',dict(bq,fa=(-96,-12),l=1.4,t=1,h=3,x=7)),('26%',dict(bq,fa=(-104,-46))),('38%',dict(x=26,y=30,ft=(66,62),bt=(-54,62),r=22,fa=(-84,-6),ba=(50,-20),h=-8)),('46%',kn(-20,0)),('57%',kn(-28,3)),('68%',kn(-20,0)),('79%',kn(-28,3)),('90%',kn(-20,0))],6,skull(OU2),hold=rk),
 g(420,120,f'<path d="M-7 8L-22 -30H22L7 8Z" fill="#fff" {O}/><path d="M-4 6L-9 -28M4 6L9 -28" stroke="{INK}" stroke-width="3"/><path d="M-9 8H9Q8 22 0 22T-9 8Z" fill="{RED}" {O}/>','sk')+m,
 c+'.sk{animation:sk 6s linear infinite}@keyframes sk{0%{transform:translate(120px,-90px) rotate(30deg)}15%{transform:translate(-22px,-34px) rotate(50deg)}17%{transform:translate(-6px,-46px) rotate(-120deg)}27%{transform:translate(120px,-120px) rotate(-130deg)}42%{transform:translate(20px,196px) rotate(10deg)}46%,94%{transform:translate(34px,212px) rotate(80deg)}95%{opacity:0}100%{opacity:1;transform:translate(120px,-90px) rotate(30deg)}}')
# skiing: catches an edge and ends up on his back, skis in the air
_sh=shoe
def shoe(): return f'<path d="M-62 17H64Q76 16 82 4" fill="none" {O} style="stroke-width:13"/><path d="M-62 17H64Q76 16 82 4" fill="none" stroke="#e0476a" stroke-width="5" stroke-linecap="round"/>'+_sh()
pole=f'<path d="M2 2L-26 96" {O} style="stroke-width:5"/><path d="M-34 84L-12 92" {O} style="stroke-width:4"/>'
sk=lambda y,r,h:dict(ft=(26,84),bt=(8,84),y=y,r=r,fa=(-26,-44),ba=(-10,-50),h=h)
m,c=inj(6,48,90,250,316)
sS=scene(230,266,[('0%,100%',sk(0,22,-12)),('9%',sk(8,26,-16)),('18%',sk(0,22,-12)),('27%',sk(8,26,-16)),('34%',sk(0,20,-10)),('40%',dict(r=-24,x=20,y=-50,fl=(-50,30),bl=(-20,40),fa=(-150,-20),ba=(-120,-20),h=10)),('47%,87%',dict(r=-86,x=52,y=54,fl=(-6,16),bl=(-34,30),fa=(-150,-16),ba=(-60,-20),h=10)),('95%',sk(0,22,-12))],6,skull(OU2),hold=pole,bhold=pole,S=.92)
shoe=_sh
fir=lambda x,y,k:(f'<g transform="translate({x},{y}) scale({k})">'+f'<path d="M0 0V-22" {O} style="stroke-width:9"/><path d="M-34 -18L0 -64L34 -18ZM-27 -46L0 -86L27 -46Z" fill="#5f9f86" {O}/></g>')
put('skiing',f'<path d="M0 150L130 60L230 140L350 40L480 150L600 80V400H0Z" fill="#dfeefa"/><path d="M0 356H600V400H0Z" fill="#fff"/>'+f'<g class="fr">{fir(120,352,1)}{fir(420,352,1.2)}{fir(720,352,1)}{fir(1020,352,1.2)}</g><path d="M0 356H600" {O}/><path d="M340 356q26 -26 56 0Z" fill="#fff" {O} class="bp"/>',sS,
 m+dizzy(96,214)+''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="#fff" stroke="{INK}" stroke-width="3" class="ow"/>' for x,y in((176,338),(330,330),(352,344),(150,346))),
 c+'.fr{animation:fr 6s linear infinite}@keyframes fr{0%{transform:none}42%,96%{transform:translateX(-600px)}96.1%,100%{transform:none}}.bp{animation:bp 6s linear infinite}@keyframes bp{0%,26%{transform:translateX(300px)}40%,100%{transform:translateX(-110px)}}')
# cycling: hits a stone, goes over the handlebars
# cycling
R_=62;CX,CY,SX,SY=296,296,262,196;k=.9
wh=f'<circle r="{R_}" fill="none" {O} style="stroke-width:9"/><circle r="{R_-9}" fill="none" stroke="#8f8288" stroke-width="2"/><path d="M0 {-R_+6}V{R_-6}M{-R_+6} 0H{R_-6}M-38 -38L38 38M-38 38L38 -38" stroke="{INK}" stroke-width="2" opacity=".5"/><circle r="6" fill="{INK}"/>'
ped=[]
for i in range(9):
    a=2*math.pi*i/8;t=lambda s:((CX+18*math.cos(a+s)-SX)/k,(CY+18*math.sin(a+s)-SY)/k-2)
    ped.append((f'{12.5*i:g}%',dict(r=26,ft=t(0),bt=t(math.pi),fh=(78,-52),bh=(74,-50),h=-22)))
pd=pct(ped,0,14)+pct(ped[1:],14,28)+pct(ped[1:],28,42)
m,ic=inj(6,51,91,318,300)
sC=scene(SX,SY,pd+[('47%',dict(r=64,x=110,y=-46,fl=(24,30),bl=(6,40),fa=(-150,-10),ba=(-130,-10),h=-10)),('53%,89%',dict(r=82,x=66,y=128,fl=(14,60),bl=(-6,20),fa=(-150,-20),ba=(-120,-30),h=-28)),('99.9%',ped[0][1])],6,skull(OU2),ease='linear',S=k)
hx,hy=SX+78*k,SY-52*k
frame=lambda c,w:f'<path d="M190 294L{CX} {CY}L258 214ZM258 214L{hx+14:.0f} 206L{CX} {CY}M410 294L{hx+4:.0f} {hy+8:.0f}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
bike=g(190,294,wh,'wh')+g(410,294,wh,'wh')+frame(INK,15)+frame('#3f8fc0',6)+f'<path d="M236 206H280" {O} style="stroke-width:12"/><path d="M{hx-10:.0f} {hy+4:.0f}H{hx+14:.0f}" {O} style="stroke-width:8"/><circle cx="{CX}" cy="{CY}" r="13" fill="#fff" {O}/>'
SC['cycling']=(f'<g transform="translate(42,52) scale(.86)"><g class="tr">{tree(560)}</g><path d="M-20 360H620" {O} stroke-dasharray="70 34" class="gd"/>'+f'<g class="jg">{bike}</g>{sC[0]}<path d="M478 360q2 -22 24 -22q20 2 24 22Z" fill="#a9a3ab" {O} class="bp"/>'+m+dizzy(520,246)+f'<path d="M60 170H112M40 222H104" stroke="{RED}" stroke-width="6" stroke-linecap="round" class="wd"/></g>',
 sC[1]+ic+GD(.7,104).replace('.gd{animation:gd .7s linear infinite}','.gd{animation:gd 6s linear infinite}').replace('@keyframes gd{to{stroke-dashoffset:104}}','@keyframes gd{0%{stroke-dashoffset:0}43%,96%{stroke-dashoffset:624}96.1%,100%{stroke-dashoffset:0}}')+'.wh{animation:sp 6s linear infinite}@keyframes sp{0%{transform:none}43%,96%{transform:rotate(1080deg)}100%{transform:rotate(1080deg)}}.bp{animation:bp 6s linear infinite}@keyframes bp{0%,24%{transform:translateX(160px)}43%,95%{transform:none}96%,100%{transform:translateX(160px)}}.jg{transform-origin:410px 356px;animation:jg 6s ease-in-out infinite}@keyframes jg{0%,42%{transform:none}48%{transform:rotate(26deg)}56%,90%{transform:none}100%{transform:none}}.wd{animation:wd 6s linear infinite}@keyframes wd{0%,42%{opacity:1}46%,96%{opacity:0}100%{opacity:1}}.tr{animation:tr 6s linear infinite}@keyframes tr{0%{transform:translateX(90px)}43%,96%{transform:translateX(-500px)}96.1%,100%{transform:translateX(90px)}}')
# MRT: runs for the train, twists his ankle, the doors close and it leaves
hop2=lambda y,x:dict(bl=(4,4),fl=(-74,58),fa=(-46,-34),ba=(-58,-26),r=14,y=y,h=-16,x=x)
rn=pct(rc,0,16)+pct(rc[1:],16,32)
ra=[(t,dict(p,x=-70+100*float(t[:-1])/32)) for t,p in rn]
m,c=inj(6,38,92,232,326)
def door(x,cls): return f'<g class="{cls}"><rect x="{x}" y="150" width="46" height="176" fill="#f3f5f7" {O}/><rect x="{x+9}" y="166" width="28" height="70" rx="5" fill="#bfe3f2" stroke="{INK}" stroke-width="4"/></g>'
train=(f'<g class="tn"><path d="M306 336V130Q306 104 332 104H900V336Z" fill="#e8ecef" {O}/><path d="M308 262H900V286H308Z" fill="{RED}"/><rect x="326" y="150" width="60" height="78" rx="8" fill="#bfe3f2" {O}/><rect x="520" y="150" width="120" height="78" rx="8" fill="#bfe3f2" {O}/><rect x="404" y="150" width="96" height="176" fill="#4b434a" {O}/>'
 +door(406,'dl')+door(452,'dq')+f'<text x="348" y="134" font-size="24" font-weight="700" font-family="\'Fira Sans\', sans-serif" fill="{RED}">MRT</text><path d="M306 336H900" {O}/></g>')
put('mrt',f'<path d="M0 346H600" stroke="#ffc93c" stroke-width="12"/>'+train+f'<path d="M0 356H600" {O}/>',
 scene(150,260,ra+[('38%',dict(ft=(56,90),bt=(14,90),r=22,x=36,y=10,fa=(-70,-20),ba=(40,-20),h=-10)),('45%',hop2(0,34)),('52%',hop2(-14,34)),('59%',hop2(0,34)),('66%',hop2(-14,34)),('73%',hop2(0,34)),('80%',hop2(-14,34)),('90%',hop2(0,34)),('99.9%',dict(ra[0][1]))],6,skull(OU2),ease='linear',S=.92),
 m,c+'.dl{animation:dl 6s linear infinite}.dq{animation:dq 6s linear infinite}@keyframes dl{0%,26%{transform:translateX(-44px)}40%,96%{transform:none}100%{transform:translateX(-44px)}}@keyframes dq{0%,26%{transform:translateX(44px)}40%,96%{transform:none}100%{transform:translateX(44px)}}.tn{animation:tn 6s ease-in infinite}@keyframes tn{0%,48%{transform:none}72%,92%{transform:translateX(330px)}92.1%{transform:translateX(330px)}100%{transform:none}}')
# bus: chases it, the lower back gives way
m,c=inj(6,38,92,150,250)
bb=lambda r,h:dict(x=30,ft=(56,92),bt=(12,92),fa=(-50,-20),ba=(62,-104),r=r,l=2.2,h=h)
bus=(f'<g class="tn"><path d="M300 326V122Q300 100 322 100H900V326Z" fill="#8fc7b0" {O}/><path d="M302 240H900V262H302Z" fill="#fff"/><rect x="318" y="130" width="74" height="70" rx="8" fill="#bfe3f2" {O}/><rect x="410" y="130" width="84" height="70" rx="8" fill="#bfe3f2" {O}/><rect x="512" y="130" width="120" height="70" rx="8" fill="#bfe3f2" {O}/><rect x="304" y="276" width="14" height="24" rx="5" fill="{RED}" {O}/><rect x="336" y="212" width="66" height="22" rx="4" fill="#ffc93c" stroke="{INK}" stroke-width="3"/><text x="369" y="230" text-anchor="middle" font-size="19" font-weight="700" font-family="\'Fira Sans\', sans-serif" fill="{INK}">BUS</text>'
 +g(398,322,f'<circle r="32" fill="{INK}"/><circle r="14" fill="#fff" {O}/><path d="M-12 0H12M0 -12V12" stroke="{INK}" stroke-width="4"/>','wh')
 +f'<g class="pf_"><circle cx="280" cy="316" r="13" fill="#d9d3da"/><circle cx="258" cy="304" r="18" fill="#e6e1ec"/><circle cx="230" cy="296" r="12" fill="#efeaf2"/></g></g>')
put('bus',f'<path d="M0 356H600" {O}/>'+bus,
 scene(150,260,ra+[('39%',bb(18,-6)),('47%',bb(32,-16)),('58%',bb(38,-24)),('69%',bb(32,-16)),('80%',bb(38,-24)),('90%',bb(32,-16)),('99.9%',dict(ra[0][1]))],6,skull(OU2),ease='linear',S=.92),
 m,c+'.tn{animation:tn 6s ease-in infinite}@keyframes tn{0%,20%{transform:none}64%,92%{transform:translateX(330px)}100%{transform:none}}.wh{animation:wh 6s ease-in infinite}@keyframes wh{0%,20%{transform:none}64%,92%{transform:rotate(600deg)}100%{transform:none}}.pf_{animation:pf_ 6s linear infinite}@keyframes pf_{0%,18%{opacity:0}26%,60%{opacity:1}66%,100%{opacity:0}}')
NEWS=('mrt','bus','run','soccer','pickleball','skiing','basketball','golf','cycling','badminton')
for k in('soccer','pickleball','basketball','golf','badminton'):
    SC[k]=(f'<g transform="translate(30,35.6) scale(.9)">{SC[k][0]}</g>',SC[k][1])
ORDER=['mrt','soccer','pickleball','bus','skiing','run','basketball','golf','cycling','badminton']
LABEL=dict(en='Cartoon of our chiropractor: {}, then he gets hurt',zh='脊椎治疗师的卡通形象：{}，然后受伤了',ms='Kartun kiropraktor kami: {}, kemudian tercedera',ta='எங்கள் கைரோபிராக்டரின் கார்ட்டூன்: {}, பிறகு காயமடைகிறார்')
WHAT=dict(en=['running for the MRT','playing soccer','playing pickleball','chasing the bus','skiing','out for a run','playing basketball','playing golf','cycling','playing badminton'],
 zh=['赶地铁','踢足球','打匹克球','追巴士','滑雪','跑步','打篮球','打高尔夫球','骑脚踏车','打羽毛球'],
 ms=['mengejar MRT','bermain bola sepak','bermain pickleball','mengejar bas','bermain ski','berlari','bermain bola keranjang','bermain golf','berbasikal','bermain badminton'],
 ta=['MRT ரயிலைப் பிடிக்க ஓடுகிறார்','கால்பந்து விளையாடுகிறார்','பிக்கிள்பால் விளையாடுகிறார்','பேருந்தைத் துரத்துகிறார்','பனிச்சறுக்கு செய்கிறார்','ஓடுகிறார்','கூடைப்பந்து விளையாடுகிறார்','கோல்ஃப் விளையாடுகிறார்','சைக்கிள் ஓட்டுகிறார்','பூப்பந்து விளையாடுகிறார்'])
