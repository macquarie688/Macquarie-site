"""Puts the scrollable spine on the four live classic home pages.  python3 golive.py SHA   (SHA: commit that holds a/spine/*.webp)
Run once on pages that still have the old three-part spine. To change wording later, edit sx.py / sxl.py and run: python3 golive.py SHA --again"""
import json,re,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import sx
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..'))+'/'
B='https://cdn.jsdelivr.net/gh/macquarie688/macquarie-site@'+sys.argv[1]+'/a/spine/';U=dict(spine=B+'spine.webp',lit=B+'lit.webp',figure=B+'figure.webp',org=B+'organs.webp')
def scope(c):
    out=[]
    for l in c.replace('}@','}\n@').split('\n'):
        i=0;k=l
        if k.startswith('@keyframes'):
            # keyframes stay as they are; anything after the closing brace is scoped again
            d=0
            for i,ch in enumerate(k):
                d+=ch=='{';d-=ch=='}'
                if ch=='}' and d==0:break
            out.append(k[:i+1]);rest=k[i+1:]
            if rest:out.append(scope(rest))
            continue
        m=re.match(r'(@media[^{]*\{)(.*)\}$',k)
        f=lambda t:re.sub(r'([^{}]+)(\{[^{}]*\})',lambda z:','.join('#mc '+q.strip() for q in z[1].split(','))+z[2],t)
        out.append(m[1]+f(m[2])+'}' if m else f(k))
    return '\n'.join(out)
def again(b,c,s,L):
    """replace a section that is already the new one"""
    i=b.index('ref="{{sxRef}}"');a=b.rindex('<div style="flex: 1 1 480px',0,i);e=b.index('</div>\n</section>',i);b=b[:a]+sx.html(L,U,sx.BOOK)+'\n'+b[e:]
    n=scope(sx.CSS);j=c.index('#mc .track{scrollbar') if '#mc .sx{' in c[:4000] else 0;j=c.index('\n#mc a{color');c=n+c[j:]
    x=s.index('// Scrollable spine.');y=s.index('sg() { return new Date',x);return b,c,s[:x]+sx.js(L,U)+s[y:]
def do(g,l):
    L=sx.LANG[l]
    if 'sxRef' in g['b']:g['b'],g['c'],g['s']=again(g['b'],g['c'],g['s'],L)
    else:g['b'],g['c'],g['s']=sx.parts(g['b'],g['c'],g['s'],L,U,scope)
for l in('ms','ta'):
    p=R+f'm/{l}-classic.json';raw=open(p).read();d=json.loads(raw);do(d,l);open(p,'w').write(json.dumps(d,ensure_ascii=False,separators=(',',':') if '": ' not in raw[:20] else None));print(l)
p=R+'mcsite.js';t=open(p).read();j=t.index('DATA=')+5;d,e=json.JSONDecoder().raw_decode(t[j:]);assert t[j:j+e]==json.dumps(d,ensure_ascii=False,separators=(',',':')),'json style differs'
for f,l in(('Refined','en'),('Zh-Home','zh')):do(d['pages'][f],l);print(l)
open(p,'w').write(t[:j]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+t[j+e:])
