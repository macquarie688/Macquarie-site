"""Animated slide 3: the segment flexes, the disc bulges back onto the nerve, the ligaments tighten and pulse red."""
import math,re,sys,os,subprocess
import ig,seg3 as G
from playwright.sync_api import sync_playwright
I=G.I;W=72;S=155;T=5.0;FPS=30;PX,PY=120,78
V=re.sub(r'(-?\d+) (-?\d+)',lambda m:f'{int(m[1])-W if int(m[1])<=9 else m[1]} {m[2]}',G.V)
ez=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
def mix(a,b,t):
    p=lambda c:[int(c[i:i+2],16) for i in(1,3,5)];return '#'+''.join(f'{round(u+(v-u)*t):02x}' for u,v in zip(p(a),p(b)))
def kt(t): return ez((t-.45)/1.95) if t<4.35 else 1-ez((t-4.35)/.6)
def scene(k,pu,t):
    th=math.radians(14*k);dn=4*k
    R=lambda x,y:(PX+(x-PX)*math.cos(th)-(y-PY)*math.sin(th),PY+dn+(x-PX)*math.sin(th)+(y-PY)*math.cos(th))
    P=lambda q:f'{q[0]:.1f} {q[1]:.1f}'
    r=ez((k-.5)/.45);hot=r*(.45+.55*pu)          # how inflamed right now
    ln=lambda d,c,w,x='':f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {x}/>'
    G._n[0]=0
    lo=f'<g transform="translate(0,{S})">{G.bone(V)}</g>';up=f'<g transform="translate(0,{dn:.2f}) rotate({14*k:.3f} {PX} {PY})">{G.bone(V)}</g>'
    tp=f'<ellipse cx="{-34-W}" cy="-24" rx="21" ry="15" fill="#fff6dc" stroke="{I}" stroke-width="4" transform="rotate(-14 {-34-W} -24)"/>'
    lo+=f'<g transform="translate(0,{S})">{tp}</g>';up+=f'<g transform="translate(0,{dn:.2f}) rotate({14*k:.3f} {PX} {PY})">{tp}</g>'
    # disc
    TL,TR,BL,BR=R(24,51),R(194,51),(24,104),(196,104);b=7+86*k;f=9-2*k
    post=lambda o:f'C{BL[0]-b-o:.1f} {BL[1]-2:.1f} {TL[0]-b-o:.1f} {TL[1]+6:.1f}'
    d=f'M{P(TL)}Q{(TL[0]+TR[0])/2:.1f} {(TL[1]+TR[1])/2-6:.1f} {P(TR)}Q{max(TR[0],BR[0])+f:.1f} {(TR[1]+BR[1])/2:.1f} {P(BR)}Q110 {BR[1]+5} {P(BL)}{post(0)} {P(TL)}Z'
    q=k;gx,gy=110-80*q,(77.5-5*q)
    disc=f'<defs><linearGradient id="dg"><stop offset=".5" stop-color="#e58a90"/><stop offset="1" stop-color="{mix("#e58a90","#ff2347",k)}"/></linearGradient></defs><path d="{d}" fill="url(#dg)" stroke="{I}" stroke-width="4.500"/>'
    disc+=''.join(f'<path d="M{x} {y0:.0f}Q{x+c} {(y0+98)/2:.0f} {x} 98" fill="none" stroke="#b55f69" stroke-width="3.500" stroke-linecap="round" opacity="{1-.5*k:.2f}"/>' for x,y0,c in((172,58+22*k,7),(185,58+25*k,8)))
    disc+=f'<ellipse cx="{gx:.1f}" cy="{gy:.1f}" rx="{50-12*q:.1f}" ry="{17+5*q:.1f}" fill="url(#ge)" stroke="#3f9dc4" stroke-width="4" transform="rotate({6*q:.1f} {gx:.1f} {gy:.1f})"/>'
    aa=ez(k/.3)*(1-ez((k-.99)/.01)*0)
    disc+=f'<g opacity="{aa:.2f}">'+ln(f'M{gx+90:.0f} {gy+7:.0f}H{gx+56:.0f}M{gx+68:.0f} {gy-4:.0f}L{gx+55:.0f} {gy+7:.0f}L{gx+68:.0f} {gy+18:.0f}','#fff',7)+'</g>'
    # ligament right behind the disc
    lc=mix('#fff0e2','#ff2347',hot)
    pl=f'M{P(R(17,-60))}L{P(R(16,46))}C{TL[0]-b-9:.1f} {TL[1]+6:.1f} {BL[0]-b-9:.1f} {BL[1]-2:.1f} 16 112L17 214'
    dash=f'stroke-dasharray="{8+9*k:.1f} {6+4*k:.1f}"'
    PL=ln(pl,'#ff2347',30,f'opacity="{.35*hot:.2f}"')+ln(pl,I,20-2*k)+ln(pl,lc,12-2*k)+ln(pl,mix('#c98f86','#ffffff',r),2.5,dash)
    # ligaments between the spinous processes
    isl=''
    for i,(xu,yu,xl,yl) in enumerate(((-278,58,-278,S+16),(-250,60,-250,S+10),(-222,58,-222,S+10),(-196,50,-196,S+7))):
        a=R(xu,yu);m=(a[0]+xl)/2-(5 if i==0 else 0),(a[1]+yl)/2;dd=f'M{P(a)}Q{P(m)} {xl} {yl}'
        w=17-5*k if i else 21-5*k
        isl+=ln(dd,'#ff2347',w+16,f'opacity="{.28*hot:.2f}"')+ln(dd,I,w+7)+ln(dd,lc,w)+ln(dd,mix('#c98f86','#ffffff',r),2.5,dash)
    # nerve
    n0=-28;nx=n0-47*ez((k-.35)/.6);u=lambda y:n0+(PY-y)*math.sin(th)*.45
    nv=f'M{u(-330):.1f} -330C{u(-80):.1f} -60 {nx:.1f} 0 {nx:.1f} 70C{nx:.1f} 138 {n0} 170 {n0} 360'
    nw=22-3*r
    NV=f'<defs><linearGradient id="ng" gradientUnits="userSpaceOnUse" x1="0" y1="-10" x2="0" y2="170"><stop offset="0" stop-color="#ff2347" stop-opacity="0"/><stop offset=".3" stop-color="#ff2347"/><stop offset=".7" stop-color="#ff2347"/><stop offset="1" stop-color="#ff2347" stop-opacity="0"/></linearGradient></defs>'
    NV+=ln(nv,I,nw+9)+ln(nv,'#ffc84a',nw)+ln(nv,'url(#ng)',nw,f'opacity="{min(1,r*(.55+.45*pu)):.2f}"')
    NV+=ln(nv,'#fff',6,f'stroke-dasharray="1 38" stroke-dashoffset="{-t*150:.1f}" opacity="{r:.2f}"')
    gl=f'<g opacity="{hot:.2f}"><circle cx="{nx-4:.0f}" cy="72" r="{70+8*pu:.0f}" fill="#ff2347" opacity=".2"/><circle cx="{nx-4:.0f}" cy="72" r="{46+6*pu:.0f}" fill="#ff2347" opacity=".25"/></g>'
    bs=r*(.95+.25*pu)
    bolt=f'<path transform="translate({nx-58:.0f},30) rotate(14) scale({bs:.3f})" d="M6 -34L-16 4H-2L-8 34L18 -8H3Z" fill="#ffc93c" stroke="{I}" stroke-width="5" stroke-linejoin="round"/>' if r>.02 else ''
    ar=ez((k-.15)/.4);ya=R(180,51)[1]
    ad=lambda y,s:f'<g transform="translate(184,{y:.1f}) scale(1,{s})">'+ln('M0 -50V-4M-15 -20L0 -3L15 -20','#fff',21)+ln('M0 -50V-4M-15 -20L0 -3L15 -20','#ff2347',11)+'</g>'
    A=f'<g opacity="{ar:.2f}">{ad(ya-4+3*pu*r,1)}{ad(108-3*pu*r,-1)}</g>'
    pin=lambda x,y,tx,ty,s,o:f'<g opacity="{o:.2f}">'+ln(f'M{x:.0f} {y:.0f}L{tx:.0f} {ty:.0f}',I,5)+f'<circle cx="{x:.0f}" cy="{y:.0f}" r="22" fill="{I}" stroke="#fff" stroke-width="5"/><text x="{x:.0f}" y="{y+10:.0f}" text-anchor="middle" font-family="Fira Sans" font-weight="800" font-size="28" fill="#fff">{s}</text></g>'
    c1=R(-278,58)
    pins=pin(118,162,134,94,'A',ar)+pin(nx+88,236,nx+12,132,'B',r)+pin(-322,c1[1]+50,-288,c1[1]+50,'C',r)
    return G.DEF+up+lo+isl+gl+disc+PL+NV+bolt+A+pins,ar,r
CSS=ig.CSS+'''.top{display:grid;grid-template-columns:300px 1fr;gap:32px;align-items:center}.top .pic{background:#fff;height:300px;align-items:flex-end}.top li{font-size:44px;white-space:nowrap;padding-left:42px}.top li:before{top:15px}.top ul{gap:18px}
.zm{background:#fff;border:7px solid #3d0a18;border-radius:44px;height:560px;position:relative;overflow:hidden}.zm svg{position:absolute;left:0;top:0;height:100%;width:650px;overflow:visible}.zm .k{position:absolute;right:26px;top:0;bottom:0;width:250px;display:flex;flex-direction:column;justify-content:center;gap:24px}.zm .k div{font-size:31px;font-weight:600;line-height:1.16}.zm .k b{display:block;width:50px;height:50px;border-radius:50%;background:#3d0a18;color:#fff;font:800 30px/50px "Fira Sans";text-align:center;margin-bottom:8px}'''
html=lambda:f'''<meta charset=utf-8><style>{CSS}</style><body style="background:{ig.PE};gap:30px"><div style="display:flex;gap:30px"><span class="n" style="flex:none">1</span><h2 style="font-size:74px">It could be your disc if it hurts more when you</h2></div><div class="top"><div class="pic">{ig.car("desk",0,290,"118 8 330 336")}</div>{ig.li(["Sit for long","Slouch or bend forward","Feel it shoot down your leg"])}</div><div class="zm"><svg viewBox="-352 -172 610 498" id="z"></svg><div class="k"><div><b>A</b>Front of the disc is squeezed</div><div><b>B</b>Disc bulges back and pinches the nerve</div><div><b>C</b>Ligaments at the back stretch and inflame</div></div></div>{ig.foot(4)}'''
def shoot(g,t,path):
    k=kt(t);pu=.5-.5*math.cos(2*math.pi*(t-2.0)/.68);s,a,r=scene(k,pu,t)
    g.evaluate('''([s,k,a,r])=>{document.querySelector('#z').innerHTML=s;document.querySelectorAll('.top .pic *').forEach(e=>e.getAnimations().forEach(x=>{x.pause();x.currentTime=300+3000*k}));document.querySelectorAll('.ou').forEach(e=>e.style.opacity=r>.15?1:0);[a,r,r].forEach((v,i)=>document.querySelectorAll('.k div')[i].style.opacity=.22+.78*v)}''',[s,k,a,r])
    g.screenshot(path=path,type='jpeg',quality=95)
if __name__=='__main__':
    test=len(sys.argv)>1;D='/tmp/fx';os.makedirs(D,exist_ok=True)
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1350});g.set_content(html());g.wait_for_timeout(500)
        print(g.evaluate('[document.documentElement.scrollHeight,document.querySelector("footer").getBoundingClientRect().bottom]'))
        if test:
            from PIL import Image
            o=Image.new('RGB',(1960,820),'#888')
            for i,t in enumerate((0,1.6,3.02)): shoot(g,t,'/tmp/f.jpg');o.paste(Image.open('/tmp/f.jpg').resize((646,808)),(i*655,0))
            o.save('ig/sheet.png')
        else:
            for i in range(int(T*FPS)): shoot(g,i/FPS,f'{D}/{i:03d}.jpg')
