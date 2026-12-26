import re,json,sys,glob
sys.path.insert(0,'/home/claude/m')
from inside import IN
R='/home/claude/macquarie-site/'
src=open('/home/claude/m/minipage.py').read();exec(re.search(r'^KEEP=.*$',src,re.M)[0]);exec(re.search(r'^def pre\(.*?(?=^\S)',src,re.S|re.M)[0])
J=lambda x:json.dumps(x,ensure_ascii=False)
X={'en':('Style-bony','Facet joint'),'zh':('Zh-Animated','小关节'),'ms':('Ms-Animated','Sendi faset'),'ta':('Ta-Animated','முக மூட்டு')}
for l,(dn,fj) in X.items():
    p=R+f'm/{l}.json';raw=open(p).read();d=json.loads(raw);b,c,s=d['b'],d['c'],d['s']
    ds=open(f'/home/claude/m/dn/project/{dn}.dc.html').read()
    # eyes
    b,k=re.subn(r'<use href="#mcf-[yd]-happy"/>','',b);b=re.sub(r'<image id="mcf-[yd]-happy"[^>]*/>','',b)
    # headings: same positions as the design
    H=re.findall(r'<h2[^>]*>(.*?)</h2>',b);HD=re.findall(r'<h2[^>]*>(.*?)</h2>',ds);assert len(H)==len(HD);ch=[(x,y) for x,y in zip(H,HD) if x!=y];assert len(ch)==2,ch
    for x,y in ch: assert b.count('>'+x+'</h2>')==1;b=b.replace('>'+x+'</h2>','>'+y+'</h2>')
    # wording of the driving close-up
    g=lambda t:(lambda k:(k,)+json.JSONDecoder().raw_decode(t[k:]))(t.index('const P = [[')+10)
    k0,P,e=g(s);_,PD,_=g(ds);ot,ol,T,C=P[2][3],P[2][4][2],PD[2][3],PD[2][4][2];df=[(i) for i in range(6) if P[i]!=PD[i]];assert df==[2],df
    s=s[:k0]+J(PD)+s[k0+e:]
    # two close-ups
    for n,q in(('desk','d0'),('drive','d2')):
        i=b.index('<sc-if value="{{%s}}"'%q);j=b.index('</svg></sc-if>',i);blk=b[i:j];h=blk.index('<svg');h=blk.index('>',h)+1
        lb=re.findall(r'<text[^>]*>(.*?)</text>',blk)[:2]+([fj] if n=='drive' else []);nb,nc=pre('in'+n,*IN[n](lb))
        hd=blk[:h].replace(ot,T).replace(ol,C) if n=='drive' else blk[:h]
        b=b[:i]+hd+re.sub(r'/_blob/(\w{32})',r'https://cdn.jsdelivr.net/gh/macquarie688/macquarie-site@main/p/\1.webp',nb)+b[j:]
        L=c.split('\n');z=[x for x,y in enumerate(L) if re.match(r'(#mc )?\.in'+n+'-',y)];assert len(z)==1,(l,n,[y[:60] for y in L if 'in'+n in y])
        pm='#mc ' if L[z[0]].startswith('#mc ') else '';print(l,n,repr(L[z[0]][:50]));assert not pm
        L[z[0]]=nc.strip();c='\n'.join(L)
    d.update(b=b,c=c,s=s);open(p,'w').write(json.dumps(d,ensure_ascii=False,separators=(',',':') if '": ' not in raw[:20] else None));print(l,k,ch)
n=0
for f in glob.glob(R+'a/*.svg'):
    t=open(f).read();u=re.sub(r'<use href="#mcf-[yd]-happy"/>','',t);u=re.sub(r'<image id="mcf-[yd]-happy"[^>]*/>','',u)
    if u!=t: open(f,'w').write(u);n+=1
print('svgs',n)
# no song card: only the snow is left
f='/home/claude/m/festive.js';t=open(f).read();a=t.index("var L=P.l");z=t.index("if(!(W.matchMedia");t=t[:a]+t[z:];a=t.index("var shut=0");z=t.index("function snow()");t=t[:a]+t[z:];open(f,'w').write(t)
