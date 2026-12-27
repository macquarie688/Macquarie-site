"""Slides 3 and 4: what the disc and the facet joints are for. python3 jobgif.py disc|facet [test]"""
import math,sys,os,shutil
import ig,seg3 as G,flexgif as F
from playwright.sync_api import sync_playwright
I=G.I;S=155;V=G.V;PX,PY=120,78;ez=F.ez;CA=G.CA
ln=lambda d,c,w,x='':f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {x}/>'
tp=f'<ellipse cx="-34" cy="-24" rx="21" ry="15" fill="#fff6dc" stroke="{I}" stroke-width="4" transform="rotate(-14 -34 -24)"/>'
P=lambda q:f'{q[0]:.1f} {q[1]:.1f}'
def seg(th,dy,b,f,gx,gw,gh,glow=0,hot=0,red=0):
    """th: tilt of the upper bone, dy: how far it drops; b,f: bulge at the back and front; g*: gel"""
    a=math.radians(th);R=lambda x,y:(PX+(x-PX)*math.cos(a)-(y-PY)*math.sin(a),PY+dy+(x-PX)*math.sin(a)+(y-PY)*math.cos(a))
    G._n[0]=0;T=f'translate(0,{dy:.2f}) rotate({th:.3f} {PX} {PY})'
    TL,TR,BL,BR=R(24,51),R(194,51),(24,104),(196,104);my=(TL[1]+BL[1])/2;fy=(TR[1]+BR[1])/2
    d=f'M{P(TL)}Q{(TL[0]+TR[0])/2:.1f} {(TL[1]+TR[1])/2-6:.1f} {P(TR)}C{TR[0]+f:.1f} {TR[1]+5:.1f} {BR[0]+f:.1f} {BR[1]-4:.1f} {P(BR)}Q110 109 {P(BL)}C{BL[0]-b:.1f} {BL[1]-4:.1f} {TL[0]-b:.1f} {TL[1]+5:.1f} {P(TL)}Z'
    rg=''.join(f'<path d="M{x} {R(x,56)[1]:.1f}Q{x+(-1 if x<110 else 1)*(k+(b if x<110 else f)*.55):.1f} {(R(x,56)[1]+99)/2:.1f} {x} 99" fill="none" stroke="#b55f69" stroke-width="4" stroke-linecap="round"/>' for x,k in((36,1),(50,0),(170,0),(184,1)))
    gy=(R(gx,53)[1]+106)/2
    disc=f'<defs><linearGradient id="dg"><stop offset="0" stop-color="{F.mix("#e58a90","#ff2347",red)}"/><stop offset=".5" stop-color="#e58a90"/></linearGradient></defs><path d="{d}" fill="url(#dg)" stroke="{I}" stroke-width="4.500"/>{rg}<ellipse cx="{gx:.1f}" cy="{gy:.1f}" rx="{gw:.1f}" ry="{gh:.1f}" fill="url(#ge)" stroke="#3f9dc4" stroke-width="4" transform="rotate({th/2:.1f} {gx:.1f} {gy:.1f})"/>'
    nv='M4 -700Q0 60 6 800';nerve=ln(nv,I,27)+ln(nv,'#ffc84a',19)
    lo=[(-55,62),(-63,84),(-67,103)];up=[R(-67,60),R(-73,84),R(-81,107)]
    q=lambda p:f'M{P(p[0])}Q{P(p[1])} {P(p[2])}'
    j=(ln(q(lo),'#46b9e6',40,f'opacity="{.3+.25*glow:.2f}"')+ln(q(up),I,17)+ln(q(lo),I,17)+ln(q(up),F.mix(CA,'#ff2347',hot),10+2*hot)+ln(q(lo),F.mix('#a5e2fb','#ff8f9c',hot),10+2*hot))
    return nerve+disc+f'<g transform="translate(0,{S})">{G.bone(V)}{tp}</g><g transform="{T}">{G.bone(V)}{tp}</g>'+j,gy
def arrow(x,y,L,s,o,c='#a81e3a'):
    d=f'M0 {-L}V-4M-17 -21L0 -3L17 -21';return f'<g transform="translate({x:.1f},{y:.1f}) scale(1,{s})" opacity="{o:.2f}">'+ln(d,'#fff',23)+ln(d,c,12)+'</g>'
def disc(t):
    u=(t/1.5)%1
    h=ez((u-.2)/.34) if u<.54 else 1-ez((u-.54)/.38)
    v=(u-.92)%1;c=math.sin(math.pi*min(1,v/.30))**1.3 if v<.30 else 0     # squash while on the ground
    sp=-.22*math.sin(math.pi*min(1,(v-.30)/.24)) if .30<=v<.54 else 0        # springs a little past its rest height
    k=c+sp
    s,gy=seg(0,23*k,9+22*k,9+22*k,110,50+15*k,17-6.5*k)
    aw=''.join(arrow(x,-62+23*k,50,1,ez(c*1.6)) for x in(44,110,176))+''.join(arrow(x,218,46,-1,ez(c*1.6)) for x in(44,110,176))
    o=ez(c*1.6);sd=lambda q:ln(f'M{110+q*62} {gy:.1f}H{110+q*(86+6*c)}M{110+q*(74+6*c)} {gy-9:.1f}L{110+q*(87+6*c)} {gy:.1f}L{110+q*(74+6*c)} {gy+9:.1f}','#fff',6)
    return G.DEF+f'<g transform="translate(0,{18-52*h:.2f})">{s}<g opacity="{o:.2f}">{sd(1)}{sd(-1)}</g>{aw}</g>',(ez(c*2) if v<.30 else 0),(1 if v>=.30 else 1-ez(c*2)),t*1000
def facet(t):
    p=(t/4)%1;K=((0,0),(.2,-1),(.32,-1),(.62,1),(.78,1),(1,0))
    for (a,x),(b,y) in zip(K,K[1:]):
        if a<=p<=b: k=x+(y-x)*ez((p-a)/(b-a));break
    fl,ex=max(0,k),max(0,-k);th=13*fl-7*ex
    s,gy=seg(th,0,8+12*fl-2*ex,9-3*fl+10*ex,110-26*fl+14*ex,50,17,abs(k))
    def arc(o,s):
        c=lambda a:(110+s*206*math.sin(math.radians(a)),62-206*math.cos(math.radians(a)));A,B=c(-22),c(20)
        e=c(20);h1,h2=c(13.5),c(13.5);r=(h1[0]-110,h1[1]-62);n=lambda m:(110+r[0]*m,62+r[1]*m)
        d=f'M{P(A)}A206 206 0 0 {1 if s>0 else 0} {P(B)}M{P(n(1.085))}L{P(e)}L{P(n(.915))}'
        return f'<g opacity="{o:.2f}">'+ln(d,'#fff',23)+ln(d,'#a81e3a',12)+'</g>'
    ring=f'<circle cx="-68" cy="{88-10*k:.1f}" r="66" fill="none" stroke="#fff" stroke-width="13"/><circle cx="-68" cy="{88-10*k:.1f}" r="66" fill="none" stroke="#1c8fc0" stroke-width="7"/>'
    return G.DEF+f'<g transform="translate(0,22)">{s}{ring}{arc(ez(fl*1.6),1)}{arc(ez(ex*1.6),-1)}</g>',ez(fl*2),ez(ex*2),6000*p
def pain(t):
    k=F.kt(t);pu=.5-.5*math.cos(2*math.pi*(t-2.0)/.68);r=ez((k-.5)/.45);hot=r*(.45+.55*pu)
    s,gy=seg(-11*k,8*k,8+3*k,9+9*k,110+36*k,50-8*k,17+3*k,0,hot,k)
    a=math.radians(-11*k);ty=PY+8*k+(30-PX)*math.sin(a)+(51-PY)*math.cos(a)
    cx,cy=-70,92+12*k
    sw=f'<g opacity="{hot:.2f}"><circle cx="{cx}" cy="{cy:.1f}" r="{78+10*pu:.1f}" fill="#ff2347" opacity=".2"/><ellipse cx="{cx}" cy="{cy:.1f}" rx="{36+5*pu:.1f}" ry="{54+6*pu:.1f}" fill="#ff2347" opacity=".42" transform="rotate(14 {cx} {cy:.1f})"/></g>'
    ry=''.join(f'<path d="M{cx+(98+8*pu)*math.cos(math.radians(q)):.0f} {cy+(98+8*pu)*math.sin(math.radians(q)):.0f}L{cx+(124+8*pu)*math.cos(math.radians(q)):.0f} {cy+(124+8*pu)*math.sin(math.radians(q)):.0f}" stroke="#ff2347" stroke-width="10" stroke-linecap="round"/>' for q in(158,180,202))
    ar=ez((k-.15)/.4);aw=arrow(34,ty-3+3*pu*r,46,1,ar,'#ff2347')+arrow(34,107-3*pu*r,46,-1,ar,'#ff2347')
    pin=lambda x,y,tx,ty_,l,o:f'<g opacity="{o:.2f}">'+ln(f'M{x} {y}L{tx} {ty_:.0f}',I,5)+f'<circle cx="{tx}" cy="{ty_:.0f}" r="7" fill="{I}" stroke="#fff" stroke-width="3"/><circle cx="{x}" cy="{y}" r="22" fill="{I}" stroke="#fff" stroke-width="5"/><text x="{x}" y="{y+10}" text-anchor="middle" font-family="Fira Sans" font-weight="800" font-size="28" fill="#fff">{l}</text></g>'
    back=ez(k/.15);cv=lambda q:(110-206*math.sin(math.radians(q)),62-206*math.cos(math.radians(q)))
    return G.DEF+f'<g transform="translate(0,22)">{s}{sw}<g opacity="{r:.2f}">{ry}</g>{aw}{pin(-190,-96,-72,cy-8,"A",r)}{pin(128,176,62,96,"B",ar)}</g>',r,ar,1650*k,r
JOB=dict(
 pain=dict(f=pain,T=5,bg='#dff0ea',i=5,h='It could be your facet joints if it hurts more when you',ul=("Lean back","Twist or turn","Stand for long"),n=2,car=('stretch-b',300,'78 -18 404 404'),k=(('A','Facet joint jams and inflames'),('B','Back of the disc is squeezed')),vb='-300 -168 600 470'),
 disc=dict(f=disc,T=3,bg='#fff3cf',i=2,h='Your disc is your built-in cushion',p='Every step you take, it squashes to soak up the load, then springs back.',car=('jump',300,'95 -32 410 410'),k=(('You land','The disc squashes and spreads the load'),('You lift off','It springs back into shape')),vb='-300 -168 600 504'),
 facet=dict(f=facet,T=4,bg='#dff0ea',i=3,h='Your facet joints guide every move',p='They glide like small hinges, and stop you bending or twisting too far.',car=('stretch-b',300,'78 -18 404 404'),k=(('Bend forward','The joints glide open'),('Lean back','The joints glide closed')),vb='-300 -184 600 504'))
CSS=F.CSS+'''.top p{font-size:46px;font-weight:500;line-height:1.28}.zm .k{gap:52px}.zm .k div{font-size:33px}.zm .k strong{display:block;color:#a81e3a;font-size:40px;font-weight:800;margin-bottom:6px;line-height:1.1}.top .pic{align-items:center}'''
def html(J):
    n,w,vb=J['car'];old=ig.FC;c=ig.car(n,0,284,vb).replace('class="ou"','class="ou" opacity="0"')
    k=''.join(f'<div><strong>{a}</strong>{b}</div>' for a,b in J['k'])
    H=f'<h2 style="font-size:82px">{J["h"]}</h2>';B=f'<p>{J["p"]}</p>' if 'p' in J else ig.li(J['ul']);X=''
    if 'n' in J:
        H=f'<div style="display:flex;gap:30px"><span class="n" style="flex:none">{J["n"]}</span><h2 style="font-size:74px">{J["h"]}</h2></div>'
        k=''.join(f'<div><b>{a}</b>{b}</div>' for a,b in J['k']);X='.top .pic{height:280px}.zm{height:500px}.top .pic{position:relative}.top .pic u{position:absolute;left:78px;top:136px;width:76px;height:76px;border-radius:50%;background:radial-gradient(#ff2347cc,#ff234766 55%,#ff234700 72%)}'
        c+='<u class="gl"></u>'
    return f'''<meta charset=utf-8><style>{CSS}{X}</style><body style="background:{J['bg']};gap:30px">{H}<div class="top"><div class="pic">{c}</div>{B}</div><div class="zm"><svg viewBox="{J['vb']}" id="z"></svg><div class="k">{k}</div></div>{ig.foot(J['i'])}'''
def shoot(g,J,t,path):
    s,a,b,ct,*z=J['f'](t);z=z[0] if z else 0
    g.evaluate('''([s,a,b,ct,z])=>{document.querySelectorAll('.ou').forEach(e=>e.setAttribute('opacity',z>.15?1:0));document.querySelectorAll('.gl').forEach(e=>e.style.opacity=z);document.querySelector('#z').innerHTML=s;document.querySelectorAll('.top .pic *').forEach(e=>e.getAnimations().forEach(x=>{x.pause();x.currentTime=ct}));[a,b].forEach((v,i)=>document.querySelectorAll('.k div')[i].style.opacity=.25+.75*v)}''',[s,a,b,ct,z])
    g.screenshot(path=path,type='jpeg',quality=95)
if __name__=='__main__':
    n=sys.argv[1];J=JOB[n];D='/tmp/fx-'+n;shutil.rmtree(D,ignore_errors=True);os.makedirs(D)
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1350});g.set_content(html(J));g.wait_for_timeout(500)
        print(n,g.evaluate('[document.documentElement.scrollHeight,document.querySelector("footer").getBoundingClientRect().bottom]'))
        if len(sys.argv)>2:
            from PIL import Image
            o=Image.new('RGB',(1960,820),'#888')
            for i,t in enumerate((.1,.42,.8) if n=='disc' else (0,1.05,2.8) if n=='facet' else (0,1.5,3.02)): shoot(g,J,t,'/tmp/f.jpg');o.paste(Image.open('/tmp/f.jpg').resize((646,808)),(i*655,0))
            o.save(f'ig/sheet-{n}.png')
        else:
            for i in range(J['T']*30): shoot(g,J,i/30,f'{D}/{i:03d}.jpg')
