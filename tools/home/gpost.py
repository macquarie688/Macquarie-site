import ig
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1200,'height':900})
    g.set_content(f'<meta charset=utf-8><style>{ig.CSS}body{{width:1200px;height:900px;padding:70px;gap:26px}}</style><body style="background:{ig.W}"><h1 style="color:#fff;font-size:116px">Disc or facet joint?</h1><p class="big" style="color:{ig.Y}">Find out which one is hurting your back</p><div class="pic" style="background:{ig.PE};height:400px">{ig.car("desk",3300,620,"20 20 560 350")}</div><footer><div style="background:#fff;border-radius:16px;padding:12px 18px;zoom:1.2">{ig.LG}</div><p style="color:#fff;font-weight:700;font-size:46px">First visit $68</p></footer>')
    g.wait_for_timeout(300);g.evaluate("document.querySelectorAll('[data-t]').forEach(e=>e.getAnimations({subtree:true}).forEach(a=>{a.pause();a.currentTime=+e.dataset.t}))");g.wait_for_timeout(150);g.screenshot(path='ig/google-post.png')
