# close-ups inside the spine, side view, front of the body on the right. The drawing at rest shows the problem; css starts it healthy.
import math
I_,BN,BN2,DK,HT='#571024','#fff4dd','#e9d3a8','#7db7d6','#ff2347'
D=9
OL=f'stroke="{I_}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"'
def G(t,inner,cls=''): return f'<g transform="{t}">'+(f'<g class="{cls}">{inner}</g>' if cls else inner)+'</g>'
class S_:
    def __init__(s): s.css=''
    def mv(s,cls,healthy,t0=22,t1=44,mid=None):   # healthy transform -> none (problem)
        m=f'{mid[0]}%{{transform:{mid[1]}}}' if mid else ''
        s.css+=f'.{cls}{{animation:{cls} {D}s ease-in-out infinite}}@keyframes {cls}{{0%,{t0}%,100%{{transform:{healthy}}}{m}{t1}%,95%{{transform:none}}}}';return cls
    def fr(s,cls,healthy,bad,t0=22,t1=44):   # both ends spelled out
        s.css+=f'.{cls}{{animation:{cls} {D}s ease-in-out infinite;transform:{bad}}}@keyframes {cls}{{0%,{t0}%,100%{{transform:{healthy}}}{t1}%,95%{{transform:{bad}}}}}';return cls
    def op(s,cls,t0=24,t1=40):
        s.css+=f'.{cls}{{animation:{cls} {D}s ease-in-out infinite}}@keyframes {cls}{{0%,{t0}%,100%{{opacity:0}}{t1}%,95%{{opacity:1}}}}';return cls
def bg(front=500,back=70):
    st=''.join(f'<path d="M{x} -10C{x+14} 110 {x-14} 260 {x+4} 410" fill="none" stroke="#eda797" stroke-width="11"/>' for x in range(6,back,22))
    st+=''.join(f'<path d="M{x} -10C{x+10} 130 {x-10} 270 {x} 410" fill="none" stroke="#f1b3a4" stroke-width="9"/>' for x in range(front+30,620,26))
    return f'<rect width="600" height="400" fill="#f8cabd"/>{st}'
def vb(w,h,spots=True):   # vertebral body, centred
    a,b=w/2,h/2
    e,c,w_=min(9,h*.08),min(14,h*.16),min(13,h*.12)
    d=f'M{-a} {-b}Q0 {-b+e:.1f} {a} {-b}Q{a+6} {-b+2} {a+3} {-b+c:.1f}Q{a-w_:.1f} 0 {a+3} {b-c:.1f}Q{a+6} {b-2} {a} {b}Q0 {b-e:.1f} {-a} {b}Q{-a-6} {b-2} {-a-3} {b-c:.1f}Q{-a+w_:.1f} 0 {-a-3} {-b+c:.1f}Q{-a-6} {-b+2} {-a} {-b}Z'
    sp=''.join(f'<ellipse cx="{x*w:.0f}" cy="{y*h:.0f}" rx="{r}" ry="{r*.7:.1f}" fill="{BN2}"/>' for x,y,r in((-.28,-.2,6),(-.05,-.05,5),(.2,-.22,7),(.3,.12,5),(-.18,.2,6),(.08,.24,5))) if spots else ''
    return f'<path d="{d}" fill="{BN}" {OL}/>{sp}'
def lab(x,y,t,x2,y2,anc='middle'):
    return f'<path d="M{x2[0]} {x2[1]}L{y2[0]} {y2[1]}" stroke="{I_}" stroke-width="3"/><circle cx="{y2[0]}" cy="{y2[1]}" r="5" fill="{I_}"/><text x="{x}" y="{y}" text-anchor="{anc}" font-size="27" font-weight="700" font-family="\'Fira Sans\', \'Noto Sans Tamil\', \'PingFang SC\', \'Noto Sans SC\', sans-serif" fill="{I_}" stroke="#fff" stroke-width="7" paint-order="stroke" stroke-linejoin="round">{t}</text>'
def arrow(x,y,rot,cls='',s=1): return G(f'translate({x},{y}) rotate({rot}) scale({s})',f'<path d="M0 -40V8M-17 -12L0 10L17 -12" fill="none" stroke="#fff" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/><path d="M0 -40V8M-17 -12L0 10L17 -12" fill="none" stroke="{HT}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>',cls)
def glow(x,y,r,cls): return f'<g class="{cls}"><circle cx="{x}" cy="{y}" r="{r}" fill="{HT}" opacity=".16" class="pu"/><circle cx="{x}" cy="{y}" r="{r*.66:.0f}" fill="{HT}" opacity=".24" class="pu"/></g>'
def bolt(x,y,s,cls): return G(f'translate({x},{y}) scale({s})',f'<path d="M6 -34L-16 4H-2L-8 34L18 -8H3Z" fill="#ffc93c" {OL}/>',cls)
PU='.pu{animation:pu 1s ease-in-out infinite}@keyframes pu{50%{opacity:.4}}'
# ---------------- lower back: the real 3D bones from the services section (BodyParts3D). Units = that picture's 960 x 1720.
IDS='4b7685823895dbd4cf423b49c2aaa672 4201c6caf3256159d8874bf6d9c198f9 50ae5c4767c95a965f7bc3c04fc01502 61352d545b878fde84fe859bd212b051 5d65f7ad099481abc2b2a88cef870ece'.split()
IMG='/_blob/%s'
bone=lambda i:f'<image href="{IMG%IDS[i]}" width="960" height="1720"/>'
DR,DRD,GEL,GELD='#c0707a','#8f4a54','#bfe3f2','#4f9fc4'
def stroke(d,c,w,x=''): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{x}/>'
def low(s,bad,disc,gel,back,front='',over='',nv='',red='',t=(22,44),jig=False,nerve_bad=''):
    """bad: where the upper bones end up (they start 24 higher, level); disc, gel: healthy transforms; back/front: bulges"""
    s.mv('u','translate(0,-24px)',*t) if 0 else None
    s.css+=f'.u{{animation:u {D}s ease-in-out infinite}}@keyframes u{{0%,{t[0]}%,100%{{transform:translate(0,-24px)}}{t[1]}%,95%{{transform:{bad}}}}}'
    if jig: s.css+='.jig{animation:jig .28s ease-in-out infinite}@keyframes jig{50%{transform:translateY(5px)}}'
    fib=''.join(f'<path d="M{x} 925Q{x+q} 1005 {x-4} 1095" fill="none" stroke="{DRD}" stroke-width="4"/>' for x,q in((572,-14),(596,-11),(622,-8),(812,10),(838,14),(864,18)))
    body=f'<path d="M562 915H872C905 950 925 975 925 1010C925 1045 905 1075 880 1105H562C552 1070 540 1040 540 1008C540 975 552 945 562 915Z" fill="{DR}" stroke="{DRD}" stroke-width="5"/>{fib}'
    n=lambda c,w:stroke('M520 790C492 835 474 900 478 945C482 990 490 1012 500 1030C520 1072 548 1110 562 1170',c,w)
    dr=f'<ellipse cx="487" cy="962" rx="27" ry="44" transform="rotate(-10 487 962)" fill="%s" stroke="%s" stroke-width="5"/>'
    nerve=n('#8a5a12',34)+dr%('#ffc84a','#8a5a12')+n('#ffc84a',25)+stroke('M474 910C466 945 472 988 492 1030',"#ffe9a6",5)
    if red: nerve+=f'<g class="{red}">'+dr%(HT,'#8a5a12')+n(HT,25)+stroke('M500 1030C520 1072 548 1110 562 1170','#fff',9,' stroke-dasharray="3 34" class="fw"')+'</g>';s.css+='.fw{animation:fw .6s linear infinite}@keyframes fw{to{stroke-dashoffset:-37}}'
    nerve=f'<g class="{nv}"{nerve_bad}>{nerve}</g>' if nv else nerve
    d2='<path d="M540 655L884 628Q915 660 902 725L556 722Q528 690 540 655Z" fill="#a9686f"/>';d4='<path d="M512 1250L858 1322Q872 1380 836 1462L505 1345Q488 1300 512 1250Z" fill="#a9686f"/>'
    up=f'<g class="u" style="transform:{bad}">'+(f'<g class="jig">' if jig else '<g>')+d2+bone(1)+bone(2)+over+'</g></g>'
    return (f'<rect width="600" height="400" fill="#f8ece5"/>@W<g transform="translate(-33.333,-493.333) scale(.666667)">'
      +back+front+f'<g class="{disc}">{body}</g>'+f'<g class="{gel}"><ellipse cx="715" cy="1012" rx="112" ry="37" fill="{GEL}" stroke="{GELD}" stroke-width="5"/><ellipse cx="672" cy="996" rx="34" ry="7" fill="#fff"/></g>'
      +d4+bone(4)+bone(3)+'@@'+nerve+up+'</g>')
def blob(x,y,rx,ry,cls): return f'<g transform="translate({x},{y})"><g class="{cls}"><ellipse rx="{rx}" ry="{ry}" fill="{DR}" stroke="{DRD}" stroke-width="5"/></g></g>'
edge=lambda d,cls:f'<g class="{cls}">'+stroke(d,HT,15,' opacity=".85"')+'</g>'
def desk(L):   # slouched: the front closes, the back opens, the disc bulges back
    s=S_();s.css+='.u,.di{transform-origin:850px 1030px}.ge{transform-origin:715px 1012px}'
    b=low(s,'translate(0,-4px) rotate(8deg)',s.mv('di','none'),s.fr('ge','none','translate(-62px,-6px) rotate(4deg) scale(.98,1.14)'),blob(545,1000,34,50,s.fr('bu','translate(16px,0) scale(.5,.7)','translate(-14px,-6px)')),over='',red=s.op('nr',43,44))
    s.css+='.nf{animation:nf .7s ease-in-out infinite}@keyframes nf{0%,45%{opacity:1}60%,85%{opacity:.08}}'
    b=b.replace('<g class="nr">','<g class="nr"><g class="nf">');q=b.index('class="fw"/></g>');b=b[:q]+'class="fw"/></g></g>'+b[q+len('class="fw"/></g>'):]
    return b.replace('@@','')+glow(330,170,54,s.op('gl',36,48))+arrow(556,96,14,s.op('ar',20,28))+lab(548,226,L[0],(520,206),(470,180))+lab(330,330,L[1],(326,306),(306,226)),s.css+PU
FG=f'<g class="pu"><circle cx="236" cy="164" r="40" fill="{HT}" opacity=".22"/><circle cx="236" cy="164" r="25" fill="{HT}" opacity=".34"/></g>'
def drive(L):  # sitting plus every bump: the disc loses height and water
    s=S_();s.css+='.ge{transform-origin:715px 1012px}'
    b=low(s,'translate(0,17px)',s.mv('di','none'),s.fr('ge','none','translate(0,10px) scale(1.12,.42)'),blob(545,1008,30,34,s.fr('bu','translate(16px,0) scale(.5,.8)','translate(-12px,0)')),blob(903,1026,30,34,s.fr('bv','translate(-16px,0) scale(.5,.8)','translate(10px,0)')),jig=True,nv=s.fr('nv','none','translate(-5px,8px) scale(.985,.95)',34,46),red=s.op('nr',46,54))
    dr=lambda x,y,c:G(f'translate({x},{y})',f'<path d="M0 -25Q18 0 0 13Q-18 0 0 -25Z" fill="#6cc4ef" stroke="#1f6f95" stroke-width="3.500" stroke-linejoin="round"/>',c)
    s.css+=''.join(f'.{n}{{animation:{k} 2.2s ease-in {d}s infinite}}' for n,k,d in(('da','dq',0),('db','dq',-1.1),('dc','dp',-.5),('dd','dp',-1.6)))+'@keyframes dp{0%{transform:translate(-30px,0) scale(.4);opacity:0}30%{opacity:1}100%{transform:translate(12px,30px);opacity:0}}@keyframes dq{0%{transform:translate(26px,0) scale(.4);opacity:0}30%{opacity:1}100%{transform:translate(-22px,26px);opacity:0}}'
    return b.replace('@@','')+f'<g class="{s.op("dr",26,34)}">{dr(586,190,"dc")}{dr(590,204,"dd")}{dr(316,186,"da")}{dr(310,200,"db")}</g>'+arrow(462,70,0,s.op('ar',18,26))+arrow(450,300,180,'ar')+lab(548,258,L[0],(526,236),(500,196))+glow(300,186,50,s.op('gl',44,52))+f'<g class="gl">{FG}</g>'+bolt(268,262,.8,s.op('bo',50,58))+lab(356,346,L[1],(346,322),(328,256))+lab(112,52,L[2],(130,64),(226,152)),s.css+PU
def lift(L):   # round back, heavy box: the gel breaks out at the back and hits the nerve
    s=S_();s.css+='.u{transform-origin:850px 1030px}.ge{transform-origin:715px 1012px}'
    leak=f'<g transform="translate(520,1000)"><g class="{s.fr("lk","translate(62px,6px) scale(.1,.4)","none",42,54)}"><path d="M100 -20C64 -20 34 -22 14 -28C-10 -44 -50 -38 -52 0C-52 40 -12 48 14 30C34 18 64 22 100 24Z" fill="{GEL}"/><path d="M76 -20C54 -20 34 -22 14 -28C-10 -44 -50 -38 -52 0C-52 40 -12 48 14 30C34 18 54 20 76 22" fill="none" stroke="{GELD}" stroke-width="6" stroke-linecap="round"/><path d="M-32 -12q6 -12 20 -13" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round"/></g></g>'
    s.css+=f'.lo{{animation:lo {D}s linear infinite}}@keyframes lo{{0%,41%,100%{{opacity:0}}44%,95%{{opacity:1}}}}'
    b=low(s,'translate(0,-2px) rotate(9.5deg)',s.mv('di','none'),s.fr('ge','none','translate(-74px,-8px) rotate(4deg) scale(.86,1.16)',22,40),blob(545,1000,28,48,s.fr('bu','translate(16px,0) scale(.5,.7)','translate(-6px,-6px)')),nv=s.fr('nv','none','translate(-14px,0)',46,56),red=s.op('nr',50,58),nerve_bad='')
    return b.replace('@@','')+f'<g transform="translate(-33.333,-493.333) scale(.666667)" class="lo">{leak}</g>'+glow(292,176,62,s.op('gl',50,58))+bolt(236,190,.95,s.op('bo',54,60))+arrow(556,92,14,s.op('ar',20,28))+lab(548,226,L[0],(520,206),(470,180))+lab(356,346,L[1],(350,322),(334,272)),s.css+PU
def gym(L):    # full extension: the load tips onto the back edge of the bones, the front opens, facets jam, the nerve is pinched
    s=S_();s.css+='.u,.di{transform-origin:575px 1010px}.ge{transform-origin:715px 1012px}'
    ed=s.op('ed',34,46)
    b=low(s,'translate(-4px,17px) rotate(-11deg)',s.fr('di','none','translate(0,4px) rotate(-6deg)'),s.fr('ge','none','translate(52px,-14px) rotate(-5deg) scale(.96,1.2)'),blob(545,1006,34,30,s.fr('bu','translate(16px,0) scale(.5,.8)','translate(-10px,2px)')),blob(900,1012,26,62,s.fr('bv','translate(-20px,0) scale(.7,.7)','translate(-4px,-22px) rotate(-6deg)')),
      over=edge('M556 972L700 983',ed),nv=s.fr('nv','none','translate(-6px,8px) scale(.985,.96)',34,46),red=s.op('nr',46,54),nerve_bad='')
    b=b.replace('@@',edge('M552 1026L700 1050',ed))
    half=lambda x,y,r,c:arrow(x,y,r,c,.82)
    return (b+glow(340,184,58,s.op('gl',36,48))+f'<g class="gl"><circle cx="238" cy="166" r="30" fill="{HT}" opacity=".3" class="pu"/></g>'
      +f'<g class="{s.op("ar",18,26)}">'+f'<path d="M560 44C500 14 420 14 352 40" fill="none" stroke="#fff" stroke-width="22" stroke-linecap="round"/><path d="M374 12L346 42L384 58" fill="none" stroke="#fff" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/><path d="M560 44C500 14 420 14 352 40M374 12L346 42L384 58" fill="none" stroke="{HT}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/></g>'
      +half(372,136,0,s.op('a2',34,42))+half(372,240,180,'a2')+bolt(258,216,.85,s.op('bo',48,56))+lab(548,262,L[0],(526,240),(500,170))+lab(372,352,L[1],(362,328),(326,254))),s.css+PU
OB='stroke="#7a6136" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"'
NB='<defs><linearGradient id="bg1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fdf0bf"/><stop offset=".55" stop-color="#f3dfa6"/><stop offset="1" stop-color="#cdb077"/></linearGradient></defs><rect width="600" height="400" fill="#f8ece5"/>'
def vc(w,h):
    b=vb(w,h,False).replace(f'fill="{BN}" {OL}',f'fill="url(#bg1)" {OB}')
    return b+f'<path d="M{-w*.36:.0f} {h*.3:.0f}Q0 {h*.2:.0f} {w*.36:.0f} {h*.3:.0f}" fill="none" stroke="#c9ab70" stroke-width="3" stroke-linecap="round" opacity=".7"/>'
def ease(k): return k*k*(3-2*k)
def phone(L):
    """five neck bones; the ligament along the back is worked out frame by frame so it really stretches"""
    s=S_();n=5;gap=66
    def fk(k):
        R=[];x,y,a=346,362,1+6*k
        for i in range(n):
            if i:
                a_=a+(-3+11*k);r=math.radians(a);x,y=x+math.sin(r)*gap,y-math.cos(r)*gap;a=a_
            R.append((x,y,a))
        return R
    def pt(p,u,v): r=math.radians(p[2]);return p[0]+u*math.cos(r)-v*math.sin(r),p[1]+u*math.sin(r)+v*math.cos(r)
    TS=[(0,0),(20,0)]+[(20+24*j/5,ease(j/5)) for j in range(1,6)]+[(95,1)]+[(95+5*j/2,1-ease(j/2)) for j in(1,2)]
    def anim(cls,f):
        s.css+=f'.{cls}{{animation:{cls} {D}s linear infinite}}@keyframes {cls}{{'+''.join(f'{t:.1f}%{{transform:{f(k)}}}' for t,k in TS)+'}'
    def link(cls,i,u0,v0,u1,v1,draw,sq):
        def tr(k):
            R=fk(k);p,q=pt(R[i],u0,v0),pt(R[i+1],u1,v1);dx,dy=q[0]-p[0],q[1]-p[1];le=math.hypot(dx,dy);a=math.degrees(math.atan2(dx,-dy))
            return p,a,le
        rest=tr(0)[2]
        f=lambda k:(lambda p,a,le:f'translate({p[0]:.1f}px,{p[1]:.1f}px) rotate({a:.1f}deg) scale({(rest/le)**sq:.2f},{le/60:.3f})')(*tr(k))
        anim(cls,f);p,a,le=tr(1)
        return f'<g transform="translate({p[0]:.1f},{p[1]:.1f}) rotate({a:.1f}) scale({(rest/le)**sq:.2f},{le/60:.3f})" class="{cls}">{draw}</g>'
    # css transforms replace the attribute, so each frame gives the whole placement
    cord=''.join(link(f'c{i}',i,-66,0,-66,0,f'<path d="M0 6V-66" stroke="{I_}" stroke-width="24" stroke-linecap="round"/>',0) for i in range(n-1))+''.join(link(f'e{i}',i,-66,0,-66,0,'<path d="M0 6V-66" stroke="#ffd25e" stroke-width="15" stroke-linecap="round"/>',0) for i in range(n-1))
    red=s.op('lr',28,44)
    lig=''.join(link(f'l{i}',i,-164,16,-164,16,f'<rect x="-17" y="-64" width="34" height="68" rx="9" fill="#ffe0e6" stroke="{I_}" stroke-width="4.500"/><rect x="-17" y="-64" width="34" height="68" rx="9" fill="{HT}" stroke="{I_}" stroke-width="4.500" class="{red}"/><path d="M-8 0V-60M0 0V-60M8 0V-60" stroke="{I_}" stroke-opacity=".35" stroke-width="2.500"/>',1.1) for i in range(n-1))
    bones=''
    for i in range(n):
        R=fk(1)[i]
        disc=f'<rect x="-46" y="-{gap/2+12}" width="92" height="24" rx="10" fill="{DR}" stroke="{DRD}" stroke-width="5"/>' if i<n-1 else ''
        b=disc+vc(104,46)+f'<path d="M-84 -14C-104 -18 -140 -8 -170 4C-186 14 -180 34 -164 32C-138 28 -106 26 -84 16Z" fill="url(#bg1)" {OB}/>'
        anim(f'b{i}',lambda k,i=i:(lambda p:f'translate({p[0]:.1f}px,{p[1]:.1f}px) rotate({p[2]:.1f}deg)')(fk(k)[i]))
        bones+=f'<g transform="translate({R[0]:.1f},{R[1]:.1f}) rotate({R[2]:.1f})" class="b{i}">{b}</g>'
    gx=[pt(fk(1)[i],-164,16) for i in(1,2,3)];
    return NB+cord+lig+bones+glow(gx[1][0],gx[1][1],78,s.op('gl',34,46))+arrow(486,60,-52,s.op('ar',20,28))+f'<g class="{s.op("lb",30,40)}">'+lab(120,96,L[0],(150,106),(gx[2][0]+2,gx[2][1]+30))+'</g>'+lab(520,300,L[1],(488,292),(404,296)),s.css+PU
def sleep(L):
    s=S_()
    def pil(y): return f'<path d="M-52 {y-46}L52 {y-78}Q62 {y-76} 60 {y-62}L52 {y+38}Q50 {y+50} 40 {y+54}L-44 {y+82}Q-56 {y+82} -56 {y+70}L-60 {y-30}Q-60 {y-42} -52 {y-46}Z" fill="url(#bg1)" {OB}/>'
    up=pil(-86)+G('translate(152,-108)',vc(132,92))+f'<path d="M-62 -92C-96 -104 -124 -84 -146 -66C-156 -50 -142 -34 -124 -38C-100 -46 -84 -50 -60 -50Z" fill="url(#bg1)" {OB}/>'
    lo=pil(72)+G('translate(152,52)',vc(132,92))+f'<path d="M-62 66C-96 54 -124 74 -146 92C-156 108 -142 124 -124 120C-100 112 -84 108 -60 108Z" fill="url(#bg1)" {OB}/>'
    c0,c1=(308,206),(0,0)
    disc=f'<rect x="392" y="148" width="134" height="72" rx="18" fill="{DR}" stroke="{DRD}" stroke-width="5"/>'
    joint=G('translate(300,196) rotate(-17)',f'<rect x="-58" y="-9" width="116" height="18" rx="9" fill="#bfe6ff" stroke="{I_}" stroke-width="4"/><rect x="-58" y="-9" width="116" height="18" rx="9" fill="{HT}" stroke="{I_}" stroke-width="4" class="{s.op("jr",44,54)}"/>')
    s.css+=f'.u{{animation:u {D}s ease-in-out infinite}}@keyframes u{{0%,100%{{transform:rotate(-7deg) translate(-3px,-3px)}}7%{{transform:rotate(1deg)}}14%,20%{{transform:rotate(-7deg) translate(-3px,-3px)}}40%,95%{{transform:none}}}}'
    U=f'<g transform="translate({c0[0]},{c0[1]}) rotate(6)"><g class="u">{up}</g></g>';Lw=f'<g transform="translate({c0[0]},{c0[1]})">{lo}</g>'
    fb=lambda x:''.join(f'<path d="M{x+o*7} -20Q{x+o*19} 200 {x+o*7} 420" fill="none" stroke="{c}" stroke-width="15"/>' for o,c in((-1.5,'#c9414f'),(-.5,'#de6a6c'),(.5,'#c9414f'),(1.5,'#de6a6c')))
    mus=G('translate(74,200) scale(1.12,1)',G('translate(-74,-200)',f'<path d="M52 -20Q-6 200 52 420H96Q154 200 96 -20Z" fill="#8e1f33" {OL}/>'+fb(74)+f'<path d="M52 -20Q-6 200 52 420H96Q154 200 96 -20Z" fill="none" {OL}/>'),s.mv('mu','scale(.72,1)',48,60))
    lock=G('translate(306,196)',f'<path d="M-17 -8V-24a17 17 0 0 1 34 0V-8" fill="none" stroke="{I_}" stroke-width="16"/><path d="M-17 -8V-24a17 17 0 0 1 34 0V-8" fill="none" stroke="#e9eef2" stroke-width="7"/><rect x="-29" y="-10" width="58" height="44" rx="9" fill="#ffc93c" {OL}/><path d="M0 6V18" stroke="{I_}" stroke-width="8" stroke-linecap="round"/>',s.mv('lk','scale(0)',46,54,(51,'scale(1.25)')))
    return NB+disc+Lw+joint+U+mus+glow(306,196,82,s.op('gl',46,56))+lock+lab(540,366,L[0],(506,350),(352,214))+lab(152,40,L[1],(120,50),(92,92)),s.css+PU
def air(f):
    def h(L): b,c=f(L);i=b.index('@W');return b[:i]+'<g transform="translate(11,20) scale(.945)">'+b[i+2:]+'</g>',c
    return h
desk,drive,lift,gym=map(air,(desk,drive,lift,gym))
IN=dict(desk=desk,phone=phone,drive=drive,lift=lift,gym=gym,sleep=sleep)
if __name__=='__main__':
    T_=dict(desk=('Disc','Nerve'),drive=('Disc','Nerve','Facet joint'),lift=('Disc','Nerve'),phone=('Ligament','Bone'),gym=('Back muscle','Spine'),sleep=('Joint','Muscle'))
    for k,f in IN.items():
        b,c=f(T_[k]);open(f'/home/claude/m/anim/in_{k}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 400"><style>{c}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>{b}</svg>');print(k,len(b)+len(c),end=' ')
