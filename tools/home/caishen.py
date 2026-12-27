"""God of Fortune greeting: Dr Disney and Dr Ayden. python3 caishen.py [test]"""
import json,math,sys,os,shutil,subprocess,random
import ig
I='#3d0a18';RD,RD2,GO,GO2,BL,BL2='#d7203a','#a3122c','#ffcf4a','#d8961c','#1f6fa8','#8fd0ea';SK='#fde0cd'
O=f'stroke="{I}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"';o3=f'stroke="{I}" stroke-width="3" stroke-linejoin="round"'
P=lambda d,f,x=O:f'<path d="{d}" fill="{f}" {x}/>'
L=lambda d,c,w,x='':f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {x}/>'
G=lambda t,x:f'<g transform="{t}">{x}</g>'
mir=lambda x:x+G('scale(-1,1)',x)
import copy,smile
FC=copy.deepcopy(ig.FC);FC['d']['img']['smile']=smile.grin(FC['d']['img']['smile'],15,9)[0]
ZF="'ZCOOL XiaoWei','Ma Shan Zheng','Noto Serif CJK SC',serif"
def swirl(x,y,s=1,c=GO,r=0): return G(f'translate({x},{y}) rotate({r}) scale({s})',L('M-16 6C-20 -8 -2 -12 -2 -1C-2 5 -10 5 -9 0M-2 0C2 -14 18 -10 16 2C15 9 7 8 8 2M-16 6Q0 13 16 2',c,3.4))
DEF=f'''<defs><linearGradient id="gg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe9a0"/><stop offset=".55" stop-color="{GO}"/><stop offset="1" stop-color="#e2a026"/></linearGradient><radialGradient id="jw" cx=".35" cy=".3"><stop offset="0" stop-color="#ff9a9a"/><stop offset=".4" stop-color="#e3223a"/><stop offset="1" stop-color="#9c0f24"/></radialGradient><radialGradient id="pl" cx=".35" cy=".3"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#d9cfc6"/></radialGradient>
<clipPath id="rb"><path d="M-60 6Q-78 14 -84 46L-112 246Q0 270 112 246L84 46Q78 14 60 6Q0 -14 -60 6Z"/></clipPath><radialGradient id="bg" cx=".5" cy=".5" r=".75"><stop offset="0" stop-color="#d9263f"/><stop offset=".6" stop-color="#a81229"/><stop offset="1" stop-color="#6d0a1c"/></radialGradient></defs>'''
def robe():
    boots=mir(P('M14 244H62Q66 262 74 270Q80 284 66 284H18Q10 284 12 268Z','#221c20')+P('M10 276H76V284Q76 288 70 288H16Q10 288 10 282Z','#fff'))
    b=boots+P('M-60 6Q-78 14 -84 46L-112 246Q0 270 112 246L84 46Q78 14 60 6Q0 -14 -60 6Z',RD)
    wave=''.join(f'<path d="M{x} 262V{230+(i%2)*6}A17 17 0 0 1 {x+34} {230+(i%2)*6}V262Z" fill="{BL if i%2 else GO}" stroke="#fff" stroke-width="2.500"/><path d="M{x+8} 262V{234+(i%2)*6}A9 9 0 0 1 {x+26} {234+(i%2)*6}V262Z" fill="{BL2 if i%2 else "#fff1bd"}"/>' for i,x in enumerate(range(-122,120,17)))
    ins=f'<path d="M-120 212Q0 236 120 212V222Q0 246 -120 222Z" fill="url(#gg)"/>'+wave+''.join(swirl(x,y,1.05,GO,r) for x,y,r in((-66,176,-8),(66,176,8),(-88,206,0),(88,206,0),(-44,206,10),(44,206,-10)))
    b+=f'<g clip-path="url(#rb)">{ins}<path d="M84 46L112 250" stroke="{RD2}" stroke-width="26" opacity=".5"/></g>'+L('M-60 6Q-78 14 -84 46L-112 246Q0 270 112 246L84 46Q78 14 60 6',I,5)
    b+=f'<circle cx="0" cy="184" r="31" fill="url(#gg)" {O}/><circle cx="0" cy="184" r="24" fill="{RD}" stroke="{GO2}" stroke-width="2.500"/><text x="0" y="197" text-anchor="middle" font-family="{ZF}" font-size="36" font-weight="700" fill="{GO}">福</text>'
    b+=P('M-99 138Q0 162 99 138L101 154Q0 178 -101 154Z','url(#gg)')+''.join(f'<rect x="{x-9}" y="{149-abs(x)*.12-1:.0f}" width="18" height="13" rx="4" fill="{"#e9fff4" if i%2 else BL2}" {o3} transform="rotate({-x*.09:.1f} {x} 152)"/>' for i,x in enumerate((-78,-52,-27,27,52,78)))
    return b
def collar():
    lobe='M0 -8Q-46 -10 -62 6Q-92 8 -94 34Q-90 58 -62 58Q-54 82 -28 78Q-14 94 0 94Q14 94 28 78Q54 82 62 58Q90 58 94 34Q92 8 62 6Q46 -10 0 -8Z'
    return P(lobe,BL)+G('translate(0,4) scale(.88)',P(lobe,RD,f'stroke="{GO}" stroke-width="5" stroke-linejoin="round"'))+swirl(-55,30,1.15,GO,-14)+swirl(55,30,1.15,GO,14)+P('M-34 -10Q0 24 34 -10L42 0Q0 42 -42 0Z','#fff')+P('M-30 -8Q0 16 30 -8L35 -1Q0 28 -35 -1Z',BL,o3)
def arms(dy,op):
    one=P('M66 14Q104 18 122 74Q130 116 112 146Q92 164 66 156Q36 146 24 128L18 88Q52 92 70 74Z',RD)+P('M18 88L36 90Q34 124 52 150L40 142Q30 136 24 128Q16 108 18 88Z','url(#gg)')+P('M36 90L50 88Q48 124 70 157L52 150Q34 124 36 90Z',BL,o3)+swirl(90,116,1.1,GO,30)
    hand=G('translate(0,104)',P('M-24 -4Q-26 -22 -8 -24H10Q26 -22 25 -4Q26 18 8 21H-8Q-26 18 -24 -4Z',SK)+L('M-4 -23Q-8 -8 -3 4M5 -23Q3 -8 6 4M14 -21Q13 -8 15 2','#c98f7a',3)+P('M-24 -2Q-12 -14 6 -6Q16 0 10 9Q-4 12 -10 20Q-24 14 -24 -2Z','#ffd3bc',o3))
    return G(f'translate(0,{dy:.1f})',mir(one)+hand)
def hat(cx,w,fl):
    """w: half width; fl: wing flap in degrees"""
    wing=P('M50 -136Q96 -150 134 -146Q160 -152 166 -166Q178 -146 160 -132Q110 -122 52 -118Z','url(#gg)')+P('M62 -133Q100 -143 134 -139Q150 -141 156 -147Q158 -139 150 -135Q108 -127 64 -124Z',BL,o3)+swirl(108,-134,.62,GO)+f'<circle cx="164" cy="-170" r="8" fill="url(#jw)" {o3}/>'
    wg=G(f'rotate({fl:.2f} 50 -126)',wing)+G('scale(-1,1)',G(f'rotate({fl:.2f} 50 -126)',wing))
    back=P('M-46 -146Q-52 -196 -30 -206Q-14 -226 0 -222Q14 -226 30 -206Q52 -196 46 -146Z',RD)+P('M-34 -156Q-38 -188 -20 -196Q-8 -208 0 -206Q8 -208 20 -196Q38 -188 34 -156Z',BL,f'stroke="{GO}" stroke-width="5" stroke-linejoin="round"')+swirl(-15,-182,.8)+swirl(15,-182,.8)
    crown=P('M-60 -112Q-68 -156 -50 -166Q-34 -160 -24 -172Q-12 -164 0 -178Q12 -164 24 -172Q34 -160 50 -166Q68 -156 60 -112Q0 -136 -60 -112Z','url(#gg)')+P('M-52 -122Q-56 -148 -44 -155Q-30 -150 -22 -160Q-10 -153 0 -165Q10 -153 22 -160Q30 -150 44 -155Q56 -148 52 -122Q0 -140 -52 -122Z',RD,o3)+swirl(-35,-140,.85,GO,-6)+swirl(35,-140,.85,GO,6)
    band=P('M-63 -104Q0 -136 63 -104L62 -120Q0 -152 -62 -120Z','url(#gg)')+''.join(f'<circle cx="{x}" cy="{-129+abs(x)**2/235:.1f}" r="4.500" fill="{BL if i%2 else "#fff"}" stroke="{I}" stroke-width="2"/>' for i,x in enumerate((-52,-39,-26,26,39,52)))
    jew=f'<circle cx="0" cy="-141" r="19" fill="url(#gg)" {o3}/><circle cx="0" cy="-141" r="12.500" fill="url(#jw)" {o3}/><circle cx="0" cy="-228" r="12" fill="url(#jw)" {O}/>'
    pom=''.join(L(f'M{s*44} -164Q{s*54} -182 {s*62} -{186+fl*1.2:.1f}',GO2,3.5)+f'<circle cx="{s*63}" cy="-{188+fl*1.2:.1f}" r="10" fill="url(#jw)" {o3}/><circle cx="{s*70}" cy="-158" r="7" fill="url(#pl)" {o3}/>' for s in(-1,1))
    return G(f'translate({cx},0) scale({w/60:.3f},1)',wg+back+pom+crown+band+jew)
def tassel(cx,w,sw):
    one=G(f'rotate({sw:.2f} 66 -112)',L('M66 -112V-34',GO2,5)+f'<circle cx="66" cy="-72" r="7" fill="url(#pl)" {o3}/><circle cx="66" cy="-34" r="7" fill="#46b98a" {o3}/>'+P('M59 -28H73L77 20Q66 26 55 20Z',RD,o3)+L('M62 -20V16M66 -20V18M70 -20V16',RD2,2))
    return G(f'translate({cx},0) scale({w/60:.3f},1)',one+G('scale(-1,1)',G(f'rotate({-sw:.2f} 66 -112)',one.replace(f'rotate({sw:.2f} 66 -112)','rotate(0)'))))
def head(k,cx,w,fl,sw,blink):
    f=FC[k];im=lambda e:f'<image x="{f["x"]}" y="{f["y"]}" width="{f["w"]}" height="{f["h"]}" href="data:image/webp;base64,{f["img"][e]}"/>'
    return tassel(cx,w,sw)+im('smile')+(im('blink') if blink else '')+hat(cx,w,fl)
ez=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
def person(k,X,Y,s,t,ph):
    cx,w=((5,60),(8,66))[k=='y'];T=4;u=(t+ph)%T
    bow=ez((u-2.2)/.35)*(1-ez((u-2.95)/.4))                                   # one deep bow
    bob=math.sin(2*math.pi*u/.5)*(1-bow)*(ez(u/.2)*(1-ez((u-1.9)/.25)))          # quick greeting shakes
    sway=2.2*math.sin(2*math.pi*u/2)*(1-bow)
    vb=math.sin(2*math.pi*u/.5+1)*(1-bow)*5+(-9*math.sin(2*math.pi*(u-2.95)/.5)*math.exp(-(u-2.95)*2.2) if u>2.95 else 0)-6*bow
    H=G(f'translate(0,{38*bow+1.5*bob:.2f}) rotate({-sway*.6+(5 if k=="d" else -5)*bow:.2f}) scale(1,{1-.05*bow:.3f})',head(k,cx,w,vb,sway*2.2,1.95<u<2.07 or 3.5<u<3.62))
    body=f'<ellipse cx="0" cy="288" rx="118" ry="12" fill="#4a0512" opacity=".45"/>'+G(f'rotate({sway:.2f} 0 286)',robe()+G(f'translate(0,{10*bow:.2f})',collar())+H+arms(-9*bob+36*bow-4,0))
    return G(f'translate({X},{Y}) scale({s})',body)
def coin(r,a):
    c=max(.12,abs(math.cos(a)));return G(f'scale({c:.3f},1)',f'<circle r="{r}" fill="url(#gg)" stroke="#8a4d0c" stroke-width="4"/><circle r="{r*.74:.1f}" fill="none" stroke="{GO2}" stroke-width="3"/><rect x="{-r*.27:.1f}" y="{-r*.27:.1f}" width="{r*.54:.1f}" height="{r*.54:.1f}" fill="#8a1226" stroke="#8a4d0c" stroke-width="3"/>')
def ingot(s): return G(f'scale({s})',P('M-46 -16Q-30 2 0 2Q30 2 46 -16Q44 26 22 28H-22Q-44 26 -46 -16Z','url(#gg)','stroke="#8a4d0c" stroke-width="4" stroke-linejoin="round"')+f'<ellipse cx="0" cy="-3" rx="21" ry="15" fill="#ffe9a0" stroke="#8a4d0c" stroke-width="4"/>'+L('M-28 14Q-10 20 6 20','#fff3c4',4))
random.seed(8);RAIN=[(random.uniform(20,1060),random.random(),random.choice((1,1,2)),random.uniform(15,30),random.random(),random.random()<.3) for _ in range(44)]
def rain(t,front):
    r=''
    for i,(x,p,n,sz,a,ing) in enumerate(RAIN):
        if (i%6==0)!=front: continue
        y=-60+1470*((t/4*n+p)%1);xx=x if not front else (x%150 if i%12 else 1080-x%150)
        r+=G(f'translate({xx+12*math.sin(2*math.pi*(t/4*n+a)):.1f},{y:.1f}) rotate({30*math.sin(2*math.pi*(t/4+a)):.1f})',ingot(sz/34) if ing else coin(sz,2*math.pi*(t/4*2*n+a)))
    return r
def lantern(x,y,s,t,ph):
    ribs=''.join(f'<ellipse rx="{r}" ry="52" fill="none" stroke="{GO2}" stroke-width="3"/>' for r in(20,44))
    return G(f'translate({x},{y}) rotate({5*math.sin(2*math.pi*(t/4+ph)):.2f}) scale({s})',L('M0 -200V40',GO,4)+G('translate(0,96)',f'<ellipse rx="66" ry="52" fill="#f0283f" stroke="{I}" stroke-width="5"/>{ribs}<rect x="-28" y="-62" width="56" height="16" rx="5" fill="url(#gg)" {o3}/><rect x="-28" y="46" width="56" height="16" rx="5" fill="url(#gg)" {o3}/>'+L('M-14 64V104M0 64V114M14 64V104',GO,5)+f'<text y="16" text-anchor="middle" font-family="{ZF}" font-size="46" font-weight="700" fill="{GO}">春</text>'))
def scene(t):
    rays=''.join(f'<path d="M540 660L{540+1300*math.cos(math.radians(a)):.0f} {660+1300*math.sin(math.radians(a)):.0f}L{540+1300*math.cos(math.radians(a+7.5)):.0f} {660+1300*math.sin(math.radians(a+7.5)):.0f}Z"/>' for a in range(0,360,15))
    cl=lambda y,c,o:''.join(f'<circle cx="{x}" cy="{y+(i%2)*14}" r="86" fill="{c}" stroke="{o}" stroke-width="6"/><circle cx="{x}" cy="{y+(i%2)*14}" r="58" fill="none" stroke="{o}" stroke-width="5"/><circle cx="{x}" cy="{y+(i%2)*14}" r="30" fill="none" stroke="{o}" stroke-width="5"/>' for i,x in enumerate(range(-10,1120,110)))
    ti=1+.025*math.sin(2*math.pi*t/2)
    lg=f'<foreignObject x="0" y="1222" width="1080" height="128"><div xmlns="http://www.w3.org/1999/xhtml" style="display:flex;justify-content:center"><div style="background:#fff;border-radius:16px;padding:10px 18px;zoom:1.3">{ig.LG}</div></div></foreignObject>'
    return DEF+f'<rect width="1080" height="1350" fill="url(#bg)"/><g fill="{GO}" opacity=".13" transform="rotate({15*t/4:.2f} 540 660)">{rays}</g>'+rain(t,False)+lantern(92,-10,1,t,0)+lantern(988,-10,1,t,.5)+G(f'translate(540,176) scale({ti:.4f})',f'<text text-anchor="middle" font-family="{ZF}" font-size="172" font-weight="900" fill="url(#gg)" stroke="{I}" stroke-width="16" paint-order="stroke" stroke-linejoin="round">恭喜发财</text>')+f'<text x="540" y="262" text-anchor="middle" font-family="Fira Sans" font-size="54" font-weight="800" fill="#fff">Happy Chinese New Year!</text>'+cl(1160,RD2,GO2)+person('d',268,722,1.42,t,0)+person('y',802,722,1.42,t,3.75)+cl(1236,'#8c0f26',GO2)+rain(t,True)+f'<text x="540" y="1200" text-anchor="middle" font-family="{ZF}" font-size="66" font-weight="900" fill="#fff" stroke="{I}" stroke-width="14" paint-order="stroke" stroke-linejoin="round">祝您“脊”祥如意</text>'+lg
if __name__=='__main__':
    from playwright.sync_api import sync_playwright
    test=len(sys.argv)>1;D='/tmp/cs';shutil.rmtree(D,ignore_errors=True);os.makedirs(D)
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1350});g.set_content('<meta charset=utf-8><style>body{margin:0}svg{display:block}</style><svg id=z width=1080 height=1350 viewBox="0 0 1080 1350"></svg>')
        for i,t in enumerate((.12,2.7) if test else [k/30 for k in range(120)]):
            g.evaluate("s=>document.querySelector('#z').innerHTML=s",scene(t));g.wait_for_timeout(300 if i==0 else 0);g.screenshot(path=f'{D}/{i:03d}.jpg',type='jpeg',quality=96)
