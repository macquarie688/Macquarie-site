"""Slides 8 to 11: the Tradition x Technology animations from the home page, with the same wording. python3 techgif.py [test]"""
exec(open('gear.py').read())
import ig,re,json,os,shutil,subprocess
SC=936/680
J=json.load(open(R+'m/en.json'))['s'];i=J.index('const G = [');TX=json.loads('['+re.sub(r"'((?:[^'\\]|\\.)*)'",lambda m:json.dumps(m[1]),J[i+11:J.index('], gr =',i)])+']')
GG={n:TX[k] for n,k in(('adjust',4),('hill',0),('leander',1),('btl',2))}
BGC=dict(adjust='#fdeee9',hill='#dff0ea',leander='#fff3cf',btl='#e4e6fb');DUR=dict(adjust=9,hill=11,leander=10,btl=13)
def slide(b,n,h):
    t,d=GG[n];g=b.new_page(viewport={'width':1080,'height':1350})
    g.set_content(f'<meta charset=utf-8><style>{ig.CSS}</style><body style="background:{BGC[n]};gap:28px"><h2 style="font-size:88px">{t}</h2><p style="font-size:47px;font-weight:500;line-height:1.3">{d}</p><div id="v" style="height:{h}px;flex:none;margin-top:auto"></div>{ig.foot(6+list(GE).index(n)).replace("<footer>",chr(60)+"footer style=margin-top:0>")}')
    g.wait_for_timeout(300);y=g.evaluate("document.querySelector('#v').getBoundingClientRect().top");e=g.evaluate("[document.documentElement.scrollHeight,document.querySelector('p').getBoundingClientRect().bottom]")
    g.screenshot(path=f'/tmp/sl-{n}.png');g.close();return round(y),e
def cap(b,n):
    c=b.new_context(viewport={'width':1280,'height':1000},device_scale_factor=SC)
    class Q: new_page=lambda s,**k:c.new_page()
    g=page(Q(),1280,1000);g.goto(B+'/?look=animated&mini=disney');g.wait_for_selector('.gm');g.wait_for_timeout(800)
    g.locator('#equipment button[aria-pressed]').nth(GE[n]).click();g.wait_for_timeout(4500)
    g.add_style_tag(content=f'.gm button,.gm a[data-vid],.gm audio{{display:none!important}}*:has(.gm){{background:{BGC[n]}!important}}.gm .hc{{font-size:26px!important;font-weight:700!important}}.gm p:not(.hc){{white-space:nowrap!important;width:auto!important;max-width:none!important}}'+('.gm p:not(.hc){top:6px!important;bottom:auto!important;left:auto!important;right:12px!important}' if n=='adjust' else '')+('.gm{overflow:hidden!important}.gm *{border-top-left-radius:0}' if n=='btl' else '')+f'.gm p a{{color:inherit!important;text-decoration:none!important}}')
    g.evaluate("[...document.querySelectorAll('.gm a')].filter(a=>/Full video/.test(a.textContent)).forEach(a=>a.style.display='none')");g.wait_for_timeout(200)
    return g
def step(g,t): g.evaluate("t=>document.querySelector('.gm').getAnimations({subtree:true}).forEach(a=>{a.pause();a.currentTime=t})",t*1000)
if __name__=='__main__':
    test=sys.argv[1:]==['test'];names=[a for a in sys.argv[1:] if a in GE] or list(GE)
    with sync_playwright() as p:
        b=p.chromium.launch()
        if test: from PIL import Image;o=Image.new('RGB',(2160,1360),'#888')
        for k,n in enumerate(names):
            g=cap(b,n);el=g.locator('.gm').bounding_box();h=round(el['height']*SC);y,e=slide(b,n,h);print(n,el,h,y,e)
            if test:
                step(g,DUR[n]*.55);g.locator('.gm').screenshot(path='/tmp/s.png');im=Image.open(f'/tmp/sl-{n}.png').convert('RGB');v=Image.open('/tmp/s.png').convert('RGB');print(v.size);im.paste(v,(72,y));o.paste(im.resize((536,670)),(k*540,0));im.save(f'/tmp/t-{n}.png');continue
            D=f'/tmp/tg-{n}';shutil.rmtree(D,ignore_errors=True);os.makedirs(D);L=g.locator('.gm');box=L.bounding_box()
            for f in range(DUR[n]*30): step(g,f/30);g.screenshot(path=f'{D}/{f:03d}.jpg',type='jpeg',quality=96,clip=box)
            subprocess.run(['ffmpeg','-y','-loglevel','error','-loop','1','-framerate','30','-i',f'/tmp/sl-{n}.png','-framerate','30','-i',f'{D}/%03d.jpg','-filter_complex',f'[1]format=gbrp[v];[0]format=gbrp[s];[s][v]overlay=72:{y}:shortest=1:format=gbrp,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','17','-preset','veryfast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',f'post/post-{7+list(GE).index(n)}.mp4'],check=True)
        if test: o.crop((0,0,2160,680)).save('ig/sheet.png')
