"""Inside-the-joint animations for the blog: a/j-*.svg. Run: python3 joints.py [out folder]"""
import math,sys,os
import inside as N
I_='#3d0a18';SK,SKD='#f9d3bd','#3d0a18';CA='#8fd3ef';LIG='#fff6f2';MU,MUD='#d9636b','#8e1f33';HT='#ff2347'
DEF='<defs><linearGradient id="bg1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff6d6"/><stop offset=".55" stop-color="#f6e4b0"/><stop offset="1" stop-color="#d9bf88"/></linearGradient></defs>'
class A:
    def __init__(s): s.css=''
    def rot(s,c,x,y,a,b,t=2.4):
        s.css+=f'.{c}{{transform-origin:{x}px {y}px;animation:{c} {t}s ease-in-out infinite alternate}}@keyframes {c}{{0%,8%{{transform:rotate({a}deg)}}92%,100%{{transform:rotate({b}deg)}}}}';return c
    def tr(s,c,a,b,o='0 0',t=2.4):
        s.css+=f'.{c}{{transform-origin:{o};animation:{c} {t}s ease-in-out infinite alternate}}@keyframes {c}{{0%,8%{{transform:{a}}}92%,100%{{transform:{b}}}}}';return c
g=lambda c,x:f'<g class="{c}">{x}</g>'
B=lambda d,x='':f'<path d="{d}" fill="url(#bg1)" stroke="{I_}" stroke-width="5" stroke-linejoin="round" {x}/>'
ln=lambda d,c,w,x='':f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {x}/>'
def arc(cx,cy,r,a,b):
    p=lambda t:(cx+r*math.cos(math.radians(t)),cy+r*math.sin(math.radians(t)));(x,y),(u,v)=p(a),p(b)
    return f'M{x:.1f} {y:.1f}A{r} {r} 0 {int(abs(b-a)>180)} {int(b>a)} {u:.1f} {v:.1f}'
def band(d,w=16,c=LIG): return ln(d,I_,w+9)+ln(d,c,w)
def muscle(d,w=26): return ln(d,I_,w+9)+ln(d,MU,w)+ln(d,'#f3a3a0',w*.22)
glow=lambda x,y,r:f'<circle cx="{x}" cy="{y}" r="{r}" fill="{HT}" opacity=".18" class="pu"/><circle cx="{x}" cy="{y}" r="{r*.6:.0f}" fill="{HT}" opacity=".26" class="pu"/>'
def flesh(parts):   # [(class,d,w)]
    f=lambda c,x:g(c,x) if c else x
    return ''.join(f(c,ln(d,SKD,w+12)) for c,d,w in parts)+''.join(f(c,ln(d,SK,w)) for c,d,w in parts)
def shaft(x,y,L,w,e):  # bone hanging down from (x,y): plateau on top
    return f'M{x-e} {y}Q{x} {y+9} {x+e} {y}Q{x+e+4} {y+30} {x+w} {y+66}L{x+w-3} {y+L}H{x-w+3}L{x-w} {y+66}Q{x-e-4} {y+30} {x-e} {y}Z'
def knee():
    s=A();X,Y=300,158;r=s.rot('sh',X,Y,8,-62);p=s.rot('pa',X,Y,10,-52)
    o=flesh([(None,f'M-60 {Y-8}H{X-20}',186),(p,f'M{X} {Y}L{X+24} {Y-4}',150),(r,f'M{X+4} {Y}V520',140)])
    o+=g(p,band(arc(X,Y,76,-78,-18),17))+ln(f'M-40 {Y-62}H{X-30}',I_,25)+ln(f'M-40 {Y-62}H{X-30}',MU,16)
    o+=g(r,band(arc(X,Y,76,-22,46),15)+B(shaft(X-2,Y+62,330,24,54))+ln(f'M{X-50} {Y+57}Q{X-2} {Y+68} {X+46} {Y+57}',I_,20)+ln(f'M{X-50} {Y+57}Q{X-2} {Y+68} {X+46} {Y+57}',CA,11))
    o+=B(f'M-40 {Y-24}H{X-100}Q{X-60} {Y-30} {X-30} {Y-46}A54 54 0 1 1 {X-34} {Y+42}Q{X-64} {Y+22} {X-100} {Y+22}H-40Z')+ln(arc(X,Y,50,-60,95),CA,9)
    o+=g(p,f'<ellipse cx="{X+77}" cy="{Y-14}" rx="17" ry="31" fill="url(#bg1)" stroke="{I_}" stroke-width="5" transform="rotate(-8 {X+77} {Y-14})"/>')
    return s,o
def elbow():
    s=A();X,Y=226,262;r=s.rot('fa',X,Y,16,-68)
    o=flesh([(None,f'M{X+16} -60V{Y-20}',164),(r,f'M{X} {Y}H760',104)])
    o+=muscle(f'M{X+46} -30Q{X+64} 90 {X+50} 190',34)
    o+=g(r,B(f'M{X+38} {Y-34}Q{X+66} {Y-40} {X+96} {Y-24}L780 {Y-26}V{Y-4}L{X+96} {Y-6}Q{X+60} {Y-2} {X+38} {Y-8}Z')+B(f'M{X-44} {Y-34}Q{X-66} {Y-10} {X-56} {Y+28}Q{X-30} {Y+62} {X+30} {Y+44}L780 {Y+30}V{Y+8}L{X+70} {Y+8}Q{X+44} {Y+4} {X+42} {Y-2}A42 42 0 0 1 {X-34} {Y+24}Q{X-42} {Y+4} {X-30} {Y-26}Z')+ln(arc(X,Y,42,5,140),CA,9))
    o+=B(f'M{X-19} -40V{Y-90}Q{X-26} {Y-52} {X-34} {Y-14}A37 37 0 1 0 {X+36} {Y-14}Q{X+28} {Y-52} {X+21} {Y-90}V-40Z')
    return s,o
def shoulder():
    s=A();X,Y=290,170;r=s.rot('ar',X,Y,6,-88,2.8)
    o=flesh([(None,f'M60 {Y+40}V520',230),(None,f'M40 {Y-20}L{X-30} {Y+6}',120),(r,f'M{X} {Y}V560',116)])
    o+=g(r,muscle(arc(X,Y,64,-128,-72),17))
    o+=B(f'M{X-60} {Y-44}Q{X-46} {Y} {X-58} {Y+48}Q{X-96} {Y+56} {X-120} {Y+150}Q{X-150} {Y+190} {X-176} {Y+140}Q{X-216} {Y+30} {X-210} {Y-40}Q{X-120} {Y-30} {X-60} {Y-44}Z')
    o+=muscle(f'M{X-190} {Y-40}Q{X-120} {Y-62} {X-54} {Y-34}',19)
    o+=ln(arc(X,Y,58,152,212),CA,10)
    o+=g(r,B(f'M{X-20} {Y+340}V{Y+110}Q{X-24} {Y+66} {X-38} {Y+36}A52 52 0 1 1 {X+48} {Y+22}Q{X+26} {Y+70} {X+22} {Y+110}V{Y+340}Z')+ln(arc(X,Y,48,130,262),CA,9))
    o+=B(f'M{X-300} {Y-88}Q{X-180} {Y-128} {X-60} {Y-104}Q{X-46} {Y-92} {X-62} {Y-82}Q{X-180} {Y-100} {X-300} {Y-62}Z')+B(f'M{X-56} {Y-108}Q{X-10} {Y-124} {X+34} {Y-96}Q{X+42} {Y-80} {X+22} {Y-80}Q{X-16} {Y-92} {X-54} {Y-84}Q{X-66} {Y-96} {X-56} {Y-108}Z')
    return s,o
def hip():
    s=A();X,Y=270,158;r=s.rot('le',X,Y,10,-34,2.6)
    o=flesh([(None,'M165 -60V90',450),(r,f'M{X+44} {Y+20}V560',160)])
    o+=B(f'M{X-190} -40H{X+70}Q{X+88} 40 {X+44} {Y-62}A72 72 0 0 0 {X-54} {Y+48}Q{X-60} {Y+96} {X-110} {Y+132}Q{X-160} {Y+120} {X-150} {Y+70}Q{X-140} {Y} {X-180} {Y-60}Z')+ln(arc(X,Y,66,140,308),CA,11)
    o+=g(r,B(f'M{X-24} {Y+46}A54 54 0 1 1 {X+48} {Y-22}Q{X+76} {Y-14} {X+100} {Y-22}Q{X+134} {Y-16} {X+124} {Y+34}Q{X+108} {Y+80} {X+100} {Y+130}V{Y+360}H{X+50}V{Y+140}Q{X+36} {Y+96} {X-24} {Y+46}Z')+ln(arc(X,Y,49,120,330),CA,9)+muscle(f'M{X+116} {Y-10}Q{X+128} {Y-60} {X+104} {Y-104}',20))
    return s,o
def footb(X,Y,heel=False):
    c=lambda x,y,a,b,t=0:f'<ellipse cx="{X+x}" cy="{Y+y}" rx="{a}" ry="{b}" fill="url(#bg1)" stroke="{I_}" stroke-width="5" transform="rotate({t} {X+x} {Y+y})"/>'
    b=B(f'M{X-34} {Y+40}Q{X-92} {Y+34} {X-112} {Y+62}Q{X-124} {Y+104} {X-92} {Y+112}Q{X-40} {Y+104} {X+22} {Y+88}Q{X+44} {Y+66} {X+18} {Y+48}Z')
    b+=B(f'M{X-46} {Y+20}Q{X-44} {Y-22} {X-2} {Y-26}Q{X+36} {Y-24} {X+48} {Y+6}Q{X+76} {Y+14} {X+72} {Y+42}Q{X+40} {Y+56} {X-20} {Y+44}Q{X-46} {Y+40} {X-46} {Y+20}Z')
    b+=c(94,34,18,26,-14)+c(56,72,30,16,14)+c(124,52,18,20,20)
    b+=B(f'M{X+138} {Y+48}Q{X+150} {Y+34} {X+164} {Y+50}L{X+226} {Y+84}Q{X+246} {Y+84} {X+244} {Y+104}Q{X+232} {Y+116} {X+214} {Y+104}L{X+144} {Y+76}Q{X+130} {Y+66} {X+138} {Y+48}Z')
    return b
def toes(X,Y): return B(f'M{X+254} {Y+90}Q{X+272} {Y+84} {X+286} {Y+94}H{X+306}Q{X+316} {Y+104} {X+304} {Y+114}H{X+258}Q{X+244} {Y+104} {X+254} {Y+90}Z')
footf=lambda X,Y:f'M{X-78} {Y+66}Q{X} {Y+50} {X+60} {Y+48}Q{X+150} {Y+62} {X+226} {Y+90}'
def ankle():
    s=A();X,Y=230,196;r=s.rot('fo',X,Y,-15,26)
    o=flesh([(None,f'M{X-30} -90V{Y-30}',168),(r,footf(X,Y),104),(r,f'M{X+180} {Y+90}H{X+290}',66)])
    o+=muscle(f'M{X-74} -40Q{X-92} 40 {X-84} {Y-34}',24)+g(r,band(arc(X,Y,98,150,206),14))
    o+=g(r,footb(X,Y)+toes(X,Y)+ln(arc(X,Y,32,-160,-20),CA,10))
    o+=B(f'M{X-28} -40L{X-22} {Y-100}Q{X-34} {Y-60} {X-48} {Y-34}Q{X-52} {Y-14} {X-40} {Y-6}Q{X} {Y-60} {X+38} {Y-14}Q{X+50} {Y-30} {X+38} {Y-54}Q{X+22} {Y-80} {X+20} {Y-110}L{X+26} -40Z')
    return s,o
def heel():
    s=A();X,Y=200,196;px,py=X+232,Y+104;r=s.rot('he',px,py,0,20)
    o=flesh([(r,f'M{X-4} -120V{Y}',112),(r,footf(X,Y),104),(None,f'M{px-10} {py-10}H{px+66}',70)])
    pf=f'M{X-86} {Y+112}Q{X+70} {Y+92} {px-6} {py+12}'
    o+=toes(X,Y)+g(r,band(pf,15,'#ff8f9c')+footb(X,Y)+B(f'M{X-28} -90L{X-22} {Y-100}Q{X-34} {Y-60} {X-48} {Y-34}Q{X-52} {Y-14} {X-40} {Y-6}Q{X} {Y-60} {X+38} {Y-14}Q{X+50} {Y-30} {X+38} {Y-54}Q{X+22} {Y-80} {X+20} {Y-110}L{X+26} -90Z')+glow(X-84,Y+108,50))
    return s,o+ln('M30 347H570',I_,6)
def wrist():
    s=A();X,Y=236,200;r=s.rot('ha',X+10,Y,-19,19)
    fl=[(None,f'M-60 {Y}H{X}',128)]+[(r,f'M{X+20} {Y+a*.7}L{X+150} {Y+b}',84) for a,b in((-30,-44),(30,44))]
    F=[(-54,-74,300),(-20,-26,326),(16,22,316),(50,70,280)]
    fl+=[(r,f'M{X+140} {Y+b*.9}L{X+L} {Y+b*1.35}',36) for a,b,L in F]+[(r,f'M{X+30} {Y-40}L{X+130} {Y-142}',42)]
    o=flesh(fl)
    o+=B(f'M-40 {Y-46}H{X-90}Q{X-50} {Y-62} {X-28} {Y-58}Q{X-6} {Y-30} {X-24} {Y+4}Q{X-60} {Y-8} {X-90} {Y-16}H-40Z')+B(f'M-40 {Y+18}H{X-90}Q{X-50} {Y+14} {X-36} {Y+22}Q{X-24} {Y+36} {X-38} {Y+52}Q{X-60} {Y+52} {X-90} {Y+42}H-40Z')
    c=lambda x,y,a,b:f'<ellipse cx="{X+x}" cy="{Y+y}" rx="{a}" ry="{b}" fill="url(#bg1)" stroke="{I_}" stroke-width="5"/>'
    h=ln(arc(X+10,Y,38,130,238),CA,10)+c(8,-34,19,22)+c(6,2,17,18)+c(4,34,18,17)+c(42,-44,17,17)+c(44,-10,18,21)+c(42,28,18,19)
    def seg(x0,y0,x1,y1,w): 
        d=math.hypot(x1-x0,y1-y0);a=math.degrees(math.atan2(y1-y0,x1-x0));e=w*.62
        return f'<g transform="translate({x0:.0f},{y0:.0f}) rotate({a:.1f})">'+B(f'M4 {-e:.0f}Q18 {-w*.4:.0f} {d/2:.0f} {-w*.36:.0f}T{d-5:.0f} {-e:.0f}Q{d+3:.0f} 0 {d-5:.0f} {e:.0f}Q{d-18:.0f} {w*.4:.0f} {d/2:.0f} {w*.36:.0f}T4 {e:.0f}Q-4 0 4 {-e:.0f}Z')+'</g>'
    for a,b,L in F:
        pts=[(X+66,Y+a*.92),(X+146,Y+b*.92),(X+146+(L-146)*.52,Y+b*1.13),(X+L-2,Y+b*1.33)]
        h+=''.join(seg(*pts[i],pts[i+1][0]-6,pts[i+1][1],w) for i,w in enumerate((21,18,15)))
    h+=seg(X+44,Y-66,X+92,Y-108,20)+seg(X+94,Y-112,X+130,Y-146,17)
    return s,o+g(r,h)
def _pil(y): return B(f'M-52 {y-46}L52 {y-78}Q62 {y-76} 60 {y-62}L52 {y+38}Q50 {y+50} 40 {y+54}L-44 {y+82}Q-56 {y+82} -56 {y+70}L-60 {y-30}Q-60 {y-42} -52 {y-46}Z')
def _vb(x,y,w=140,h=96): return N.G(f'translate({x},{y})',N.vc(w,h).replace(N.OB,f'stroke="{I_}" stroke-width="5" stroke-linejoin="round"'))
UP=B('M-62 -92C-96 -104 -124 -84 -146 -66C-156 -50 -142 -34 -124 -38C-100 -46 -84 -50 -60 -50Z')+_pil(-86)+_vb(156,-108)
LO=B('M-62 66C-96 54 -124 74 -146 92C-156 108 -142 124 -124 120C-100 112 -84 108 -60 108Z')+_pil(72)+_vb(156,52)
def facet():
    s=A();r=s.rot('up',156,-28,8,-6);d=s.rot('di',156,-28,4,-3)
    fj=f'<g transform="translate(-8,-9) rotate(-17)"><rect x="-60" y="-11" width="120" height="22" rx="11" fill="{CA}" stroke="{I_}" stroke-width="4"/></g>'
    disc=g(d,f'<rect x="84" y="-66" width="144" height="78" rx="22" fill="#e58a90" stroke="#8f4a54" stroke-width="5"/><ellipse cx="156" cy="-27" rx="38" ry="15" fill="#bfe3f2" stroke="#4f9fc4" stroke-width="4"/>')
    return s,f'<g transform="translate(284,212) scale(1.06)">{disc}{LO}{fj}{g(r,UP)}<g class="gl">{glow(-6,-12,60)}</g></g>'
def disc():
    s=A();u=s.tr('up','translateY(-7px)','translateY(15px)',t=1.9);q=s.tr('sq','translateY(-3px) scale(.98,1.08)','translateY(7px) scale(1.12,.74)','156px -28px',1.9);w=s.tr('ge','translateY(-3px) scale(.92,1.2)','translateY(7px) scale(1.3,.62)','156px -28px',1.9)
    d=g(q,'<rect x="86" y="-68" width="140" height="80" rx="24" fill="#e58a90" stroke="#8f4a54" stroke-width="5"/>'+''.join(f'<path d="M{x} -54Q{x+k} -28 {x} -2" fill="none" stroke="#b55f69" stroke-width="4" stroke-linecap="round"/>' for x,k in((100,-10),(112,-8),(200,8),(212,10))))+g(w,'<ellipse cx="156" cy="-28" rx="36" ry="21" fill="#bfe3f2" stroke="#4f9fc4" stroke-width="5"/><ellipse cx="146" cy="-34" rx="12" ry="4" fill="#fff"/>')
    fj=f'<g transform="translate(-8,-9) rotate(-17)"><rect x="-60" y="-11" width="120" height="22" rx="11" fill="{CA}" stroke="{I_}" stroke-width="4"/></g>'
    return s,f'<g transform="translate(284,212) scale(1.06)">{fj}{d}{LO}{g(u,UP)}</g>'
def neck():
    s=A();n=6;gap=62;o=''
    def fk(k):
        R=[];x,y,a=300,420,1+4*k
        for i in range(n):
            if i:
                a_=a+(-5+10*k);r=math.radians((a+a_)/2);x+=math.sin(r)*gap;y-=math.cos(r)*gap;a=a_
            R.append((x,y,a))
        return R
    ez=lambda t:t*t*(3-2*t)
    st=lambda R:f'translate({R[0]:.1f}px,{R[1]:.1f}px) rotate({R[2]:.1f}deg)'
    skin='';bones=''
    for i in range(n):
        s.css+=f'.b{i}{{animation:b{i} 2.8s linear infinite alternate}}@keyframes b{i}{{'+''.join(f'{8+84*j/8:.1f}%{{transform:{st(fk(ez(j/8))[i])}}}' for j in range(9))+f'0%{{transform:{st(fk(0)[i])}}}100%{{transform:{st(fk(1)[i])}}}}}'
        top=i==n-1
        dk='' if top else f'<rect x="-44" y="-{gap/2+11}" width="88" height="22" rx="10" fill="#e58a90" stroke="#8f4a54" stroke-width="5"/>'
        body=dk+B('M-50 -16L-86 -20Q-96 0 -86 18L-50 14Z')+B('M-84 -13C-104 -17 -134 -6 -160 6C-174 16 -168 34 -152 32C-128 28 -104 26 -84 14Z')+_vb(0,0,100,40)
        if top: body+=B('M-128 -44Q-60 -56 56 -34Q120 -30 170 -60Q186 -150 150 -210H-130Q-176 -100 -128 -44Z')
        skin+=f'<g class="b{i}"><ellipse cx="-20" cy="0" rx="136" ry="56" fill="{SK}"/></g>'
        bones+=f'<g class="b{i}">{body}</g>'
    return s,f'<g transform="translate(66,54) scale(.8)">{bones}</g>'
ALL=dict(facet=facet,disc=disc,neck=neck,knee=knee,shoulder=shoulder,hip=hip,ankle=ankle,heel=heel,elbow=elbow,wrist=wrist)
def make(k):
    s,o=ALL[k]()
    css=s.css+'.pu{animation:pu 1.1s ease-in-out infinite}@keyframes pu{50%{opacity:.05}}@media(prefers-reduced-motion:reduce){*{animation-play-state:paused!important}}'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 400"><style>{css}</style>{DEF}{o}</svg>'
if __name__=='__main__':
    out=sys.argv[1];os.makedirs(out,exist_ok=True)
    for k in ALL: open(f'{out}/j-{k}.svg','w').write(make(k))
