"""builds the scrollable spine section: css, html, js for one language"""
import json,re
import os,sys;HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE);M=json.load(open(HERE+'/meta.json'));LV=list(M['lv'])
f=M['fig'];K=f['k']
X=lambda v,r:round((f['cx']-r*K) if v=='F' else (f['half']+f['cx']+r*K));Y=lambda s:round(f['cy']-(s-f['s0'])*K)
# where each level is usually felt: view, width, points (sideways, up)
Z={
'C1':[('B',70,[(-42,915),(42,915)]),('B',55,[(-30,965),(30,965)])],
'C2':[('B',62,[(30,895),(48,960),(52,1040),(30,1090)]),('F',46,[(42,1080),(52,1020),(42,972)])],
'C3':[('B',62,[(48,850),(58,900)]),('F',48,[(62,840),(84,905),(82,940)])],
'C4':[('B',78,[(45,835),(85,765),(185,690)]),('F',52,[(70,790),(120,725),(200,690)])],
'C5':[('F',84,[(215,655),(268,575),(300,470),(322,385)]),('B',84,[(215,655),(268,575),(300,470),(322,385)]),('B',55,[(40,812),(105,735)])],
'C6':[('F',60,[(232,650),(300,480),(352,330),(420,150),(470,40),(552,-18)]),('F',40,[(480,20),(530,-70),(562,-118)]),('B',56,[(35,785),(95,700)])],
'C7':[('B',62,[(225,640),(290,480),(336,330),(405,150),(470,-20),(520,-90),(543,-146)]),('B',62,[(60,690),(80,590)]),('F',38,[(480,-20),(522,-90),(543,-146)])],
'T1':[('F',50,[(290,420),(318,320),(405,90),(448,-10),(470,-80),(478,-128)]),('B',44,[(318,320),(405,90),(448,-10),(496,-140)]),('B',64,[(0,725),(60,705)])],
'T2':[('B',72,[(0,680),(75,668)]),('F',54,[(205,540),(262,440)])],
'S1':[('B',92,[(78,-20),(105,-120)]),('B',72,[(105,-120),(114,-350),(118,-620),(122,-900),(128,-1120)]),('F',44,[(150,-1130),(160,-1168)])],
'SI':[('B',62,[(58,62),(66,-15)]),('B',62,[(-58,62),(-66,-15)]),('B',70,[(75,-40),(118,-70)]),('F',44,[(95,10),(70,-45)])],
'CO':[('B',58,[(0,-62),(0,-88)])],
'L1':[('B',74,[(-60,292),(60,292)]),('F',56,[(165,62),(105,0),(70,-40)])],
'L2':[('B',74,[(-65,240),(65,240)]),('F',84,[(120,-60),(112,-160),(105,-270)])],
'L3':[('B',74,[(-65,190),(65,190)]),('F',72,[(150,-110),(125,-300),(95,-480),(85,-600)])],
'L4':[('B',74,[(-65,140),(65,140)]),('F',60,[(170,-200),(140,-420),(116,-560),(98,-720),(98,-900),(105,-1080)])],
'L5':[('B',72,[(-62,95),(62,95)]),('B',84,[(95,-25),(140,-120)]),('B',56,[(150,-120),(168,-400),(160,-600)]),('F',50,[(165,-610),(162,-800),(142,-1000),(128,-1110),(118,-1165)])]}
back={'T3':650,'T4':618,'T5':584,'T6':550,'T7':515,'T8':480,'T9':445,'T10':410,'T11':372,'T12':332};front={'T3':615,'T4':568,'T5':525,'T6':482,'T7':436,'T8':388,'T9':338,'T10':190+70,'T11':205,'T12':140}
for k,b in back.items():
    e={'T3':215,'T4':222,'T5':224,'T6':215,'T7':205,'T8':196,'T9':190,'T10':182,'T11':182,'T12':196}[k];lowr=k in('T10','T11','T12');s=front[k]
    Z[k]=[('B',66,[(-10,b),(62,b-6)]),('B',50,[(62,b-6),(e*.72,b-22),(e+6,(b-40 if not lowr else (b+s)/2))]),('F',50,[(e+6,(b-40 if not lowr else (b+s)/2)),(e*.7,s+8),(15,s)])]
def path(v,pts):
    P=[(X(v,r),Y(s)) for r,s in pts]
    if len(P)==2:return f'M{P[0][0]} {P[0][1]}L{P[1][0]} {P[1][1]}'
    d=f'M{P[0][0]} {P[0][1]}'
    for i in range(1,len(P)-1):
        m=((P[i][0]+P[i+1][0])//2,(P[i][1]+P[i+1][1])//2) if i<len(P)-2 else P[-1];d+=f'Q{P[i][0]} {P[i][1]} {m[0]} {m[1]}'
    return d
HEAT={k:[[round(w*K*1.28),path(v,p)] for v,w,p in q] for k,q in Z.items()}
CSS='''.sx{--k:.4;display:grid;grid-template-columns:176px minmax(0,1fr);gap:0 10px;margin-left:-20px}
.sx-o{align-self:start;-webkit-mask-image:linear-gradient(transparent,#000 17%,#000 83%,transparent);mask-image:linear-gradient(transparent,#000 17%,#000 83%,transparent)}
.sx-w{position:relative;height:340px;overflow-y:auto;overflow-x:hidden;scrollbar-width:none;cursor:pointer;-webkit-mask-image:linear-gradient(90deg,#000 86%,transparent);mask-image:linear-gradient(90deg,#000 86%,transparent)}
.sx-w::-webkit-scrollbar{display:none}.sx-w.snap{scroll-snap-type:y mandatory}.sx-w:focus-visible{outline:3px solid #e58a9c;outline-offset:-3px}
.sx-in{position:relative;overflow:hidden}.sx-in::after{content:"";position:absolute;left:0;top:0;bottom:0;width:40px;background:linear-gradient(90deg,#571024 25%,rgba(87,16,36,0))}
.sx-sp{position:absolute;left:0;transition:transform .35s ease-out}
.sx-b{position:absolute;inset:0;width:100%;height:100%;opacity:.78}
.sx-l{position:absolute;background-repeat:no-repeat;pointer-events:none}
.sx-l.on{animation:sxin .22s ease-out,sxp 1.9s .3s ease-in-out infinite}
@keyframes sxin{from{opacity:0}}@keyframes sxp{50%{opacity:.8}}
.sx-t{position:absolute;z-index:1;left:0;width:100%;height:0;scroll-snap-align:center}
.sx-t span{position:absolute;left:18px;top:-9px;font-size:12px;line-height:18px;font-weight:500;color:#e6c6cd;text-shadow:0 0 5px #571024,0 0 3px #571024,0 0 3px #571024;transition:color .15s}.sx-t.on span{color:#fff;font-weight:600}
.sx-h{display:flex;align-items:center;justify-content:space-between;gap:8px;min-height:62px}
.sx-c{font-weight:600;font-size:64px;line-height:1;letter-spacing:-.02em;font-variant-numeric:lining-nums}.sx-c.w{font-size:var(--w,29px);line-height:1.08;letter-spacing:-.01em;max-width:100%;word-break:keep-all}
.sx-ar{display:flex;gap:4px}.sx-ar button{width:40px;height:44px;padding:0;border:1px solid #a4677a;border-radius:4px;background:transparent;color:#fff;cursor:pointer}.sx-ar button:disabled{opacity:.35;cursor:default}.sx-ar svg{display:block;margin:auto}
.sx-f{position:relative;max-width:330px;margin:0 auto}.sx-f img,.sx-f svg{display:block;width:100%;height:auto}.sx-f svg{position:absolute;inset:0;height:100%}.sx-f path{fill:none;stroke-linecap:round;stroke-linejoin:round}
.sx-g{will-change:opacity;animation:sxh 1.9s ease-in-out infinite}@keyframes sxh{50%{opacity:.62}}
.sx-fb{display:flex;max-width:330px;font-size:13px;line-height:1.3;color:#e6c6cd;text-align:center}.sx-fb span{flex:1}
.sx-d{grid-column:1/-1;padding:14px 0 0 20px}
.sx-n{margin:12px 0 0;font-size:18px;line-height:1.3;font-weight:600}
.sx-d ul{margin:0;padding:0;list-style:none;min-height:var(--u,88px)}.sx-d li{position:relative;padding:3px 0 3px 22px;font-size:16.5px;line-height:1.4}.sx-d li::before{content:"";position:absolute;left:2px;top:.72em;width:9px;height:9px;border-radius:50%;background:#ff6a52}
.sx-k{display:flex;flex-wrap:wrap;gap:8px}.sx-k button{min-height:44px;padding:0 13px;border:1px solid #a4677a;border-radius:4px;background:transparent;color:#fff;font-family:inherit;font-size:15px;line-height:1.2;font-weight:500;cursor:pointer}.sx-k button[aria-pressed=true]{background:#fff;border-color:#fff;color:#571024}
.sx-oh{margin:14px 0 6px;font-size:16.5px;line-height:1.35;font-weight:600}
.sx-og{display:flex;flex-wrap:var(--fw,nowrap);row-gap:8px;align-items:flex-start;align-content:flex-start;min-height:var(--o,92px);overflow-wrap:normal;word-break:normal}.sx-og>p{margin:0;font-size:16.5px;line-height:1.4;color:#f3dfe3}
.sx-og div{flex:0 1 var(--n,20%);box-sizing:border-box;min-width:min-content;padding:0 3px;text-align:center;font-size:12.5px;line-height:1.2;color:#f3dfe3;animation:sxin .3s ease-out}
.sx-og i{display:block;width:var(--i,54px);height:var(--i,54px);margin:0 auto 5px;background-size:1500% 100%}
.sx-q{margin:12px 0 0;font-size:14px;line-height:1.45;color:#f3dfe3;min-height:41px}
@media(max-width:384px){.sx{--k:.36;grid-template-columns:156px minmax(0,1fr)}.sx-c{font-size:52px}.sx-c.w{font-size:calc(var(--w,29px)*.8)}.sx-ar button{width:36px}.sx-og div{font-size:11.5px}.sx-og i{width:var(--i,46px);height:var(--i,46px)}}
@media(max-width:344px){.sx{--k:.32;grid-template-columns:138px minmax(0,1fr)}.sx-c{font-size:40px}.sx-c.w{font-size:calc(var(--w,29px)*.66)}.sx-ar button{width:32px}.sx-k button{padding:0 9px;font-size:14px}.sx-og div{padding:0 1px}}
@media(min-width:640px){.sx-k button{font-size:16px;padding:0 16px}.sx{--k:.5;grid-template-columns:230px minmax(0,1fr);gap:0 28px;margin-left:0}.sx-o{grid-row:1/3}.sx-w{height:720px}.sx-n{font-size:20px;min-height:52px}.sx-t span{left:0;font-size:13px}.sx-d{grid-column:2;padding-left:0}.sx-c{font-size:84px}.sx-c.w{font-size:var(--wd,52px)}.sx-f,.sx-fb{max-width:300px;margin:0}.sx-d ul{min-height:var(--ud,112px)}}
@media(min-width:1000px) and (max-width:1230px){.sx-og{flex-wrap:wrap;min-height:var(--o2,192px)}.sx-og div{flex:0 0 var(--n2,33.3%)}}
@media(prefers-reduced-motion:reduce){.sx-l.on,.sx-g{animation:none}.sx-sp{transition:none}}'''
def html(L,U,book):
    i=LV.index('L5');q=L['lv'][i];ch=lambda d:f'<svg aria-hidden="true" viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.2"><path d="{d}"></path></svg>'
    li=''.join(f'<li>{s}</li>' for s in q[1]);jump=''.join(f'<button type="button" data-j="{j}" aria-pressed="{"true" if j=="L4" else "false"}">{t}</button>' for j,t in zip(('C5','T6','L4','SI'),L['tabs']))
    return f'''<div style="flex: 1 1 480px; min-width: 0; padding: clamp(8px, 3vw, 40px) 0 clamp(36px, 5vw, 56px); display: flex; flex-direction: column; justify-content: center; gap: 16px">
<div><h2 style="margin: 0; {L['hs']}">{L['h']}</h2>
<p style="margin: 8px 0 0; font-size: 17px; color: #f3dfe3">{L['sub']}</p></div>
<div ref="{{{{sxRef}}}}">
<div class="sx-k" role="group" aria-label="{L['aj']}" style="margin-bottom: 12px">{jump}</div>
<div class="sx" style="{L['v']}">
<div class="sx-o"><div class="sx-w" tabindex="0" role="slider" aria-orientation="vertical" aria-label="{L['aw']}" aria-valuemin="1" aria-valuemax="27" aria-valuenow="{i+1}" aria-valuetext="{L['code'].get('L5','L5')}"><div class="sx-in"><div class="sx-sp"><img class="sx-b" src="{U['spine']}" alt=""><div class="sx-l"></div></div></div></div></div>
<div><div class="sx-h"><div class="sx-c" style="font-family: {L['ff']}">L5</div><div class="sx-ar"><button type="button" data-s="-1" aria-label="{L['up']}">{ch('M5 15L12 8L19 15')}</button><button type="button" data-s="1" aria-label="{L['dn']}">{ch('M5 9L12 16L19 9')}</button></div></div>
<div class="sx-f" role="img" aria-label="{L['af']}"><img src="{U['figure']}" alt="" width="{f['w']}" height="{f['h']}" style="opacity: .9"><svg class="sx-g" aria-hidden="true" viewBox="0 0 {f['w']} {f['h']}"><defs><mask id="sxm" maskUnits="userSpaceOnUse" x="0" y="0" width="{f['w']}" height="{f['h']}"><image href="{U['figure']}" width="{f['w']}" height="{f['h']}" style="filter: brightness(9)"></image></mask><filter id="sxb" filterUnits="userSpaceOnUse" x="0" y="0" width="{f['w']}" height="{f['h']}"><feGaussianBlur stdDeviation="8"></feGaussianBlur></filter></defs><g mask="url(#sxm)"><g filter="url(#sxb)"><path stroke="#e3122b"></path><path stroke="#e3122b"></path><path stroke="#e3122b"></path><path stroke="#e3122b"></path></g></g></svg></div><div class="sx-fb" aria-hidden="true"><span>{L['front']}</span><span>{L['back']}</span></div><p class="sx-n">{q[0]}</p></div>
<div class="sx-d"><ul>{li}</ul><p class="sx-oh">{L['oh']}</p><div class="sx-og"><p>{L['os']['L5']}</p></div><p class="sx-q">{L['warn'][2]}</p>
<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 10px 20px; margin-top: 14px"><a href="{book}" style="display: inline-flex; align-items: center; min-height: 52px; padding: 0 26px; border-radius: 4px; background: #ffffff; color: #571024; font-weight: 600; text-decoration: none">{L['cta']}</a><span style="flex: 1 1 200px; font-size: 14px; line-height: 1.4; color: #dcbcc4">{L['note']}</span></div></div>
</div>
</div>
</div>'''
OK=['eye','heart','lungs','oeso','diaph','stomach','liver','gall','panc','spleen','small','large','kidney','bladder','womb']
up=['stomach','liver','gall','panc','spleen'];mid=['small','large','kidney','bladder','womb']
OG={'C3':['diaph'],'C4':['diaph'],'C5':['diaph'],'T1':['heart','eye'],'T2':['heart','lungs','oeso','eye'],'T3':['heart','lungs','oeso'],'T4':['heart','lungs','oeso'],'T5':['heart','lungs','oeso','stomach','liver'],'T6':up,'T7':up,'T8':up,'T9':up,'T10':['small','large','kidney','womb'],'T11':mid,'T12':mid,'L1':mid,'L2':['large','bladder','womb'],'S1':['large','bladder','womb']}
def js(L,U):
    P=[[M['lv'][n][k] for k in('x','y','w','h','c','l','r','ax','ay')] for n in LV]
    P=[[int(v) for v in p] for p in P];rg=[0]*7+[1]*12+[2]*5+[3]*3
    data=json.dumps({'n':LV,'t':L['code'],'p':P,'g':rg,'h':[HEAT[n] for n in LV],'x':L['lv'],'w':L['warn'],'tl':L['tail'],'o':[[OK.index(k) for k in OG[n]] if n in OG else L['os'][n] for n in LV],'on':L['on'],'org':U['org'],'lit':U['lit'],'W':M['W'],'H':M['H'],'A':M['aw'],'B':M['ah']},ensure_ascii=False,separators=(',',':'))
    return '''// Scrollable spine. x: [name, [signs]] for C1 to C7, T1 to T12, L1 to L5, sacrum, SI joints, tailbone.
sxData() { return '''+data+'''; }
sxInit(el) {
if (this.sxOff) { this.sxOff(); this.sxOff = null; }
if (!el) return;
const D = this.sxD = this.sxD || this.sxData(), $ = (q) => el.querySelector(q), $$ = (q) => [...el.querySelectorAll(q)];
const w = $('.sx-w'), inn = $('.sx-in'), sp = $('.sx-sp'), lit = $('.sx-l'), code = $('.sx-c'), nm = $('.sx-n'), ul = $('.sx-d ul'), og = $('.sx-og'), warn = $('.sx-q'), ps = $$('.sx-g path'), tabs = $$('[data-j]'), ar = $$('[data-s]');
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches, N = D.n.length;
let last = '', cur = -1, k = 0, half = 0, raf = 0, touched = false, armed = false, pageAt = 0, dead = false;
inn.querySelectorAll('.sx-t').forEach((n) => n.remove());
const ticks = D.n.map((n) => { const t = document.createElement('div'); t.className = 'sx-t'; const s = document.createElement('span'); s.textContent = n === 'CO' ? D.tl : n; t.setAttribute('aria-hidden', 'true'); t.appendChild(s); inn.appendChild(t); return t; });
const at = (i) => D.p[i][4] * k;
const show = (i) => {
if (i === cur) return;
cur = i;
const p = D.p[i], n = D.n[i], x = D.x[i];
ticks.forEach((t, j) => t.classList.toggle('on', j === i));
lit.classList.remove('on');
lit.style.cssText = 'left:' + p[0] * k + 'px;top:' + p[1] * k + 'px;width:' + p[2] * k + 'px;height:' + p[3] * k + 'px;background-image:url(' + D.lit + ');background-size:' + D.A * k + 'px ' + D.B * k + 'px;background-position:' + -p[7] * k + 'px ' + -p[8] * k + 'px';
void lit.offsetWidth; lit.classList.add('on');
sp.style.transform = 'translateX(' + (w.clientWidth / 2 + (innerWidth < 640 && D.g[i] < 3 ? 12 : 4) - (p[5] + p[6]) / 2 * k) + 'px)';
code.textContent = D.t[n] || n; code.classList.toggle('w', !!D.t[n]);
nm.textContent = x[0];
ul.replaceChildren(...x[1].map((s) => { const l = document.createElement('li'); l.textContent = s; return l; }));
const o = D.o[i];
if (String(o) !== last) { last = String(o); og.replaceChildren(...(typeof o === 'string' ? [Object.assign(document.createElement('p'), { textContent: o })] : o.map((z) => { const d = document.createElement('div'), c = document.createElement('i'); c.style.backgroundImage = 'url(' + D.org + ')'; c.style.backgroundPosition = z / 14 * 100 + '% 0'; d.append(c, D.on[z]); return d; }))); }
warn.textContent = D.w[D.g[i]];
ps.forEach((q, j) => { const h = D.h[i][j]; if (h) { q.setAttribute('d', h[1]); q.setAttribute('stroke-width', h[0]); } else q.removeAttribute('d'); });
tabs.forEach((b) => b.setAttribute('aria-pressed', String(D.g[D.n.indexOf(b.dataset.j)] === D.g[i])));
ar[0].disabled = i === 0; ar[1].disabled = i === N - 1;
w.setAttribute('aria-valuenow', i + 1); w.setAttribute('aria-valuetext', (D.t[n] || n) + ', ' + x[0]);
};
const near = () => { let b = 0, m = 1e9; for (let i = 0; i < N; i++) { const d = Math.abs(at(i) - w.scrollTop); if (d < m) { m = d; b = i; } } return b; };
const size = () => {
if (!w.clientHeight) return;
const keep = cur < 0 ? 6 : cur;
k = parseFloat(getComputedStyle($('.sx')).getPropertyValue('--k')); half = w.clientHeight / 2;
inn.style.height = at(N - 1) + 2 * half + 'px';
sp.style.top = half + 'px'; sp.style.width = D.W * k + 'px'; sp.style.height = D.H * k + 'px';
ticks.forEach((t, i) => { t.style.top = at(i) + half + 'px'; });
cur = -1; w.scrollTop = at(keep); show(keep);
};
const stop = () => { cancelAnimationFrame(raf); raf = 0; if (!dead) w.classList.add('snap'); };
const go = (i, ms) => {
cancelAnimationFrame(raf); i = Math.max(0, Math.min(N - 1, i));
if (calm) { w.scrollTop = at(i); show(i); return; }
w.classList.remove('snap');
let t0 = 0;
const a = w.scrollTop, b = at(i), T = ms || Math.min(900, 220 + Math.abs(b - a) * 1.1);
const f = (t) => { if (!t0) t0 = t;
const u = Math.max(0, Math.min(1, (t - t0) / T)), e = u < .5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2; w.scrollTop = a + (b - a) * e; show(near()); if (u < 1) raf = requestAnimationFrame(f); else { w.scrollTop = b; show(i); stop(); } };
raf = requestAnimationFrame(f);
};
const on = [], add = (t, e, f, o) => { t.addEventListener(e, f, o); on.push([t, e, f, o]); };
add(w, 'scroll', () => { if (!raf) show(near()); }, { passive: true });
const mine = () => { touched = true; if (raf) stop(); };
add(w, 'touchstart', mine, { passive: true });
add(w, 'click', (e) => { mine(); armed = true; const y = e.clientY - w.getBoundingClientRect().top + w.scrollTop - half; let b = 0, m = 1e9; for (let i = 0; i < N; i++) { const d = Math.abs(at(i) - y); if (d < m) { m = d; b = i; } } go(b); });
add(w, 'keydown', (e) => { const d = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1, PageDown: 5, PageUp: -5, Home: -99, End: 99 }[e.key]; if (!d) return; e.preventDefault(); touched = true; go(cur + d); });
// A wheel that is already moving the page keeps moving the page. It turns the spine once the pointer rests here.
add(window, 'scroll', () => { pageAt = Date.now(); }, { passive: true });
add(w, 'wheel', (e) => { if (!armed && Date.now() - pageAt < 350) { e.preventDefault(); window.scrollBy(0, e.deltaY * (e.deltaMode === 1 ? 30 : 1)); return; } armed = true; mine(); }, { passive: false });
add(w, 'pointerleave', () => { armed = false; });
tabs.forEach((b) => add(b, 'click', () => { touched = true; go(D.n.indexOf(b.dataset.j)); }));
ar.forEach((b) => add(b, 'click', () => { touched = true; go(cur + Number(b.dataset.s), 260); }));
size(); w.classList.add('snap');
let wd = w.clientWidth;
const ro = new ResizeObserver(() => { if (w.clientWidth !== wd || Math.abs(w.clientHeight / 2 - half) > 1) { wd = w.clientWidth; stop(); size(); } });
ro.observe(w);
const L5 = D.n.indexOf('L5');
const io = new IntersectionObserver((es) => { if (es[es.length - 1].isIntersecting) { io.disconnect(); if (!touched) go(L5, 2600); } }, { threshold: 0.5 });
io.observe(w);
this.sxOff = () => { dead = true; cancelAnimationFrame(raf); ro.disconnect(); io.disconnect(); on.forEach(([t, e, f, o]) => t.removeEventListener(e, f, o)); };
}
'''
EN=dict(hs="font-family: 'Cormorant Garamond', Georgia, serif; font-size: clamp(36px, 3.8vw, 48px); line-height: 1.02; font-weight: 600; letter-spacing: -0.01em",ff="'Cormorant Garamond',Georgia,serif",v='--w:29px;--wd:52px',tail='Tail',h='Scroll to where it hurts',sub='Scroll the spine or tap a bone, from your neck down to your tailbone.',tabs=['Neck','Mid back','Lower back','Pelvis'],aj='Jump to an area',aw='Spine levels, from C1 to the tailbone',up='One level up',dn='One level down',af='Front and back of the body, with the usual sore areas glowing red',front='Front',back='Back',
code={'S1':'Sacrum','SI':'SI joints','CO':'Tailbone'},cta='Get my spine checked, $68',note='A guide, not a diagnosis. We examine you first. For an organ problem, see your doctor.',oh='Organs these nerves connect to',
on=['Eyes','Heart','Lungs','Food pipe','Diaphragm','Stomach','Liver','Gallbladder','Pancreas','Spleen','Small intestine','Large intestine','Kidneys','Bladder','Reproductive organs'],
os={'C1':'No organ at this level. These nerves work the small muscles that balance your head.','C2':'No organ at this level. These nerves feel the back of your scalp and move your neck.','C6':'No organ at this level. These nerves work your biceps, wrist and thumb.','C7':'No organ at this level. These nerves work your triceps and middle finger.','L3':'No organ at this level. These nerves work the front of your thigh and your knee.','L4':'No organ at this level. These nerves straighten your knee and feel your inner shin.','L5':'No organ at this level. These nerves lift your foot and big toe.','SI':'A joint, so no organ of its own. The sacral nerves beside it reach your bladder and bowel.','CO':'No organ at this level. These nerves feel the skin around your tailbone.'},
warn=['Sudden severe headache, or weakness or numbness on one side? Call 995.','Chest pain with breathlessness or sweating? Call 995.','Numb groin, a weak leg, or trouble with bladder or bowels? Go to A&E.','Numb groin, a weak leg, or trouble with bladder or bowels? Go to A&E.'],
lv=[
['The atlas, carries your head',['Headache at the base of your skull','Stiff when you nod yes','Sore just under the hairline']],
['The axis, turns your head',['Headache that spreads to one eye','Hard to look over your shoulder','Tender scalp at the back']],
['Upper neck',['Headaches that start with a stiff neck','Ache down the side of your neck','Sore or tingly around the ear and jaw']],
['Middle of your neck',['Tight band from neck to shoulder','Shoulders stuck up by your ears','Stiff after hours on your phone or laptop']],
['Lower neck, to your shoulder',['Pain over your shoulder and upper arm','Arm feels weak when you lift it sideways','Ache at the top of your shoulder blade']],
['Lower neck, to your thumb',['Pain down your arm to the thumb','Tingling thumb and index finger','Weak when you bend your elbow']],
['Base of your neck, to your middle finger',['Pain down the back of your arm','Tingling in your middle finger','Weak when you push, like a push-up']],
['Where your neck meets your back',['Tingling in your ring and little fingers','Weak grip, jars get hard to open','Ache at the base of your neck']],
['Top of your upper back',['Ache across the top of your back','Discomfort along the inner upper arm','Rounded shoulders, hard to open up']],
['Upper back',['Burning between your shoulder blades','Tight across the upper chest','A catch when you take a deep breath']],
['Upper back, level with your chest',['Stiff upper back after hours at a desk','Hard to sit up tall for long','Ache that wraps towards the chest']],
['Between your shoulder blades',['A shoulder blade knot that keeps returning','Sharp when you cough or sneeze','Sore after carrying a bag or a child']],
['Middle of your shoulder blades',['Ache along the bra line','A tight band around your ribs','Back feels tired by mid afternoon']],
['Tip of your shoulder blades',['Ache at the bottom of your shoulder blade','Pain that follows a rib to the front','Sore when you twist or reach']],
['Middle back',['Stiff in the middle of your back','Rib pain when you roll over in bed','Ache after standing to cook']],
['Middle back, above the waist',['Ache beside the spine, above the waist','A band around your upper tummy','Stiff on a golf or badminton swing']],
['Lower ribs',['A band at belly button level','Stiff when you turn to reverse the car','Ache after a long drive']],
['Lowest ribs',['Ache along your lowest ribs','Sore at your side when you bend','Stiff when you turn at the waist']],
['Where mid back meets lower back',['Ache just above the waist','Pain that spreads to the top of your hip','Sore when you straighten up']],
['Top of your lower back',['Ache across the waist','Pain towards your groin or front of hip','Stiff first thing in the morning']],
['Upper part of your lower back',['Ache across your lower back','Pain at the front of your thigh','Leg feels heavy when you climb stairs']],
['Middle of your lower back',['Pain down the front thigh to the knee','Knee feels weak on the stairs','Hard to get up from a low chair']],
['Level with your hip bones',['Sore after bending or lifting','Pain over the knee to the inner shin','A knee that wants to give way']],
['Base of your lower back',['Pain from buttock down the outer leg','Tingling on top of your foot or big toe','Weak when you lift your toes']],
['The base your spine sits on',['Pain from buttock down to your calf','Numb or tingly little toe and outer foot','Weak when you stand on tiptoe']],
['Where your spine meets your pelvis',['Pain on one side, just below the belt line','Worse rolling over in bed','Can spread to your buttock, hip or groin']],
['The very end of your spine',['Sore when you sit on a hard seat','Sharp when you get up from sitting','Often starts after a fall or childbirth']]])
BOOK='https://clinic.platomedical.com/book/ZHJtYWNxdWFyaWU=/f2dc5f38581047f8af4997bda239b086'
def parts(b,c,s,L,U,scope=lambda x:x):
    """body, css, script of a live classic page"""
    i=b.index('{{neckO}}');i=b.rindex('<div role="img"',0,i);nl=b.rindex('\n',0,i);a=b.rindex('\n',0,nl)+1;e=b.index('</div>\n</section>',i);old=b[a:e];assert old.count('sc-if')==6,old.count('sc-if')
    b=b[:a]+html(L,U,BOOK)+'\n'+b[e:]
    return b,scope(CSS)+'\n'+c,script(s,L,U)
def script(s,L,U):
    r=lambda x,y:(s.count(x)==1 or print('!!',s.count(x),x[:60])) and s.replace(x,y)
    s=r(", area: 'low'","");s=r("const { day, area, gear }","const { day, gear }");s=r("const o = (k) => (area === k ? '1' : '0.32');\n","")
    s=r("neck: area === 'neck', mid: area === 'mid', low: area === 'low',\nneckO: o('neck'), midO: o('mid'), lowO: o('low'),\npickNeck: () => this.setState({ area: 'neck' }), pickMid: () => this.setState({ area: 'mid' }), pickLow: () => this.setState({ area: 'low' }),\n","sxRef: this.sxRef = this.sxRef || ((el) => this.sxInit(el)),\n")
    return r("sg() { return new Date(Date.now()",js(L,U)+"sg() { return new Date(Date.now()")
def apply(s,L,U):
    """swap the old section in a classic page for the new one"""
    a=s.index('<div style="flex: 1 1 480px; min-width: 0; display: grid; grid-template-columns: auto minmax(0, 1fr)');e=s.index('</div>\n</section>',a);s=s[:a]+html(L,U,BOOK)+'\n'+s[e:]
    r=lambda x,y,n=1:(s.count(x)==n or print('!!',s.count(x),x[:60])) and s.replace(x,y)
    s=r(".track{scrollbar-width:none}",CSS+"\n.track{scrollbar-width:none}");s=r(", area: 'low'","");s=r("const { day, area, gear }","const { day, gear }");s=r("const o = (k) => (area === k ? '1' : '0.32');\n","")
    s=r("neck: area === 'neck', mid: area === 'mid', low: area === 'low',\nneckO: o('neck'), midO: o('mid'), lowO: o('low'),\npickNeck: () => this.setState({ area: 'neck' }), pickMid: () => this.setState({ area: 'mid' }), pickLow: () => this.setState({ area: 'low' }),\n","sxRef: this.sxRef = this.sxRef || ((el) => this.sxInit(el)),\n")
    return r("sg() { return new Date(Date.now()",js(L,U)+"sg() { return new Date(Date.now()")

import sxl
LANG=dict(en=EN,zh=sxl.ZH,ms=sxl.MS,ta=sxl.TA)
