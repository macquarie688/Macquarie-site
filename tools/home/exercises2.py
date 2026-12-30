"""Neck (6) and lower back (9) exercise cartoons. python3 tools/home/exercises2.py OUTDIR"""
import sys,os
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D)
_src=open(D+'/exercises.py').read().split("if __name__=='__main__'")[0]
# anim.py moves the body inside its first pose's rotation: turn the movement back so that up stays up
_old='''translate({num(q.get("x",0)-p0.get("x",0))}px,{num(q.get("y",0)-p0.get("y",0))}px)''';_new='''{_mv(q,p0)}'''
def _mv(q,p):
    x,y,a=q.get('x',0)-p.get('x',0),q.get('y',0)-p.get('y',0),math.radians(-p.get('r',0));return f'translate({x*math.cos(a)-y*math.sin(a):.1f}px,{x*math.sin(a)+y*math.cos(a):.1f}px)'
assert _old in open('/home/claude/m/anim.py').read()
exec(_src.replace("anim.py').read())","anim.py').read().replace(_old,_new))"));X.clear()
_solve=solve
def solve(p):
    q=_solve(p)
    if 'FO' in p: q['fo']=p['FO']
    if 'BO' in p: q['bo']=p['BO']
    return q
def seq(ps,n=5):
    """[(percent, pose)] -> eased in-between poses, so that hands and feet stay where they are put"""
    out=[];mix=lambda a,b,u:tuple(mix(x,y,u) for x,y in zip(a,b)) if isinstance(a,tuple) else a+(b-a)*u
    for (a,p),(b,q) in zip(ps,ps[1:]):
        p,q=[{**{k:(0 if not isinstance(v,tuple) else v) for k,v in o.items() if k not in s},**s} for s,o in((p,q),(q,p))]
        m=1 if p==q else n
        for i in range(m): u=i/m;e=u*u*(3-2*u);out.append((f'{a+(b-a)*u:g}%',{k:mix(p[k],q[k],e) if k not in('fe','be') else p[k] for k in p}))
    return out+[(f'{ps[-1][0]:g}%',ps[-1][1])]
def loop(a,b,d=5,t=(14,42,76)): return seq([(0,a),(t[0],a),(t[1],b),(t[2],b),(100,a)])
def fig(x,y,a,b,d=5,t=(14,42,76),**k): return scene(x,y,loop(a,b,d,t),d,sk(a.get('h',0)),ease='linear',**k)
spot_=lambda x,y,r=15:f'<g class="ar"><circle cx="{x}" cy="{y}" r="{r}" fill="#ff8a3c" opacity=".45"/><circle cx="{x}" cy="{y}" r="{r*.5:g}" fill="#ffb35c"/></g>'
mat=lambda a=60,b=540:f'<path d="M{a} 353H{b}" stroke="#8fc7b0" stroke-width="14" stroke-linecap="round"/><path d="M{a} 361H{b}" {O}/>'
A5=on(5,14,78)
def world_head(p,t):   # t: 0 upright, 90 face to the floor, -90 on his back
    k=dict(l=5,t=12,c=7);p['h']=t-(p.get('r',0)-3.6+sum(k[q]*p.get(q,0) for q in k));return p
def fit(p,sy):         # turn the trunk until the shoulder is at height sy
    lo=min(((abs(sh_(dict(p,r=a/2))[1]-sy),abs(a/2-p['r']),a/2) for a in range(int(2*p['r'])-90,int(2*p['r'])+90)))
    p['r']=lo[2];return p
def sh_(p): m,_=shoulder(p);return m[0]*SH[0]+m[2]*SH[1]+m[4],m[1]*SH[0]+m[3]*SH[1]+m[5]
# ---------- neck
def frontsc(css,**k): return f'<g transform="translate(300,20)">{front("smile",**k)}</g>',COMF+css
nk=lambda t:f'.fh{{transform-origin:0 0;animation:fh 5s ease-in-out infinite}}@keyframes fh{{0%,14%,100%{{transform:none}}42%,76%{{transform:{t}}}}}'
s=frontsc(nk('translate(-13px,3px) rotate(-24deg)'))
X['neckside']=(zoom(1.6,300,160,s[0]+spot_(331,158,12)+arrow('M346 74C330 50 296 44 264 56','M280 40L264 56L284 68')),s[1]+A5)
s=frontsc(nk('translate(-15px,13px) rotate(-15deg) scale(.96,.93)'))
X['neckarmpit']=(zoom(1.6,300,160,s[0]+spot_(328,160,12)+arrow('M208 92L222 150','M205 137L222 150L231 131')),s[1]+A5)
post=lambda x:f'<path d="M{x} 380V-30" {O} style="stroke-width:30"/><path d="M{x} 380V-30" stroke="#e9b872" stroke-width="20"/>'
s=frontsc('',L=(88,92),R=(-88,-92))
X['doorway']=(zoom(1.3,300,186,FL+post(198)+post(402)+f'<g class="st_">{s[0]}{spot_(265,190,13)}{spot_(335,190,13)}</g>'),s[1]+A5+'.st_{transform-origin:300px 190px;animation:st_ 5s ease-in-out infinite}@keyframes st_{0%,14%,100%{transform:none}42%,76%{transform:scale(1.09)}}')
w=dict(ft=(22,93),bt=(6,93),r=-7);w0=dict(w,t=.5,c=4.4,h=-32,fa=(-4,-10),ba=(4,-10));w1=dict(w,t=-1.1,c=-4.6,h=48,fa=(-4,-10),ba=(4,-10))
s=fig(270,HIP,w0,w1)
X['wallchin']=(zoom(1.3,290,150,f'<path d="M60 360V-40H223V360Z" fill="#dff0ea"/><path d="M223 -40V356" {O} style="stroke-width:8"/>'+FL+s[0]+arrow('M380 122H338','M353 107L338 122L353 137')),s[1]+A5)
r0=dict(ft=(16,93),bt=(-14,93),r=2,fh=(70,-62),bh=(64,-58));r1=dict(ft=(16,93),bt=(-14,93),r=-2,t=-.5,c=-.2,fh=(34,-58),bh=(28,-54))
s=fig(220,HIP,r0,r1)
px=500;by=HIP-56;l0=px-(220+r0['fh'][0]);l1=px-(220+r1['fh'][0])
def bandkf():
    o=''
    for t,q in loop(r0,r1): o+=f'{t}{{transform:translate({220+q["fh"][0]+6-px:.1f}px,{HIP+q["fh"][1]+6-by:.1f}px) scaleX({(px-220-q["fh"][0]-6)/100:.4f}) skewY({math.degrees(math.atan2(by-(HIP+q["fh"][1]+6),(px-220-q["fh"][0]-6)))*((px-220-q["fh"][0]-6)/100)*0:.2f}deg)}}'
    return o
band_=g(px,by,f'<path d="M0 0H100" stroke="{INK}" stroke-width="13"/><path d="M0 0H100" stroke="#e0476a" stroke-width="6"/>','bnd')
X['bandrow']=(zoom(1.04,320,190,FL+f'<path d="M{px} 354V120" {O} style="stroke-width:16"/>'+band_+s[0]+f'<circle cx="{px}" cy="{by}" r="13" fill="#e0476a" {O}/>'+arrow('M420 130H362','M380 112L362 130L380 148')),s[1]+A5+f'.bnd{{animation:bnd 5s linear infinite}}@keyframes bnd{{{bandkf()}}}')
def lean(th,**k): a=math.radians(th);return dict(x=93*math.sin(a),y=93-93*math.cos(a),r=th,ft=(4,93),bt=(-8,93),fh=(98,-68),bh=(94,-62),**{**dict(c=-1.6,l=0,t=0),**k})
A1,A2=40,38;p0,p1,p2=[world_head(q,a) for q,a in((lean(9),4),(lean(20,t=-.3),4),(lean(6,t=1.5,l=.6),6))]
s=scene(230,HIP,seq([(0,p0),(8,p0),(32,p1),(42,p1),(62,p0),(72,p2),(88,p2),(100,p0)]),6,'<g transform="scale(1)">'+sk(p0['h'])+'</g>',ease='linear');A1,A2=32,30
X['wallpush']=(zoom(1.05,270,190,f'<path d="M344 360V-40H640V360Z" fill="#dff0ea"/><path d="M344 -40V356" {O} style="stroke-width:8"/>'+FL+s[0]+arrow('M96 116H150','M132 98L150 116L132 134','au')+arrow('M150 116H96','M114 98L96 116L114 134','ad')),s[1]+on(6,10,38,'au')+on(6,46,86,'ad'))
# ---------- lower back
def quad(head,sy=24,**k):   # hands and knees: knees under the hips, hands under the shoulders
    p=fit(dict(y=37,r=80,FO=78,BO=78,**k),sy);p['fl']=(-p['r'],90);p['bl']=(-p['r']+4,90);x,_=sh_(p);p['fh']=(x+4,87);p['bh']=(x-4,87);return world_head(p,head)
cow=quad(4,26,l=-2.4,t=-1.2,c=-1.6);cat=quad(62,26,l=7,t=3.2,c=1);cat['fh'],cat['bh']=cow['fh'],cow['bh']
s=fig(226,HIP,cow,cat)
X['catcamel']=(zoom(1.2,292,254,mat()+s[0]+arrow('M250 206V154','M232 172L250 154L268 172')),s[1]+A5)
sup=dict(y=67,r=-88,c=2,h=6,ft=(66,93),bt=(58,93))
k0=world_head(dict(y=67,r=-88,c=2,bt=(62,93),fl=(-24,72),fh=(-12,40),bh=(-18,40)),-84);k1=world_head(dict(k0,t=1.1,l=1,fl=(-122,122),fh=(-16,34),bh=(-22,34)),-68)
s=fig(330,HIP,k0,k1)
X['kneechest']=(zoom(1.22,300,286,mat()+s[0]+arrow('M420 226C402 190 362 184 334 198','M340 174L334 198L358 204')),s[1]+A5)
def hk(a,**k): t=math.radians(a);return dict(x=43*math.sin(t),y=44-(43-43*math.cos(t))*-1,ft=(52,93),bl=(a-k.get('r',0),90-a),BO=78,fh=(43*math.sin(t)+20,30),bh=(43*math.sin(t)+14,30),fe=1,be=1,**k)
s=fig(262,HIP,hk(-6,r=0,l=-1,h=0),hk(24,r=-2,l=1.2,h=2))
X['halfkneel']=(zoom(1.12,290,206,mat(110,500)+s[0]+spot_(292,312)+arrow('M372 252H424','M406 234L424 252L406 270')),s[1]+A5)
br0=world_head(dict(y=67,r=-88,c=2,ft=(54,93),bt=(48,93),fh=(-12,86),bh=(-18,86)),-84);br1=dict(br0,y=27,x=-2,r=-108,l=-.4);br1=world_head(fit(br1,sh_(br0)[1]-7),-84);br1['x']+=sh_(br0)[0]-sh_(br1)[0]
s=fig(320,HIP,br0,br1)
X['bridge']=(zoom(1.22,296,286,mat()+s[0]+arrow('M330 236V184','M312 202L330 184L348 202')),s[1]+A5)
A1,A2=44,42;bd0=quad(10,24);bd1=dict(bd0);x,y=sh_(bd0);bd1['bh']=(x+110,y+4);bd1['fl']=(92-bd0['r'],2);bd1['FO']=-6;world_head(bd1,14)
s=fig(250,HIP,bd0,bd1,5,(14,44,78));A1,A2=32,30
X['birddog']=(zoom(1.1,300,250,mat(40,560)+s[0]+arrow('M486 282H538','M520 264L538 282L520 300')+arrow('M134 246H82','M100 228L82 246L100 264')),s[1]+A5)
thigh=f'<g class="lg"><path d="M-19 296L14 284M19 296L56 282" {O} style="stroke-width:36"/><path d="M19 296L56 282" stroke="{PANT}" stroke-width="27" stroke-linecap="round"/><path d="M62 268L74 292" {O} style="stroke-width:30"/><path d="M62 268L74 292" stroke="{SHOE}" stroke-width="21" stroke-linecap="round"/><path d="M-19 236V296M19 236V296" {O} style="stroke-width:44"/><path d="M-19 236V296M19 236V296" stroke="{PANT}" stroke-width="35" stroke-linecap="round" class="pt"/><path class="pf" d="M-36 222H36V246H-36Z" fill="{PANT}"/></g>'
fr=front('smile',L=(66,90),R=(-34,74),legs=thigh)
X['sideplank']=(zoom(1.16,300,246,mat()+f'<g transform="translate(236,272)"><g class="sp1"><g transform="translate(0,-161)">{fr}</g></g></g>'+arrow('M340 212V160','M322 178L340 160L358 178')),
 COMF+'.sp1{animation:sp1 5s ease-in-out infinite}@keyframes sp1{0%,14%,100%{transform:translate(0,0) rotate(-50deg)}42%,78%{transform:translate(0,-7px) rotate(-66deg)}}.lg{transform-origin:0 228px;animation:lg 5s ease-in-out infinite}@keyframes lg{0%,14%,100%{transform:rotate(-38deg)}42%,78%{transform:rotate(0deg)}}.alu{animation:alu 5s ease-in-out infinite}@keyframes alu{0%,14%,100%{transform:rotate(-16deg)}42%,78%{transform:rotate(0deg)}}'+A5)
hb=dict(ft=(12,93),bt=(-8,93));g0=dict(hb,fh=(24,-12),bh=(18,-10));g1=dict(hb,x=-30,y=12,r=54,h=-34,fh=(26,28),bh=(20,30))
s=fig(290,HIP,g0,g1,5,(12,40,58),hold=bell)
X['hinge']=(zoom(1.04,290,190,FL+s[0]+arrow('M196 222H146','M164 204L146 222L164 240')),s[1]+on(5,10,60))
hv=f'<g transform="translate(4,4) rotate(70) scale(.9)"><path d="M-22 0H22" {O} style="stroke-width:8"/><rect x="-36" y="-17" width="16" height="34" rx="6" fill="{RED}" {O}/><rect x="20" y="-17" width="16" height="34" rx="6" fill="{RED}" {O}/></g>'
c0=dict(ft=(16,93),bt=(-6,93),fh=(44,-72),bh=(40,-68));c1=dict(ft=(16,93),bt=(-6,93),x=-34,y=36,r=30,h=-20,fh=(34,-20),bh=(30,-16))
s=fig(300,HIP,c0,c1,5,(12,42,60),bhold=hv)
X['goblet']=(zoom(1.04,280,190,FL+g(230,322,f'<path d="M-38 -96V34M38 0V34M-38 34V0" fill="none" {O} style="stroke-width:9"/><rect x="-44" y="-8" width="90" height="15" rx="7" fill="{RED}" {O}/>')+s[0]+arrow('M412 176V232','M394 214L412 232L430 214','au')+arrow('M412 232V176','M394 194L412 176L430 194','ad')),s[1]+on(5,12,52,'au')+on(5,62,92,'ad'))
wk=[(t,dict(p,fa=(-2,-4),ba=(p['ba'][0]*.7,p['ba'][1]))) for t,p in cyc(26,44,20,22,1,4)]
s=scene(292,HIP-1,wk,1.5,sk(wk[0][1]['h']),ease='linear',hold=g(0,14,f'<g transform="scale(.95)"><path d="M-22 0H22" {O} style="stroke-width:8"/><rect x="-38" y="-19" width="17" height="38" rx="6" fill="{RED}" {O}/><rect x="21" y="-19" width="17" height="38" rx="6" fill="{RED}" {O}/></g>'))
X['carry']=(zoom(1.04,300,192,f'<path d="M-40 356H640" {O} stroke-dasharray="80 30" class="gd"/>'+s[0]+f'<path d="M292 60V24" stroke="{GR}" stroke-width="0"/>'+arrow('M396 200H452','M434 182L452 200L434 218','zz_')),s[1]+GD(1.4,110)+'.zz_{animation:zz_ 1.5s ease-in-out infinite}@keyframes zz_{50%{transform:translateX(10px)}}')
NECK=['neckside','neckarmpit','doorway','wallchin','bandrow','wallpush'];BACKX=['catcamel','kneechest','halfkneel','bridge','birddog','sideplank','hinge','goblet','carry']
if __name__=='__main__':
    o=sys.argv[1];os.makedirs(o,exist_ok=True)
    for k in X:
        for w in(0,1): open(f'{o}/ex-{k}{"-b" if w else ""}.svg','w').write(build(k,w))
    print({k:os.path.getsize(f'{o}/ex-{k}.svg')//1000 for k in X})
