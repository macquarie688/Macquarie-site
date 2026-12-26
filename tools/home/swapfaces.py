"""Swap the drawn cartoon heads (cari.head) for the portraits traced from the real photos (faces/faces.json).
Run after minipage.py / anim.py, from the repo root: python3 tools/home/swapfaces.py   (safe to run again)"""
import re,json,sys,glob,os
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D)
import cari
F=json.load(open(D+'/faces/faces.json'));N='dy'
nrm=lambda s:re.sub(r'-?\d*\.\d+|-?\d+',lambda m:'%g'%round(float(m.group()),2),re.sub(r'class="(?:x?\w+-)?(f1|f2|blink)"',r'class="\1"',s)).replace(' ','')
KS=('smile','shut','happy','ouch','wow');EY={(t,k):nrm(cari.eyes(k,t)) for t in(0,1) for k in KS}
def grp(s,i):
    """end of the <g> that starts at i"""
    d=0
    for m in re.finditer(r'<g\b[^>]*?(/?)>|</g>',s[i:]):
        d+=-1 if m.group()=='</g>' else (0 if m.group(1) else 1)
        if d==0: return i+m.end()
SWEAT=cari.P('M47 -122q10 14 0 18q-10 -4 0 -18Z','#8fd3f4',w=3)
def use(t,k): return f'<use href="#mcf-{N[t]}-{k}"/>'
def new(t,inner,keep=''):
    n=nrm(inner);m=re.search(r'<g class="([\w-]*?)f1">',inner)
    def kind(txt):
        r=[k for k in KS if EY[t,k] in txt];assert len(r)==1,(t,r);return r[0]
    if m:
        i=n.index('<gclass="f1">');j=n.index('<gclass="f2"opacity="0">');px=m.group(1);ks=[kind(n[i:j]),kind(n[j:])]
    else: px=(re.search(r'<g class="([\w-]*?)blink">',inner) or [0,''])[1];ks=[kind(n)]
    def face(k):
        o='' if k=='smile' else use(t,k)
        if k=='smile': o+=f'<g class="{px}blink">{use(t,"blink")}</g>'
        return o+(SWEAT if k=='ouch' else '')
    used.update((N[t],k) for k in ks);used.add((N[t],'smile'))
    if 'smile' in ks: used.add((N[t],'blink'))
    b=face(ks[0]) if len(ks)==1 else f'<g class="{px}f1">{face(ks[0])}</g><g class="{px}f2" opacity="0">{face(ks[1])}</g>'
    end=nrm(cari.head(t,'>'.join(ks)));assert n.startswith(end),(t,ks)
    # whatever the scene added on top of the head stays
    top='';tail=n[len(end):]
    if tail:
        for p in range(len(inner),0,-1):
            if nrm(inner[p:])==tail and inner[p]=='<': top=inner[p:];break
        assert top
    log.append((N[t],'>'.join(ks),len(top)));return use(t,'smile')+b+top
def defs():
    o=''
    for n,k in sorted(used):
        f=F[n];o+=f'<image id="mcf-{n}-{k}" x="{f["x"]}" y="{f["y"]}" width="{f["w"]}" height="{f["h"]}" href="data:image/webp;base64,{f["img"][k]}"/>'
    return '<defs class="mcf">'+o+'</defs>'
BAND='M-40 -66Q10 -90 64 -74L64 -61Q10 -78 -39 -52Z';BD=('M-37 -69Q8 -87 59.500 -72L59 -59Q9 -74 -36.500 -55Z','M-41.500 -66Q4 -89 51.500 -77L51.500 -64Q4 -76 -40.500 -52Z')
def band(s):   # the gym headband follows each head
    def f(m):
        if len({n for n,_ in used})>1: return ''.join(f'<g class="{c}">'+m[0].replace(BAND,b)+'</g>' for c,b in zip(('ha','hb'),BD))
        return m[0].replace(BAND,BD['dy'.index(next(iter(used))[0])])
    return re.sub('<path d="'+BAND+'"[^>]*/>',f,s)
def css(s):
    # blink: the closed lids flash on, instead of the eyes being squashed
    return re.sub(r'\{transform-origin:0 -41px;animation:([\w-]+) 4\.2s linear infinite\}(\s*)@keyframes \1\{0%,88%,92%,96%,100%\{(?:transform:none)\}90%,94%\{transform:scaleY\(\.08\)\}\}',r'{opacity:0;animation:\1 4.2s linear infinite}\2@keyframes \1{0%,88.9%,91.1%,92.9%,95.1%,100%{opacity:0}89%,91%,93%,95%{opacity:1}}',s)
def heads(s):
    for t,c in((0,'ha'),(1,'hb')):
        p=0
        while(i:=s.find(f'<g class="{c}">',p))>=0:
            e=grp(s,i);a=i+len(f'<g class="{c}">');r=s[a:e-4]
            if 'mcf-' not in r: r=new(t,r)
            s=s[:a]+r+s[e-4:] ;p=a+len(r)
    return band(s)
if __name__=='__main__':
    for f in ['m/en.json','m/zh.json','m/ms.json','m/ta.json']+sorted(glob.glob('a/*.svg')):
        used=set();log=[];raw=open(f,encoding='utf-8').read()
        if f.endswith('json'):
            d=json.loads(raw);s=d['b'];t=heads(s)
            if t==s: print(f,'already done');continue
            i=t.index('>')+1;t=t[:i]+'<svg aria-hidden="true" width="0" height="0" style="position:absolute">'+defs()+'</svg>'+t[i:]
            d['b']=t;b=0
            for k,v in d.items():
                if isinstance(v,str): d[k]=css(v);b+=d[k]!=v
            out=json.dumps(d,ensure_ascii=False,separators=(',',':') if '": ' not in raw[:20] else None)
        else:
            t=heads(raw.replace('<g><path d="M-36 -74C-49','<g class="ha"><path d="M-36 -74C-49').replace('<g><path d="M-41 -76C-50','<g class="hb"><path d="M-41 -76C-50'))
            if t==raw: print(f,'already done / no head',raw.count('blink'));continue
            i=t.index('>',t.index('<svg'))+1;out=css(t[:i]+defs()+t[i:]);b=out.count('88.9%')
        open(f,'w',encoding='utf-8').write(out);print(f,len(raw),'->',len(out),'blink css',b,log)
