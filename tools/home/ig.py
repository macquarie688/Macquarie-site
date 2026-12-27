import re,sys
from playwright.sync_api import sync_playwright
import inside as N
R='/home/claude/macquarie-site/'
from importlib.machinery import SourceFileLoader
def logo():
    s=open(R+'m/en.json').read();m=re.search(r'<svg role=\\"img\\" aria-label=\\"Macquarie Chiropractic.*?</svg>',s)
    return m[0].replace('\\"','"').replace('\\n','')
LG=logo()
INK,W,RED,Y,MINT,PE='#3d0a18','#571024','#a81e3a','#ffc93c','#dff0ea','#fdeee9'
def seg(ang=0,disc='#e58a90',fac='#8fd0ea',discg='',facg=''):
    b=N.vc(132,92)
    pil=lambda y:f'<path d="M-52 {y-46}L52 {y-78}Q62 {y-76} 60 {y-62}L52 {y+38}Q50 {y+50} 40 {y+54}L-44 {y+82}Q-56 {y+82} -56 {y+70}L-60 {y-30}Q-60 {y-42} -52 {y-46}Z" fill="url(#bg1)" {N.OB}/>'
    up=pil(-86)+N.G('translate(152,-108)',b)+f'<path d="M-62 -92C-96 -104 -124 -84 -146 -66C-156 -50 -142 -34 -124 -38C-100 -46 -84 -50 -60 -50Z" fill="url(#bg1)" {N.OB}/>'
    lo=pil(72)+N.G('translate(152,52)',b)+f'<path d="M-62 66C-96 54 -124 74 -146 92C-156 108 -142 124 -124 120C-100 112 -84 108 -60 108Z" fill="url(#bg1)" {N.OB}/>'
    return N.NB.split('<rect')[0]+f'<g transform="translate(308,206)">{discg}<rect x="84" y="-60" width="134" height="68" rx="20" fill="{disc}" stroke="#8f4a54" stroke-width="5"/><ellipse cx="151" cy="-26" rx="34" ry="15" fill="#bfe3f2" stroke="#4f9fc4" stroke-width="4"/>{lo}<g transform="translate(-8,-9) rotate(-17)"><rect x="-58" y="-9" width="116" height="18" rx="9" fill="{fac}" stroke="{INK}" stroke-width="4"/></g>{up}{facg}</g>'
def car(n,t,w,vb='0 0 600 400',st=''):
    s=open(R+'a/'+n+'.svg').read();s=re.sub(r'viewBox="[^"]*"',f'viewBox="{vb}" style="width:{w}px;display:block;{st}"',s,1);return f'<div data-t="{t}">{s}</div>'
def foot(i,dark=False):
    dots=''.join(f'<i style="width:{34 if k==i else 14}px;height:14px;border-radius:9px;background:{(Y if dark else RED) if k==i else ("#8d4a5c" if dark else "#d9b9c0")}"></i>' for k in range(6))
    lg=f'<div style="background:#fff;border-radius:16px;padding:14px 20px;zoom:1.35">{LG}</div>' 
    return f'<footer>{lg}<div style="display:flex;gap:10px">{dots}</div></footer>'
li=lambda xs:'<ul>'+''.join(f'<li><b>{k}</b></li>' for k in xs)+'</ul>'
ring=lambda x,y,rx,ry:f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="#ff2347" stroke-width="7"/>'
S=[
(W,1,f'<h1 style="color:#fff">Disc or<br>facet joint?</h1><p class="big" style="color:{Y}">3 ways to tell which one hurts</p><div class="pic" style="background:{PE};height:600px">{car("desk",3300,1000,"20 20 560 350")}</div>'),
(MINT,0,f'<h2>Every level of your spine has 3 joints</h2><div class="pic" style="background:#fff;height:600px"><svg viewBox="130 0 460 400" style="width:760px">{seg()}</svg></div><div class="two"><div style="border-color:#e58a90"><b>1 disc</b>at the front. Your cushion.</div><div style="border-color:#8fd0ea"><b>2 facet joints</b>at the back. Your hinges.</div></div>'),
(PE,0,f'<span class="n">1</span><h2>It could be your disc if it hurts more when you</h2>{li(["Sit for long","Slouch or bend forward","Feel it shoot down your leg"])}<div class="pic" style="background:#fff;height:470px">{car("desk",3300,740,"20 20 560 350")}</div>'),
(MINT,0,f'<span class="n">2</span><h2>It could be your facet joints if it hurts more when you</h2>{li(["Lean back","Twist or turn","Stand for long"])}<div class="pic" style="background:#fff;height:470px">{car("stretch-b",1900,570,"60 5 480 385")}</div>'),
("#fff3cf",0,f'<span class="n">3</span><h2>A bit of both? Very common.</h2><p>We check first, then match the treatment to the joint.</p><div class="rows"><div><b>Stiff facet joint</b>Hands-on adjustment</div><div><b>Disc under pressure</b>Hill DT and Leander tables</div><div><b>Muscles and nerves</b>BTL Super Inductive and shockwave</div></div><p class="sm">Go to A&amp;E for new leg weakness, numbness around the groin, or trouble controlling your bladder or bowels.</p>'),
(W,1,f'<h1 style="color:#fff;font-size:104px">Find out which one is yours</h1><div class="pr"><b>$68</b><span>first visit<br><s>$320</s></span></div><p style="color:#fff">Tanjong Pagar, Ang Mo Kio, Serangoon</p><p class="btn">Tap the link in our bio to book</p><div style="display:flex;justify-content:center;gap:0;margin-top:auto;height:455px;overflow:hidden">{car("wave",1200,660,"150 5 300 370","height:470px;width:440px")}{car("wave-b",1200,660,"150 5 300 370","height:470px;width:440px")}</div>')]
CSS='''*{box-sizing:border-box;margin:0}body{width:1080px;height:1350px;font-family:"Fira Sans";color:#3d0a18;padding:76px 72px 56px;display:flex;flex-direction:column;gap:34px}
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
            g.set_content(f'<meta charset=utf-8><style>{CSS}</style><body style="background:{c}">{h}{foot(i,d)}');g.wait_for_timeout(300)
            g.evaluate("document.querySelectorAll('[data-t]').forEach(e=>e.getAnimations({subtree:true}).forEach(a=>{a.pause();a.currentTime=+e.dataset.t}))");g.wait_for_timeout(150)
            print(i+1,g.evaluate('[document.documentElement.scrollHeight,document.documentElement.scrollWidth,document.querySelector("footer").getBoundingClientRect().bottom]'))
            g.screenshot(path=f'ig/slide-{i+1}.png')
    from PIL import Image
    o=Image.new('RGB',(1650,1380),'#888')
    for i in range(6): o.paste(Image.open(f'ig/slide-{i+1}.png').convert('RGB').resize((540,675)),(i%3*550,i//3*690))
    o.save('ig/sheet.png')
