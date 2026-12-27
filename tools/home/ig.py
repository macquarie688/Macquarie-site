import re,sys,math as M
from playwright.sync_api import sync_playwright
import inside as N
import seg3 as SG
R='/home/claude/macquarie-site/'
from importlib.machinery import SourceFileLoader
def logo():
    s=open(R+'m/en.json').read();m=re.search(r'<svg role=\\"img\\" aria-label=\\"Macquarie Chiropractic.*?</svg>',s)
    return m[0].replace('\\"','"').replace('\\n','')
import base64
LG='<div style="display:flex;align-items:center;gap:12px"><img alt="" style="width:44px;height:56px;object-fit:contain" src="data:image/webp;base64,'+base64.b64encode(open(R+'p/29fc49cbf922b8d236b2250fff06037f.webp','rb').read()).decode()+'">'+logo()+'</div>'
INK,W,RED,Y,MINT,PE='#3d0a18','#571024','#a81e3a','#ffc93c','#dff0ea','#fdeee9'
def seg(ang=0,disc='#e58a90',fac='#8fd0ea',discg='',facg=''):
    b=N.vc(132,92)
    pil=lambda y:f'<path d="M-52 {y-46}L52 {y-78}Q62 {y-76} 60 {y-62}L52 {y+38}Q50 {y+50} 40 {y+54}L-44 {y+82}Q-56 {y+82} -56 {y+70}L-60 {y-30}Q-60 {y-42} -52 {y-46}Z" fill="url(#bg1)" {N.OB}/>'
    up=pil(-86)+N.G('translate(152,-108)',b)+f'<path d="M-62 -92C-96 -104 -124 -84 -146 -66C-156 -50 -142 -34 -124 -38C-100 -46 -84 -50 -60 -50Z" fill="url(#bg1)" {N.OB}/>'
    lo=pil(72)+N.G('translate(152,52)',b)+f'<path d="M-62 66C-96 54 -124 74 -146 92C-156 108 -142 124 -124 120C-100 112 -84 108 -60 108Z" fill="url(#bg1)" {N.OB}/>'
    return N.NB.split('<rect')[0]+f'<g transform="translate(308,206)">{discg}<rect x="84" y="-60" width="134" height="68" rx="20" fill="{disc}" stroke="#8f4a54" stroke-width="5"/><ellipse cx="151" cy="-26" rx="34" ry="15" fill="#bfe3f2" stroke="#4f9fc4" stroke-width="4"/>{lo}<g transform="translate(-8,-9) rotate(-17)"><rect x="-58" y="-9" width="116" height="18" rx="9" fill="{fac}" stroke="{INK}" stroke-width="4"/></g>{up}{facg}</g>'
import json
FC=json.load(open(R+'tools/home/faces/faces.json'))
def car(n,t,w,vb='0 0 600 400',st=''):
    s=open(R+'a/'+n+'.svg').read()
    for q in 'dy':
        f=FC[q];s=s.replace(f'<use href="#mcf-{q}-smile"/>',f'<use href="#mcf-{q}-smile"/><image class="ou" x="{f["x"]}" y="{f["y"]}" width="{f["w"]}" height="{f["h"]}" href="data:image/webp;base64,{f["img"]["ouch"]}"/>')
    s=re.sub(r'<use href="#mcf-.-blink"/>','',s);s=re.sub(r'viewBox="[^"]*"',f'viewBox="{vb}" style="width:{w}px;display:block;{st}"',s,1);return f'<div data-t="{t}">{s}</div>'
def foot(i,dark=False):
    dots=''.join(f'<i style="width:{34 if k==i else 14}px;height:14px;border-radius:9px;background:{(Y if dark else RED) if k==i else ("#8d4a5c" if dark else "#d9b9c0")}"></i>' for k in range(11))
    lg=f'<div style="background:#fff;border-radius:16px;padding:10px 18px;zoom:1.35">{LG}</div>' 
    return f'<footer>{lg}<div style="display:flex;gap:10px">{dots}</div></footer>'
def ext():
    """leaning back: facet joint jams and swells, back edge of the disc is squeezed, gel moves to the front"""
    import joints as J
    lo=J.LO;up=f'<g transform="translate(0,12) rotate(-12 156 -28)">{J.UP}</g>'
    d='M80 -34Q150 -44 220 -64Q246 -30 232 6H86Q50 4 54 -15Q58 -34 80 -34Z'
    disc=f'<defs><clipPath id="dc"><path d="{d}"/></clipPath><linearGradient id="dg"><stop offset="0" stop-color="#ff2347"/><stop offset=".42" stop-color="#e58a90"/></linearGradient></defs><path d="{d}" fill="url(#dg)" stroke="{INK}" stroke-width="5"/><ellipse cx="188" cy="-26" rx="29" ry="19" fill="#bfe3f2" stroke="#4f9fc4" stroke-width="4" transform="rotate(-8 188 -26)"/>'
    ray=lambda cx,cy,r,q,A:''.join(f'<path d="M{cx+r*M.cos(M.radians(a)):.0f} {cy+r*M.sin(M.radians(a)):.0f}L{cx+q*M.cos(M.radians(a)):.0f} {cy+q*M.sin(M.radians(a)):.0f}" stroke="#ff2347" stroke-width="9" stroke-linecap="round"/>' for a in A)
    sw=f'<g transform="rotate(-17)"><ellipse rx="86" ry="44" fill="#ff2347" opacity=".25"/><ellipse rx="74" ry="28" fill="#ff5a70" stroke="{INK}" stroke-width="5"/><path d="M-52 4Q0 -8 52 4" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/><path d="M-50 -14Q-20 -20 0 -19" fill="none" stroke="#ffc2ca" stroke-width="6" stroke-linecap="round"/></g>'+ray(0,0,92,116,(150,172,194))
    ar=lambda y,k:f'<g transform="translate(76,{y}) scale(1,{k})"><path d="M0 -44V-4M-15 -20L0 -3L15 -20" fill="none" stroke="#fff" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/><path d="M0 -44V-4M-15 -20L0 -3L15 -20" fill="none" stroke="#ff2347" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/></g>'
    pin=lambda x,y,t:f'<circle cx="{x}" cy="{y}" r="25" fill="{INK}" stroke="#fff" stroke-width="6"/><text x="{x}" y="{y+11}" text-anchor="middle" font-family="Fira Sans" font-weight="800" font-size="32" fill="#fff">{t}</text>'
    return J.DEF+f'<g transform="translate(200,205)">{disc}{lo}{up}{sw}{ar(-40,1)}{ar(12,-1)}{pin(-138,8,"A")}{pin(268,-26,"B")}<path d="M242 -26Q180 18 104 -12" fill="none" stroke="{INK}" stroke-width="5"/><circle cx="102" cy="-14" r="8" fill="{INK}"/></g>'
def flex():
    """slouching: front of the disc squeezed, disc and gel pushed back, ligament behind it stretched, nerve pinched"""
    import joints as J
    sp=lambda d:J.B(d)
    U0='M-62 -92C-96 -104 -124 -84 -146 -66C-156 -50 -142 -34 -124 -38C-100 -46 -84 -50 -60 -50Z';L0='M-62 66C-96 54 -124 74 -146 92C-156 108 -142 124 -124 120C-100 112 -84 108 -60 108Z'
    ped=lambda y:J.B(f'M-10 {y-18}Q80 {y-10} 170 {y-24}V{y+20}Q80 {y+10} -10 {y+22}Z')
    T='translate(0,12) rotate(14 216 -28)'
    pU=f'<g transform="{T}">{ped(-116)}<g transform="translate(-44,0)">{sp(U0)}{J._pil(-86)}</g></g>';pL=ped(44)+f'<g transform="translate(-44,0)">{sp(L0)}{J._pil(72)}</g>'
    bU=f'<g transform="{T}">{J._vb(216,-108)}</g>';bL=J._vb(216,52)
    d='M156 -62L290 -31Q308 -12 288 6H148Q90 6 94 -30Q100 -62 156 -62Z'
    disc=f'<defs><linearGradient id="fg"><stop offset=".45" stop-color="#e58a90"/><stop offset="1" stop-color="#ff2347"/></linearGradient></defs><path d="{d}" fill="url(#fg)" stroke="{INK}" stroke-width="5"/><ellipse cx="140" cy="-29" rx="33" ry="21" fill="#bfe3f2" stroke="#4f9fc4" stroke-width="4"/>'
    aw=lambda D,w:f'<path d="{D}" fill="none" stroke="#fff" stroke-width="{w+10}" stroke-linecap="round" stroke-linejoin="round"/><path d="{D}" fill="none" stroke="#ff2347" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    push='<path d="M222 -22H182M196 -35L181 -22L196 -9" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
    st=lambda D,c,w,x='':f'<path d="{D}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {x}/>'
    lig='M168 -146L147 -78C120 -70 84 -60 84 -28C84 2 116 10 137 22V104';mid='M126 -68C100 -58 84 -48 84 -28C84 -8 98 4 118 12'
    PL=st(lig,INK,24)+st(lig,'#ff8f9c',15)+st(mid,'#ff2347',15)+st(lig,'#fff',3,'stroke-dasharray="16 9" opacity=".9"')
    nv='M122 -300L120 -210C116 -150 104 -110 78 -76C58 -50 56 -8 76 20C98 52 104 90 104 270';nm='M74 -70C58 -48 57 -8 74 17'
    NV=st(nv,INK,33)+st(nv,'#ffc84a',23)+st(nm,'#ff2347',23)+st(nm,'#fff',5,'stroke-dasharray="2 13"')
    glow='<circle cx="60" cy="-28" r="72" fill="#ff2347" opacity=".16"/><circle cx="60" cy="-28" r="50" fill="#ff2347" opacity=".22"/>'
    bolt=f'<path transform="translate(14,-22) rotate(14) scale(.95)" d="M6 -34L-16 4H-2L-8 34L18 -8H3Z" fill="#ffc93c" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
    pin=lambda x,y,t:f'<circle cx="{x}" cy="{y}" r="25" fill="{INK}" stroke="#fff" stroke-width="6"/><text x="{x}" y="{y+11}" text-anchor="middle" font-family="Fira Sans" font-weight="800" font-size="32" fill="#fff">{t}</text>'
    ld=lambda D,x,y:st(D,INK,5)+f'<circle cx="{x}" cy="{y}" r="8" fill="{INK}"/>'
    return J.DEF+f'<g transform="translate(198,214)">{pU}{pL}{glow}{disc}{push}{bL}{bU}{PL}{NV}{bolt}{aw("M286 -92V-46M270 -62L286 -45L302 -62",10)}{aw("M286 62V20M270 36L286 19L302 36",10)}{pin(336,-14,"A")}{ld("M48 118L64 34",66,24)}{pin(46,126,"B")}{ld("M196 -176L166 -140",165,-138)}{pin(204,-184,"C")}</g>'
li=lambda xs:'<ul>'+''.join(f'<li><b>{k}</b></li>' for k in xs)+'</ul>'
ring=lambda x,y,rx,ry:f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="#ff2347" stroke-width="7"/>'
S=[
(W,1,f'<h1 style="color:#fff">Disc or<br>facet joint?</h1><p class="big" style="color:{Y}">How to tell which one hurts</p><div class="pic" style="background:{PE};height:600px">{car("desk",3300,1000,"20 20 560 350")}</div>'),
(MINT,0,f'<h2>Every level of your spine has 3 joints</h2><div class="vw"><div><u>From the side</u><svg viewBox="-238 -150 456 460">{SG.side()}</svg><em style="left:22px">Back</em><em style="right:22px">Front</em></div><div><u>From above</u><svg viewBox="-238 -232 476 470">{SG.top()}</svg><em style="top:84px;bottom:auto;left:22px">Front</em><em style="left:22px">Back</em></div></div><div class="two"><div style="border-color:#e58a90"><b><i>1</i>Disc</b>One at the front. Your cushion.</div><div style="border-color:#46b9e6"><b><i>2</i><i>3</i>Facet joints</b>Two at the back. Your hinges.</div></div>'),
(PE,0,f'<div style="display:flex;gap:30px"><h2 style="font-size:74px">It could be your disc if it hurts more when you</h2></div>{li(["Sit for long","Slouch or bend forward","Feel it shoot down your leg"])}<div class="pic ex"><div class="l">{car("desk",3300,350,"128 20 275 338")}</div><div class="z" style="background:#fff3ef"><svg viewBox="0 0 572 384" style="width:576px;display:block;overflow:visible">{flex()}</svg></div></div><div class="lg l3"><span><b>A</b>Front of the disc is squeezed</span><span><b>B</b>Disc pushes back and pinches the nerve</span><span><b>C</b>Ligament behind it stretches and inflames</span></div>'),
(MINT,0,f'<div style="display:flex;gap:30px"><h2 style="font-size:74px">It could be your facet joints if it hurts more when you</h2></div>{li(["Lean back","Twist or turn","Stand for long"])}<div class="pic ex"><div class="l">{car("stretch-b",1900,350,"85 2 320 392")}<i></i></div><div class="z"><svg viewBox="10 0 530 372" style="width:560px;display:block">{ext()}</svg></div></div><div class="lg"><span><b>A</b>Facet joint jams and inflames</span><span><b>B</b>Back of the disc is squeezed</span></div>'),
("#fff3cf",0,f'<style>.rows{{gap:28px!important}}.rows div{{padding:30px 36px!important;font-size:48px!important}}.rows b{{font-size:42px!important;margin-bottom:4px}}.sm{{font-size:35px!important}}</style><h2>Facet joint or disc joint?</h2><p style="font-size:52px;font-weight:600;line-height:1.28">We have the solution for your needs!</p><div class="rows"><div><b>Stiff facet joint</b>Hands-on adjustment</div><div><b>Disc under pressure</b>Hill DT and Leander tables</div><div><b>Muscles and nerves</b>BTL Super Inductive and shockwave</div></div><p style="font-size:78px;font-weight:800;letter-spacing:-.02em;line-height:1.08;color:#a81e3a;text-align:center;margin:auto 0;white-space:nowrap">Better Spine, Better Life.</p>')]
CSS='''.ex{background:#fff;height:440px;flex:none;justify-content:stretch!important}.ex .l{width:350px;height:100%;position:relative;overflow:hidden;display:flex;justify-content:center;align-items:flex-end}.ex .l i{position:absolute;left:127px;top:205px;width:86px;height:86px;border-radius:50%;background:radial-gradient(#ff2347cc,#ff234766 55%,#ff234700 72%)}.ex .z{flex:1;height:100%;background:#ffe9e4;border-left:7px solid #3d0a18;display:grid;place-items:center}.lg{display:grid;grid-template-columns:1fr 1fr;gap:20px}.lg span{display:flex;gap:16px;align-items:center;font-size:35px;font-weight:600;line-height:1.15}.l3{grid-template-columns:1fr;gap:11px}.lg b{flex:none;width:54px;height:54px;border-radius:50%;background:#3d0a18;color:#fff;text-align:center;line-height:54px;font-size:32px}
*{box-sizing:border-box;margin:0}body{width:1080px;height:1350px;font-family:"Fira Sans";color:#3d0a18;padding:76px 72px 56px;display:flex;flex-direction:column;gap:34px}
h1,h2{font-family:"Bricolage Grotesque","Fira Sans";font-weight:800;letter-spacing:-.025em;line-height:1.02}h1{font-size:150px}h2{font-size:80px;line-height:1.06;text-wrap:balance}p{font-size:42px;line-height:1.35}.big{font-size:54px;font-weight:600;line-height:1.2}
.pic{border-radius:44px;display:flex;justify-content:center;align-items:center;overflow:hidden;border:7px solid #3d0a18}
.two{display:grid;grid-template-columns:1fr 1fr;gap:24px}.two div{background:#fff;border-radius:28px;border-left:18px solid;padding:26px 28px;font-size:36px;line-height:1.3}.two b{display:block;font-size:50px}
.n{width:104px;height:104px;border-radius:60px;background:#a81e3a;color:#fff;font:800 64px/104px "Fira Sans";text-align:center}
ul{padding:0;list-style:none;display:grid;gap:12px}li{font-size:48px;padding-left:46px;position:relative}li b{font-weight:600}li:before{content:"";position:absolute;left:0;top:18px;width:24px;height:24px;border-radius:20px;background:#a81e3a}
.rows{display:grid;gap:20px}.rows div{background:#fff;border:6px solid #3d0a18;border-radius:28px;padding:18px 30px;font-size:40px}.rows b{display:block;font-size:36px;color:#a81e3a}.sm{font-size:32px}
.pr{display:flex;align-items:center;gap:30px;color:#fff}.pr b{font:800 210px/.85 "Fira Sans";color:#ffc93c}.pr span{font-size:54px;font-weight:600;line-height:1.2}.pr s{opacity:.75;font-weight:400}
.btn{background:#ffc93c;border-radius:80px;padding:26px;text-align:center;font-weight:700;font-size:46px}
footer{margin-top:auto;display:flex;justify-content:space-between;align-items:center}'''
if __name__=='__main__':
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1350})
        for i,(c,d,h) in enumerate(S):
            g.set_content(f'<meta charset=utf-8><style>{CSS}{SG.CSS}</style><body style="background:{c}">{h}{foot((0,1,4,5,10)[i],d)}');g.wait_for_timeout(300)
            g.evaluate("document.querySelectorAll('[data-t]').forEach(e=>e.getAnimations({subtree:true}).forEach(a=>{a.pause();a.currentTime=+e.dataset.t}))");g.wait_for_timeout(150)
            print(i+1,g.evaluate('[document.documentElement.scrollHeight,document.documentElement.scrollWidth,document.querySelector("footer").getBoundingClientRect().bottom]'))
            g.screenshot(path=f'ig/slide-{i+1}.png')
    from PIL import Image
    o=Image.new('RGB',(1650,1380),'#888')
    for i in range(5): o.paste(Image.open(f'ig/slide-{i+1}.png').convert('RGB').resize((540,675)),(i%3*550,i//3*690))
    o.save('ig/sheet.png')
