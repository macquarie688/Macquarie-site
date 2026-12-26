# Mini me: a little Dr Disney whose spine (7 neck, 12 mid-back, 5 low-back bones) shows through his shirt and bends.
import math
from cari import P,both,front,palm,COMF,SK,SD,SHOE,SOLE,BSK,BSD,crest
INK,BONE,DISC,RED,MAR,HOT='#3d0f1c','#efa3b4','#ff9db0','#a81e3a','#3d0f1c','#ff2347'
SKIN,HAIR,SHIRT,PANT,GOLD='#ffd8b5','#2b191d','#ffffff','#1f1b20','#c98a2b'
O=f'stroke="{INK}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"'
N=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.').replace('-0','0') if abs(v)<.05 else f'{v:.1f}'.rstrip('0').rstrip('.')
def g(x,y,inner,cls='',rot=0):
    r=f' rotate({N(rot)})' if rot else ''
    return f'<g transform="translate({N(x)},{N(y)}){r}">'+(f'<g class="{cls}">{inner}</g>' if cls else inner)+'</g>'
def star(x,y,r=11,c='#ffc93c',cls=''):
    return g(x,y,f'<path d="M0 {-r}L{r*.3:.1f} {-r*.3:.1f}L{r} 0L{r*.3:.1f} {r*.3:.1f}L0 {r}L{-r*.3:.1f} {r*.3:.1f}L{-r} 0L{-r*.3:.1f} {-r*.3:.1f}Z" fill="{c}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>',cls)
HP='M0 13C-20 0 -16 -14 -7 -14Q-2 -14 0 -8Q2 -14 7 -14C16 -14 20 0 0 13Z'
def heart(x,y,r=1,c='#ff6f86',cls=''): return g(x,y,f'<path transform="scale({r})" d="{HP}" fill="{c}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>',cls)
def sh(x,y,w=120,cls='shd'): return f'<ellipse cx="{x}" cy="{y}" rx="{w/2:g}" ry="8" fill="{INK}" opacity=".14" class="{cls}"/>'
FL=f'<path d="M40 356H560" {O}/>'
# ---- bones
def ln(L,w,c,y=0): return f'<path {"class="+chr(34)+"pt"+chr(34)+" " if c==PANT else ""}d="M0 {y}V{L}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
A1,A2,L1,L2=32,30,43,42
def hand(): return '<g transform="rotate(8) scale(.96)">'+P('M-10 -6C-13 3 -11 11 -4 13C5 15 14 11 14 4C15 -2 14 -7 9 -9H-6Z',BSK,w=4,x=' class="bsk"')+P('M14 -1H6M13 5H6',w=2.8)+'</g>'
def shoe(): return P('M-17 -9C-20 0 -19 12 -14 13H33C42 13 43 1 36 -4C28 -9 18 -9 12 -13Z',SHOE,w=4.6,x=' class="so"')+P('M-15 6.500H38',s=SOLE,w=3.2,x=' class="sl"')+P('M14 -9C18 -6 19 -2 18 2M25 -4Q31 -3 34 1',s='#a5979f',w=2.4)
CUFF=P('M-14 -6H14V5H-14Z',SHIRT,w=4)+P('M-11 -.500H11',s='#b9a9b4',w=2)
def limb(x,y,a,b,c1,c2,l1,l2,end,c3='',o=0):
    if l1==A1: up,lo=ln(l1,28,INK)+ln(l1,20,SHIRT),ln(l2-9,28,INK)+ln(l2-9,20,SHIRT)+g(0,l2-5,CUFF);re=ln(l1,20,SHIRT)
    else: up,lo=ln(l1,32,INK)+ln(l1,24,PANT),ln(l2-6,29,INK)+ln(l2-6,21,PANT);re=ln(l1,24,PANT)
    return g(x,y,up+g(0,l1,g(0,l2+4,end,c3,o)+lo,c2,b)+re,c1,a)
def skull(kind='smile',top=''): return '<g transform="translate(17,9) scale(-.84,.84)">'+both(kind)+'</g>'+top
# ---- the spine, bottom up: (height, width, region, resting bend against the bone below)
V=[(6.6,23,'l',-8.2) for i in range(5)]+[(4.8-.07*i,18,'t',3.7) for i in range(12)]+[(3.2,12.500,'c',-4) for i in range(7)]
BASE,TILT=(-9,-15),21
SHOULDER,RIBS=14,{6:34,8:53,10:61,12:60,14:50,16:33}   # index in V: shoulder sits on T3, ribs on every other mid-back bone
def trunk(i):   # (centre, radius, colour) of the body around bone i
    if i<5: return 6+.4*i,25.5+.3*i,SHIRT
    if i<17: k=(i-5)/11;return 8.5+1.5*math.sin(math.pi*k)-5*k,27+1.5*math.sin(math.pi*min(1,k*1.15))-5*k*k,SHIRT
    return 3+.3*(i-17),12,BSD
def vert(i):
    h,w,r,_=V[i];w={'l':12,'t':10,'c':8}[r]
    return f'<path class="v{r}" d="M{-w/2+1:g} {-h/2:.1f}l-5 {1 if r!='t' else 3}" stroke-width="{3.4 if r=='l' else 2.4}" stroke-linecap="round"/><rect class="v{r}" x="{-w/2:g}" y="{-h+1:.1f}" width="{w}" height="{h-2.4:.1f}" rx="2"/>'
def chain(layer,arm='',hd='',upto=24):
    """nested bones so that every joint can bend; layers: out(line), main (body), x (spine), arms"""
    out=''
    for i in range(upto-1,-1,-1):
        h,w,r,b=V[i];me='';cx,rd,col=trunk(i)
        if layer=='out': me=f'<circle cx="{cx:.1f}" cy="{-h/2:.1f}" r="{rd+3:.1f}" fill="{INK}"/>'
        if layer=='main':
            me=f'<circle cx="{cx:.1f}" cy="{-h/2:.1f}" r="{rd:.1f}" fill="{col}"{" class="+chr(34)+"bsd"+chr(34) if col==BSD else ""}/>'
        if layer=='x':
            me=''
            if i<17:
                me+=f'<path d="M{cx+rd-13:.1f} {-h-1:.1f}V1M{cx+rd-3.500:.1f} {-h-1:.1f}V1" stroke="#d6cad4" stroke-width="2"/>'
                if i in(1,4,8,12): me+=f'<circle cx="{cx+rd-8.200:.1f}" cy="{-h/2:.1f}" r="2.400" fill="#9b8792"/>'
            if i==11: me+=crest(round(cx+rd-21,1),round(-h/2,1),.9)
            if i in(2,20):
                me+=f'<g class="gl{r}" opacity="0">'+(f'<circle cx="-10" r="22" fill="{HOT}" opacity=".3"/>'+P('M-31 -15l-11 -7M-34 0h-13M-31 15l-11 7',s=HOT,w=5) if i==2 else f'<circle cx="-6" cy="2" r="19" fill="{HOT}" opacity=".32"/>'+P('M-30 -6l-11 -7M-33 6h-13M-31 18l-11 6',s=HOT,w=5))+'</g>'
        nxt=out
        if i==17 and layer=='h': me=P('M8 -10L25 -12L33 4L22 9Z',SHIRT,w=4)+P('M-19 -9Q0 -4 12 -13L25 12L10 11Q-6 9 -21 5Z',SHIRT,w=4.2)
        if i==23 and layer=='h': nxt=g(-1,-h+7,hd,'hd',7)
        if i==SHOULDER and layer in 'bf': me,nxt=arm,''
        x,y=(BASE if i==0 else (0,-V[i-1][0]))
        out=g(x,y,me+nxt,r,b+(TILT if i==0 else 0))
    return out
PELV=''
HIPS=f'<path class="pf" d="M-32 -24L25 -17L25 0A25 25 0 0 1 -4 24A28 28 0 0 1 -32 0Z" fill="{PANT}" stroke="{INK}" stroke-width="4.600" stroke-linejoin="round"/>'
BELT=P('M-31 -14L22 -7.500',s='#4b434a',w=1.800)
# ---- solving poses
def mul(m,n): a,b,c,d,e,f=m;A,B,C,D,E,F=n;return(a*A+c*B,b*A+d*B,a*C+c*D,b*C+d*D,a*E+c*F+e,b*E+d*F+f)
def TR(x,y,r): r=math.radians(r);return(math.cos(r),math.sin(r),-math.sin(r),math.cos(r),x,y)
def shoulder(p):
    m=TR(p.get('x',0),p.get('y',0),p.get('r',0));tot=p.get('r',0)
    for i in range(SHOULDER+1):
        x,y=(BASE if i==0 else (0,-V[i-1][0]));a=V[i][3]+(TILT if i==0 else 0)+p.get(V[i][2],0);m=mul(m,TR(x,y,a));tot+=a
    return m,tot
SH=(9,0)
def ik(px,py,tx,ty,a,b,bend):
    dx,dy=tx-px,ty-py;D=min(max(math.hypot(dx,dy),abs(a-b)+2),a+b-1)
    th=math.degrees(math.atan2(-dx,dy));i=math.degrees(math.acos((a*a+D*D-b*b)/(2*a*D)));k=math.degrees(math.acos((a*a+b*b-D*D)/(2*a*b)))
    return th-bend*i,bend*(180-k)      # shoulder angle, elbow angle
wrap=lambda d:(d+180)%360-180
def solve(p):
    m,tot=shoulder(p);sx=m[0]*SH[0]+m[2]*SH[1]+m[4];sy=m[1]*SH[0]+m[3]*SH[1]+m[5];q=dict(p)
    for k in('f','b'):
        if k+'h' in p:
            a,b=ik(sx,sy,*p[k+'h'],A1,A2+6,p.get(k+'e',-1));q[k+'a']=(wrap(a-tot),b)
        if k+'t' in p:
            a,b=ik(p.get('x',0),p.get('y',0),p[k+'t'][0],p[k+'t'][1]-6,L1,L2+4,1);q[k+'l']=(wrap(a-p.get('r',0)),b);q[k+'o']=p.get('flat',0)-wrap(a)-b
        elif k+'l' in p: q[k+'o']=-.55*(p.get('r',0)+sum(p[k+'l']))
    return q
def scene(x,y,poses,dur,hd,S=1,hold='',bhold='',back='',front='',ease='ease-in-out',extra='',hot=None,mid=''):
    """poses: [(percent, pose)]; the first is the resting pose"""
    P=[(t,solve(p)) for t,p in poses];p0=P[0][1]
    z=lambda q,k:q.get(k,(0,0));f0,b0,fl,bl=z(p0,'fa'),z(p0,'ba'),z(p0,'fl'),z(p0,'bl')
    farm=limb(*SH,*f0,'fa','fb',A1,A2,hand()+hold);barm=limb(*SH,*b0,'ba','bb',A1,A2,hand()+bhold)
    n0={k:p0.get(k,0) for k in('l','t','c')}
    save=list(V)
    for i,(h,w,r,b) in enumerate(save): V[i]=(h,w,r,b+n0[r])
    U=SHOULDER+1
    body=chain('b',barm,upto=U)+limb(0,0,*bl,'la','lb',L1,L2,shoe(),'lo',p0.get('bo',0))+back+chain('out')+chain('main')+chain('x')+HIPS+limb(1,2,*fl,'ra','rb',L1,L2,shoe(),'ro',p0.get('fo_',p0.get('fo',0)))+f'<path class="pf" d="M-26 -12H20V0A20 20 0 0 1 -26 2Z" fill="{PANT}"/>'+BELT+chain('h',hd=hd)+'@@'+chain('f',farm,upto=U)+front
    V[:]=save
    s=f'<g transform="translate({x},{y})'+(f' scale({S})' if S!=1 else '')+'">'+g(p0.get('x',0),p0.get('y',0),'##','rt',p0.get('r',0))+'</g>';o,e=s.split('##');s=o+body.replace('@@',e+mid+o if mid else '')+e
    css=extra;num=lambda v:N(v)
    def kf(cls,val,tm=ease):
        nonlocal css
        vs=[(t,val(q)) for t,q in P]
        if len({v for _,v in vs})<2: return
        css+=f'.{cls}{{animation:{cls} {dur}s {tm} infinite}}@keyframes {cls}{{'+''.join(f'{t}{{transform:{v}}}' for t,v in vs)+'}'
    kf('rt',lambda q:f'translate({num(q.get("x",0)-p0.get("x",0))}px,{num(q.get("y",0)-p0.get("y",0))}px) rotate({num(q.get("r",0)-p0.get("r",0))}deg)')
    for r in 'ltc': kf(r,lambda q,r=r:f'rotate({q.get(r,0)-n0[r]:.2f}deg)')
    kf('hd',lambda q:f'rotate({num(q.get("h",0)-p0.get("h",0))}deg)')
    for c,k,j in(('fa','fa',0),('fb','fa',1),('ba','ba',0),('bb','ba',1),('ra','fl',0),('rb','fl',1),('la','bl',0),('lb','bl',1)):
        kf(c,lambda q,k=k,j=j:f'rotate({num(wrap(z(q,k)[j]-z(p0,k)[j]) if j==0 else z(q,k)[j]-z(p0,k)[j])}deg)')
    kf('ro',lambda q:f'rotate({num(q.get("fo",0)-p0.get("fo",0))}deg)');kf('lo',lambda q:f'rotate({num(q.get("bo",0)-p0.get("bo",0))}deg)')
    for r,t in(hot or {}).items():
        a,b=t[1].split(',') if ',' in t[1] else (t[1],t[1])
        css+=f'.v{r}{{animation:v{r} {dur}s ease-in-out infinite}}@keyframes v{r}{{{t[0]},{t[2]}{{fill:{BONE};stroke:{BONE}}}{t[1]}{{fill:{HOT};stroke:{HOT}}}}}.gl{r}{{animation:gl {dur}s ease-in-out infinite}}@keyframes gl{{{t[0]},{t[2]}{{opacity:0}}{t[1]}{{opacity:1}}}}'
        if '"f2"' in hd: css+=f'.f1{{animation:fx {dur}s linear infinite}}.f2{{animation:fy {dur}s linear infinite}}@keyframes fx{{0%,{a}{{opacity:1}}{a[:-1]}.1%,{b}{{opacity:0}}{b[:-1]}.1%,100%{{opacity:1}}}}@keyframes fy{{0%,{a}{{opacity:0}}{a[:-1]}.1%,{b}{{opacity:1}}{b[:-1]}.1%,100%{{opacity:0}}}}'
    return s,css
SC={}
STAND=dict(ft=(10,93),bt=(-8,93))
def add(k,pre,sc,post='',css=''): SC[k]=(pre+sc[0]+post,sc[1]+css)
HIP=256   # hip height that puts the soles on the floor line
TW='.tw{animation:tw 1.8s ease-in-out infinite}'
PN='.pn{animation:pn 6s linear infinite}@keyframes pn{0%,64%,96%,100%{opacity:0;transform:scale(.4)}70%,88%{opacity:1;transform:scale(1)}}'
u=dict(STAND,bh=(36,-54))
def fscene(face,css,**k): return f'<g transform="translate(296,0)">{front(face,**k)}</g>',COMF+css
KF=lambda n,f,d,e='ease-in-out':f'.{n}{{animation:{n} {d}s {e} infinite}}@keyframes {n}{{{f}}}'
add('wave',FL+sh(296,356,170),fscene('wow',KF('arl','0%,100%{transform:rotate(2deg)}50%{transform:rotate(40deg)}',.9)+KF('aru','0%,100%{transform:rotate(-3deg)}50%{transform:rotate(3deg)}',.9)+KF('fh','0%,100%{transform:rotate(-3deg)}50%{transform:rotate(4deg)}',1.8)+KF('alu','50%{transform:rotate(3deg)}',1.8),R=(-118,-46),hr=palm(1)),heart(452,96,1.25,cls='tw')+star(150,150,11,cls='tw d1')+heart(484,196,.8,cls='tw d2')+star(168,250,8,cls='tw d2'),TW)
SI=fscene('smile',KF('tb','0%,100%{transform:none}50%{transform:scale(1,.988)}',3.2)+KF('fh','0%,38%,100%{transform:rotate(0)}48%,84%{transform:rotate(-5deg)}',5.6)+KF('alu','0%,100%{transform:none}50%{transform:rotate(3deg)}',3.2)+KF('aru','0%,100%{transform:none}50%{transform:rotate(-3deg)}',3.2))
add('xidle','<circle cx="300" cy="194" r="158" fill="#ffe3a6"/>'+FL+sh(300,356,176),(SI[0].replace('translate(296,0)','translate(300,0)'),SI[1]))
# sitting: hips on the chair, hands on the keys
chair=f'<path d="M-46 8V-118Q-46 -128 -56 -128" fill="none" {O} style="stroke-width:11"/><rect x="-52" y="12" width="112" height="16" rx="8" fill="{RED}" {O}/><path d="M4 28V60M-34 72Q4 46 42 72" fill="none" {O} style="stroke-width:9"/>'
laptop=f'<path d="M0 0H76" {O} style="stroke-width:10"/><path d="M71 0L96 -56" {O} style="stroke-width:10"/>'
S0=dict(ft=(48,75),bt=(36,75),fh=(72,-68),bh=(66,-67));SL=dict(S0,x=4,r=-12,l=6,t=2,c=.4,h=-18,fh=(80,-67),bh=(74,-66))
add('desk',FL+sh(230,356,160)+g(204,279,chair),scene(196,274,[('0%,10%,100%',S0),('40%,60%',SL),('70%',dict(S0,l=-.8,t=-.4,h=-4)),('78%',S0)],6,skull('smile'),hot={'l':('0%,14%','38%,60%','69%,100%')},extra='.vl{}'),
 f'<path d="M262 220H536M510 220V352M306 220V352" fill="none" {O} style="stroke-width:10"/>'+g(278,213,laptop)+g(478,213,f'<path d="M-16 0V-28H16V0Z" fill="#ffc93c" {O}/><path d="M16 -22q15 0 13 9t-13 7" fill="none" {O}/><path d="M-6 -40q6 -7 0 -14M8 -40q6 -7 0 -14" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round" class="st"/>')+star(92,110,12,cls='pn')+star(330,70,9,cls='pn d1'),PN+'.st{animation:fl 2.4s ease-in-out infinite}')
phone=g(13,9,f'<rect x="-9" y="-19" width="18" height="33" rx="4" fill="{MAR}" stroke="{INK}" stroke-width="3"/><rect x="-5" y="-14" width="10" height="21" fill="#bfe6ff"/>',rot=78)
P0=dict(STAND,fh=(64,-70),bh=(56,-62));PB=dict(P0,t=1.7,c=4.6,h=5,l=.7,fh=(72,-38),bh=(64,-30))
add('phone',FL+sh(286,356),scene(270,HIP,[('0%,8%,100%',P0),('38%,60%',PB),('70%',dict(P0,c=-.8,h=-5)),('78%',P0)],6,skull('smile'),hold=phone,hot={'c':('0%,12%','36%,60%','69%,100%')}),
 g(476,104,f'<path d="M-34 -24H34V14H0L-16 30V14H-34Z" fill="#fff" {O}/><path d="M-18 -5h.1M0 -5h.1M18 -5h.1" {O} style="stroke-width:9"/>','bu')+star(150,96,12,cls='pn')+star(186,180,8,cls='pn d1'),PN+'.bu{animation:bu 6s ease-in-out infinite}@keyframes bu{0%,14%,66%,100%{transform:scale(.2);opacity:0}22%,58%{transform:scale(1);opacity:1}}')
# lying on his back, spine supported, blanket over the legs
bd=dict(r=0,l=1,t=-1,c=3.6,h=-14,ft=(6,91),bt=(-2,91),fh=(40,-30),bh=(36,-20))
s=scene(0,0,[('0%,100%',bd),('50%',dict(bd,t=-.7,fh=(43,-32),bh=(39,-22)))],3.8,skull('shut'),S=1)
SC['sleep']=(f'<path d="M58 210V350M548 250V350" fill="none" {O} style="stroke-width:13"/><rect x="60" y="272" width="486" height="48" rx="14" fill="#fff" {O}/><path d="M66 296H540" stroke="#e3d3d8" stroke-width="4" stroke-dasharray="14 12"/><path d="M76 272Q64 226 104 222Q160 226 192 250Q204 258 202 272Z" fill="#bfe6ff" {O}/>'+f'<g transform="translate(366,241) rotate(-90)">{s[0]}</g>'+f'<path class="br" d="M336 272Q328 212 356 202Q408 186 436 200Q458 174 488 190Q514 206 520 272Z" fill="{RED}" {O}/><path d="M378 268Q374 236 384 216M430 268Q432 238 426 218" fill="none" stroke="#ffb7c3" stroke-width="5" stroke-linecap="round"/>'+''.join(g(x,y,f'<path d="M{-s_} {-s_}H{s_}L{-s_} {s_}H{s_}" fill="none" {O}/>',c) for x,y,s_,c in((214,128,9,'zz'),(252,92,13,'zz d1'),(300,54,17,'zz d2')))+f'<path d="M470 44a34 34 0 1 0 30 52a28 28 0 0 1 -30 -52Z" fill="#ffc93c" {O}/>'+star(420,110,8,cls='tw')+star(540,140,7,cls='tw d1'),
 s[1]+TW+'.br{transform-origin:430px 272px;animation:br 3.8s ease-in-out infinite}@keyframes br{50%{transform:scaleY(1.04)}}.zz{animation:zz 3.6s ease-in-out infinite}@keyframes zz{0%,100%{opacity:0;transform:translate(-10px,14px) scale(.6)}45%,70%{opacity:1;transform:none}}')
q=dict(STAND)
hp=dict(q,fh=(12,-62),bh=(16,-56),fe=1,be=1)
add('stretch',f'<path d="M150 350H470" stroke="#8fc7b0" stroke-width="18" stroke-linecap="round"/><path d="M150 359H470" {O}/>',scene(268,252,[('0%,100%',dict(q,fa=(-24,-20),ba=(-10,-20))),('20%,32%',dict(q,x=12,l=-3.4,t=-2.1,c=-1.6,h=-3,fa=(-118,-20),ba=(-104,-20))),('62%,78%',dict(q,x=-24,y=2,r=26,l=7.4,t=2.7,c=-2.2,h=-16,fh=(56,26),bh=(48,26)))],6,skull('happy')),
 star(150,120,11,cls='tw')+star(470,90,12,cls='tw d1')+star(500,190,8,cls='tw d2'),TW)
def cyc(A,K,B,E,lean,hop,n=8):
    out=[]
    for i in range(n+1):
        a=2*math.pi*i/n;leg=lambda s:(-A*math.cos(a+s)-6,K*(.12+.88*max(0,math.sin(a+s+.35)))) ;arm=lambda s:(B*math.cos(a+s)+4,-E)
        out.append((f'{100*i/n:g}%',dict(r=lean,y=-hop*abs(math.sin(a)),fl=leg(0),bl=leg(math.pi),fa=(arm(0)[0]-lean,arm(0)[1]),ba=(arm(math.pi)[0]-lean,arm(math.pi)[1]),t=.12*math.cos(2*a),h=-lean*.7)))
    return out
sun=g(484,92,f'<circle r="26" fill="#ffc93c" {O}/><path d="M0 -44V-36M0 36V44M44 0H36M-44 0H-36M31 -31L26 -26M-31 31L-26 26M31 31L26 26M-31 -31L-26 -26" {O}/>','sp')
GD=lambda t,n:f'.gd{{animation:gd {t}s linear infinite}}@keyframes gd{{to{{stroke-dashoffset:{n}}}}}'
add('run',f'<path d="M40 356H560" {O} stroke-dasharray="70 34" class="gd"/><path d="M70 150H140M50 204H150M84 256H138" stroke="{RED}" stroke-width="6" stroke-linecap="round" class="wd"/>',scene(276,260,cyc(40,92,42,88,9,12),.84,skull('wow'),ease='linear',S=.95),sun,GD(.8,104)+'.wd{animation:wd .8s ease-in-out infinite}@keyframes wd{50%{transform:translateX(-22px);opacity:.3}}.sp{animation:sp 14s linear infinite}@keyframes sp{to{transform:rotate(360deg)}}')
box=g(8,8,f'<rect x="-34" y="-30" width="78" height="58" rx="6" fill="#e9b872" {O}/><path d="M-3 -30H13V-12H-3Z" fill="#fff6e2" stroke="{INK}" stroke-width="4"/>')
f=dict(ft=(12,93),bt=(-10,93));U_=dict(f,fh=(64,-38),bh=(58,-38),t=-.2);D_=dict(f,x=-30,y=38,r=32,l=0,t=-.4,c=-1.8,h=-12,fh=(64,52),bh=(58,52))
bxs=f'<rect x="-34" y="-28" width="78" height="58" rx="6" fill="#e9b872" {O}/><path d="M-3 -28H13V-10H-3Z" fill="#fff6e2" stroke="{INK}" stroke-width="4"/>'
def world(p):   # hand position on the page
    return 262+p['fh'][0],HIP+p['fh'][1]
(x0,y0),(x1,y1)=world(U_),world(D_)
sL=scene(262,HIP,[('0%,16%,100%',U_),('44%,58%',D_),('84%',U_)],3.8,skull('smile'),mid=g(x0+14,y0-6,bxs,'bx'))
SC['lift']=(FL+sh(290,356,170)+sL[0]+star(480,140,13,cls='tw')+star(138,130,10,cls='tw d1'),
 sL[1]+TW+f'.bx{{animation:bx 3.8s ease-in-out infinite}}@keyframes bx{{0%,16%,84%,100%{{transform:none}}44%,58%{{transform:translate({N(x1-x0)}px,{N(y1-y0)}px)}}}}')
wheel=f'<circle r="36" fill="{INK}"/><circle r="17" fill="#fff" {O}/><path d="M-15 0H15M0 -15V15" stroke="{INK}" stroke-width="5"/>'
c0=dict(flat=-24,ft=(80,20),bt=(74,20),fh=(74,-56),bh=(68,-52),l=1.6,t=-.2)
sD=scene(0,0,[('0%,100%',c0),('50%',dict(c0,t=.25,c=.6,h=2))],1,skull('wow'),S=.84)
SC['drive']=(f'<path d="M20 340H580" {O} stroke-dasharray="60 30" class="gd"/><path d="M420 62q4 -28 32 -24q16 -22 38 -2q26 0 22 26Z" fill="#fff" {O} class="cl"/>'+g(300,0,f'<path d="M-214 300V214Q-212 196 -190 194L-130 188V170Q-130 160 -120 160H-96V262H66V188L186 206Q214 212 214 238V300Q214 306 206 306H-206Q-214 306 -214 300Z" fill="{RED}" {O}/><path d="M66 190L36 104" fill="none" {O} style="stroke-width:9"/><rect x="176" y="224" width="36" height="20" rx="10" fill="#ffc93c" {O}/><path d="M-84 262V166Q-84 154 -74 154T-64 166L-58 246H10Q18 246 18 262Z" fill="#8a2140" {O}/>'+g(-42,232,sD[0])+f'<path d="M66 214L36 190" {O} style="stroke-width:8"/><ellipse cx="33" cy="182" rx="7" ry="22" transform="rotate(-24 33 182)" fill="none" {O} style="stroke-width:7"/><path d="M-98 258H68" {O} style="stroke-width:9"/>','jg')+g(180,304,wheel,'wh')+g(424,304,wheel,'wh')+f'<path d="M22 210H64M8 246H54" stroke="{INK}" stroke-width="6" stroke-linecap="round" class="wd"/>',
 sD[1]+GD(.7,90)+'.jg{animation:jg .5s ease-in-out infinite}@keyframes jg{50%{transform:translateY(-4px)}}.wh{animation:sp 1s linear infinite}@keyframes sp{to{transform:rotate(360deg)}}.wd{animation:wd .8s ease-in-out infinite}@keyframes wd{50%{transform:translateX(-14px);opacity:.3}}.cl{animation:cl 8s linear infinite}@keyframes cl{0%{transform:translateX(130px);opacity:0}12%,80%{opacity:1}100%{transform:translateX(-330px);opacity:0}}')
bell=g(0,8,f'<g transform="scale(.82)"><path d="M-22 0H22" {O} style="stroke-width:8"/><rect x="-36" y="-17" width="16" height="34" rx="6" fill="{RED}" {O}/><rect x="20" y="-17" width="16" height="34" rx="6" fill="{RED}" {O}/></g>')
band=f'<path d="M-40 -66Q10 -90 64 -74L64 -61Q10 -78 -39 -52Z" fill="{RED}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
w0=dict(STAND)
add('gym',FL+sh(296,356,140),scene(280,HIP,[('0%,8%,100%',dict(w0,fa=(-26,-26),ba=(-44,-26))),('46%,56%',dict(w0,fa=(-34,-112),ba=(-54,-112),t=-.4,l=-.3))],2.2,skull('smile',band),hold=bell,bhold=bell),
 f'<path d="M176 70L158 52M430 70L448 52M146 124H122M458 124H482" stroke="{RED}" stroke-width="6" stroke-linecap="round" class="fl"/>','.fl{animation:tw 2.2s ease-in-out infinite}')
rk=f'<g transform="translate(2,8) rotate(-24)"><path d="M0 0V38" {O} style="stroke-width:8"/><ellipse cy="66" rx="21" ry="29" fill="#fff" {O}/><path d="M-8 40V92M8 40V92M-20 57H20M-20 74H20" stroke="{INK}" stroke-width="2.4"/></g>'
bq=dict(ft=(24,91),bt=(-24,91),ba=(20,-60))
add('badminton',FL+sh(230,356,150),scene(218,263,[('0%,100%',dict(bq,fa=(-104,-46),t=0,h=0)),('30%',dict(bq,fa=(-196,-74),l=-1.8,t=-1.2,h=-6,x=-5)),('48%',dict(bq,fa=(-96,-12),l=1.4,t=1,h=3,x=7)),('72%',dict(bq,fa=(-62,-24),l=.5,t=.4,x=3))],2,skull('happy'),hold=rk),
 g(420,120,f'<path d="M-7 8L-22 -30H22L7 8Z" fill="#fff" {O}/><path d="M-4 6L-9 -28M4 6L9 -28" stroke="{INK}" stroke-width="3"/><path d="M-9 8H9Q8 22 0 22T-9 8Z" fill="{RED}" {O}/>','sk'),
 '.sk{animation:sk 2s cubic-bezier(.3,.6,.6,1) infinite}@keyframes sk{0%{transform:translate(120px,-90px) rotate(30deg)}46%{transform:translate(-22px,-34px) rotate(50deg)}52%{transform:translate(-6px,-46px) rotate(-120deg)}100%{transform:translate(150px,-130px) rotate(-130deg)}}')
bag=g(-24,-12,f'<g transform="scale(.8)"><path d="M0 -102Q-2 -116 -22 -116Q-50 -114 -52 -84V-22Q-52 -8 -38 -8H-6Q2 -8 2 -18Z" fill="#6fb3e0" {O}/><path d="M-50 -52H-22V-26H-50" fill="none" {O}/></g>','bg')
strap=f'<path d="M-32 -132Q34 -150 30 -96Q26 -66 -28 -58" fill="none" stroke="{INK}" stroke-width="10"/><path d="M-32 -132Q34 -150 30 -96Q26 -66 -28 -58" fill="none" stroke="#6fb3e0" stroke-width="4.500"/>'
add('backpack',f'<path d="M40 356H560" {O} stroke-dasharray="80 30" class="gd"/><path d="M64 352V250M64 262q-34 -8 -30 -36q12 -40 36 -38q34 6 30 40q-6 32 -36 34" fill="#8fc7b0" {O} class="tr"/>',scene(296,HIP-1,cyc(26,44,22,24,4,5),1.5,skull('smile'),ease='linear',back=bag),'',GD(1.4,110)+'.bg{animation:bg .75s ease-in-out infinite}@keyframes bg{50%{transform:translateY(5px)}}')
j=dict(fa=(-126,-24),ba=(-104,-28))
SJ=fscene('happy',KF('jp','0%,20%,92%,100%{transform:none}10%{transform:translateY(3px)}54%{transform:translateY(-24px)}',1.5)+KF('alu','0%,20%,92%,100%{transform:rotate(-88deg)}54%{transform:none}',1.5)+KF('aru','0%,20%,92%,100%{transform:rotate(88deg)}54%{transform:none}',1.5)+KF('fh','0%,100%{transform:rotate(3deg)}54%{transform:rotate(-3deg)}',1.5),L=(124,22),R=(-124,-22),hl=palm(-1),hr=palm(1),hs=.84)
add('jump',FL+sh(300,356,170),('<g class="jp"><g transform="translate(30,35.600) scale(.9)">'+SJ[0]+'</g></g>',SJ[1]),
 ''.join((heart(x,y,r/11,c,'cf '+k) if c=='#ff8fa3' else star(x,y,r,c,'cf '+k)) for x,y,r,c,k in((130,150,13,'#ffc93c',''),(470,130,14,'#ffc93c','d1'),(166,70,9,'#8fc7b0','d2'),(450,56,13,'#ff8fa3',''),(110,240,11,'#ff8fa3','d1'),(496,226,10,'#8fc7b0','d2'))),
 '.shd{transform-origin:300px 356px;animation:sd 1.5s ease-in-out infinite}@keyframes sd{54%{transform:scale(.6)}}.cf{animation:tw 1.5s ease-in-out infinite}')
def spot(x,y,p,i,S=1):   # where bone i is on the page, in % of the picture
    m=TR(p.get('x',0),p.get('y',0),p.get('r',0))
    for k in range(i+1):
        X,Y=(BASE if k==0 else (0,-V[k-1][0]));m=mul(m,TR(X,Y,V[k][3]+(TILT if k==0 else 0)+p.get(V[k][2],0)))
    return round((x+S*m[4])/6,1),round((y+S*m[5])/4,1)
T=('0%,14%','36%,68%','90%,100%');OU='smile>ouch';SPOT={}
def act(k,x,y,rest,bad,reg,pre='',post='',css='',S=1,face=OU,**kw):
    sc=scene(x,y,[('0%,10%,96%,100%',rest),('36%,68%',bad)],4,skull(face,kw.pop('top','')),S=S,hot={reg:T},**kw)
    SC['x'+k]=(pre+sc[0]+post,sc[1]+css);SPOT[k]=spot(x,y,bad,2 if reg=='l' else 20,S)
desk_top=f'<path d="M262 220H536M510 220V352M306 220V352" fill="none" {O} style="stroke-width:10"/>'+g(278,213,laptop)+g(478,213,f'<path d="M-16 0V-28H16V0Z" fill="#ffc93c" {O}/><path d="M16 -22q15 0 13 9t-13 7" fill="none" {O}/>')
act('desk',196,274,S0,SL,'l',FL+sh(230,356,160)+g(204,279,chair),desk_top)
act('phone',270,HIP,P0,PB,'c',FL+sh(286,356),g(476,104,f'<path d="M-34 -24H34V14H0L-16 30V14H-34Z" fill="#fff" {O}/><path d="M-18 -5h.1M0 -5h.1M18 -5h.1" {O} style="stroke-width:9"/>'),hold=phone)
cb=dict(c0,l=5,t=1.2,r=-9,h=-6,y=3)
car0=f'<path d="M20 340H580" {O} stroke-dasharray="60 30" class="gd"/>'+g(300,0,f'<path d="M-214 300V214Q-212 196 -190 194L-130 188V170Q-130 160 -120 160H-96V262H66V188L186 206Q214 212 214 238V300Q214 306 206 306H-206Q-214 306 -214 300Z" fill="{RED}" {O}/><path d="M66 190L36 104" fill="none" {O} style="stroke-width:9"/><rect x="176" y="224" width="36" height="20" rx="10" fill="#ffc93c" {O}/><path d="M-84 262V166Q-84 154 -74 154T-64 166L-58 246H10Q18 246 18 262Z" fill="#8a2140" {O}/>','jg')
car1=g(300,0,f'<path d="M66 214L36 190" {O} style="stroke-width:8"/><ellipse cx="33" cy="182" rx="7" ry="22" transform="rotate(-24 33 182)" fill="none" {O} style="stroke-width:7"/><path d="M-98 258H68" {O} style="stroke-width:9"/>','jg')+g(180,304,wheel,'wh')+g(424,304,wheel,'wh')
act('drive',258,232,c0,cb,'l',car0,car1,GD(.7,90)+'.jg{animation:jg .4s ease-in-out infinite}@keyframes jg{50%{transform:translateY(-4px)}}.wh{animation:sp 1s linear infinite}@keyframes sp{to{transform:rotate(360deg)}}',S=.84)
LU=dict(f,fh=(64,-38),bh=(58,-38));LD=dict(f,x=-20,y=14,r=26,l=6.8,t=2.4,c=-3.4,h=-20,fh=(60,50),bh=(54,50))
(ax,ay),(bx_,by_)=world(LD),world(LU)
act('lift',262,HIP,dict(f,x=-6,r=4,fa=(-24,-20),ba=(-14,-20)),LD,'l',FL+sh(290,356,170),mid=g(ax+20,ay-2,bxs))
act('gym',280,HIP,dict(w0,fa=(-26,-26),ba=(-44,-26)),dict(w0,x=8,r=-4,l=-4.4,t=-1.6,c=1.2,h=6,fa=(-40,-116),ba=(-60,-116)),'l',FL+sh(296,356,140),hold=bell,bhold=bell,top=band)
nb=dict(bd,c=8.4,t=-.4,h=-24)
act('sleep',0,0,dict(bd,c=6,h=-20),nb,'c',face='shut>ouch')
b_,c_=SC['xsleep'];sx,sy=SPOT['sleep'];m=TR(0,0,0)
def rotspot(p,i):
    a,b=spot(0,0,p,i);X,Y=a*6,b*4;return round((366+Y)/6,1),round((241-X)/4,1)
SPOT['sleep']=rotspot(nb,20)
SC['xsleep']=(f'<path d="M58 210V350M548 250V350" fill="none" {O} style="stroke-width:13"/><rect x="60" y="272" width="486" height="48" rx="14" fill="#fff" {O}/><path d="M66 296H540" stroke="#e3d3d8" stroke-width="4" stroke-dasharray="14 12"/><path d="M92 272Q70 196 116 184Q186 176 218 214Q236 244 230 272Z" fill="#bfe6ff" {O}/><path d="M112 206q14 -8 30 -6" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/>'+f'<g transform="translate(366,241) rotate(-90)">{b_}</g>'+f'<path d="M336 272Q328 212 356 202Q408 186 436 200Q458 174 488 190Q514 206 520 272Z" fill="{RED}" {O}/><path d="M378 268Q374 236 384 216M430 268Q432 238 426 218" fill="none" stroke="#ffb7c3" stroke-width="5" stroke-linecap="round"/><path d="M470 44a34 34 0 1 0 30 52a28 28 0 0 1 -30 -52Z" fill="#ffc93c" {O}/>'+star(420,110,8)+star(540,140,7),c_)
COM=f'.vl,.vt,.vc{{fill:{BONE};stroke:{BONE};stroke-width:0}}path.vl,path.vt,path.vc{{stroke-width:2.6}}'+'.blink{transform-origin:0 -41px;animation:bk 4.2s linear infinite}@keyframes bk{0%,88%,92%,96%,100%{transform:none}90%,94%{transform:scaleY(.08)}}@keyframes tw{0%,100%{opacity:.35;transform:scale(.75)}50%{opacity:1;transform:scale(1.1)}}@keyframes fl{50%{transform:translateY(-5px);opacity:.4}}.d1{animation-delay:-.6s!important}.d2{animation-delay:-1.2s!important}'
import os
def fix(s):
    s=s.replace('.fl{animation:tw','.fl{animation:pu')
    return s+'@keyframes pu{50%{opacity:.35}}'
import re
def one(b,who):   # keep one doctor only
    drop='hb' if who==0 else 'ha';keep='ha' if who==0 else 'hb'
    while f'<g class="{drop}">' in b:
        i=b.index(f'<g class="{drop}">');d=0
        for m in re.finditer(r'<g[ >]|</g>',b[i:]):
            d+=1 if m[0]!='</g>' else -1
            if d==0: b=b[:i]+b[i+m.end():];break
    return b.replace(f' class="{keep}"','') if who==0 else b.replace(f' class="{keep}"','').replace(BSK,SK[1]).replace(BSD,SD[1])
for k,(b,c) in SC.items():
    for w,sfx in((0,''),(1,'-b')):
        open(f'/home/claude/m/anim/{k}{sfx}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 400"><style>{COM}{fix(c)}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>{one(b,w)}</svg>')
print({k:os.path.getsize(f'/home/claude/m/anim/{k}.svg') for k in SC})
