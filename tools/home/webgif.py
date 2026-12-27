"""Website versions of the four animations (English and Chinese), no slide border. python3 webgif.py"""
import os,shutil,subprocess,sys,copy,re
import ig,flexgif as F,jobgif as J
from playwright.sync_api import sync_playwright
ZH={'disc':dict(p='每走一步，它都会压扁来吸收冲击，再弹回原状。',k=(('着地时','椎间盘被压扁，把压力分散开'),('跃起时','椎间盘弹回原状'))),
 'facet':dict(p='它们像小铰链一样滑动，也防止您弯得太多、扭得太过。',k=(('向前弯','关节滑开'),('向后仰','关节合上'))),
 'pain':dict(ul=('向后仰','扭腰或转身','站得太久'),k=(('A','小关节卡住<br>并发炎'),('B','椎间盘后侧受压')))}
FX=[('Sit for long','坐得太久'),('Slouch or bend forward','驼背或向前弯腰'),('Feel it shoot down your leg','痛感窜到腿上'),('Front of the disc is squeezed','椎间盘前侧受压'),('Disc bulges back and pinches the nerve','椎间盘向后突，压到神经'),('Ligaments at the back stretch and inflame','后方韧带被拉紧、发炎')]
OUT='web';shutil.rmtree(OUT,ignore_errors=True);os.makedirs(OUT)
X='<style>body{font-family:"Fira Sans","Noto Sans CJK SC","Noto Sans SC",sans-serif!important}.wh{font-size:44px!important;font-weight:800!important;color:#a81e3a;margin-bottom:14px;white-space:nowrap}.top ul{gap:12px!important}</style>'
T=int(sys.argv[1]) if len(sys.argv)>1 else 0
with sync_playwright() as p:
    b=p.chromium.launch()
    for l in('en','zh'):
        for n in('disc','facet','flex','pain'):
            if n=='flex':
                h=F.html();dur=5
                if l=='zh':
                    for a,z in FX: assert a in h,a;h=h.replace(a,z)
                go=lambda g,t,f:F.shoot(g,t,f)
            else:
                j=dict(J.JOB[n],**(ZH[n] if l=='zh' else {}));h=J.html(j);dur=j['T'];go=lambda g,t,f,j=j:J.shoot(g,j,t,f)
            if n in('flex','pain'): h=h.replace('<ul>','<div><p class="wh">'+('Worse when you' if l=='en' else '这些时候更痛')+'</p><ul>',1).replace('</ul>','</ul></div>',1)
            g=b.new_page(viewport={'width':1080,'height':1350});g.set_content(h+X);g.wait_for_timeout(500)
            y0,y1=g.evaluate("[document.querySelector('.top').getBoundingClientRect().top,document.querySelector('.zm').getBoundingClientRect().bottom]")
            clip=dict(x=44,y=y0-28,width=992,height=round(y1-y0+56));real=g.screenshot
            g.screenshot=lambda path,**k:real(path=path,clip=clip,**k)
            D='/tmp/w';shutil.rmtree(D,ignore_errors=True);os.makedirs(D)
            fr=[2.9] if T else [i/15 for i in range(dur*15)]
            for i,t in enumerate(fr): go(g,t,f'{D}/{i:03d}.jpg')
            if T: shutil.copy(f'{D}/000.jpg',f'{OUT}/{n}-{l}.jpg')
            else:
                subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','15','-i',f'{D}/%03d.jpg','-vf','scale=760:-2:flags=lanczos','-c:v','libwebp_anim','-quality','72','-compression_level','4','-loop','0',f'{OUT}/v-{n}-{l}.webp'],check=True)
                still=dur*15-1 if False else {'disc':1,'facet':42,'flex':45,'pain':45}[n]
                subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{D}/{still:03d}.jpg','-vf','scale=760:-2:flags=lanczos','-c:v','libwebp','-quality','80',f'{OUT}/v-{n}-{l}-still.webp'],check=True)
            print(n,l,clip['height']);g.close()
