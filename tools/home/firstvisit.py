"""Family photo in the first-visit section of the four live classic home pages.  python3 firstvisit.py SHA [file]   (SHA: commit that holds a/<file>)"""
import json,re,sys,os
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))+'/'
U='https://cdn.jsdelivr.net/gh/macquarie688/macquarie-site@'+sys.argv[1]+'/a/'+(sys.argv[2] if len(sys.argv)>2 else 'family.jpg')
ALT=dict(en='A father carrying his laughing daughter on his shoulders in the park, with her mother smiling up at them',zh='公园里，爸爸让女儿坐在肩上，女儿开怀大笑，妈妈在旁微笑看着他们',ms='Seorang bapa mendukung anak perempuannya di atas bahu di taman, sambil ibunya tersenyum memandang mereka',ta='பூங்காவில் மகளைத் தோளில் சுமக்கும் தந்தை, அவர்களைப் பார்த்துச் சிரிக்கும் தாய்')
CSS='''
#mc .fv{flex:1 1 440px;min-width:0;width:100%;aspect-ratio:1/1;object-fit:cover;object-position:52% 45%}
@media(min-width:560px) and (max-width:939px){#mc .fv{flex-basis:100%;aspect-ratio:auto;height:520px}}
@media(min-width:940px){#mc .fv{align-self:center;max-width:560px;margin:clamp(48px,7vw,96px) 0 clamp(48px,7vw,96px) max(20px,calc((100vw - 1200px)/2));border-radius:4px}}'''
def do(g,l):
    i=g['b'].index('<img',g['b'].index('id="first-visit"'));j=g['b'].index('>',i)+1
    g['b']=g['b'][:i]+f'<img class="fv" src="{U}" alt="{ALT[l]}">'+g['b'][j:]
    if '#mc .fv{' not in g['c']:g['c']+=CSS
for l in('ms','ta'):
    p=R+f'm/{l}-classic.json';raw=open(p).read();d=json.loads(raw);do(d,l);open(p,'w').write(json.dumps(d,ensure_ascii=False,separators=(',',':') if '": ' not in raw[:20] else None))
p=R+'mcsite.js';t=open(p).read();j=t.index('DATA=')+5;d,e=json.JSONDecoder().raw_decode(t[j:]);dump=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'));assert t[j:j+e]==dump(d)
for f,l in(('Refined','en'),('Zh-Home','zh')):do(d['pages'][f],l)
open(p,'w').write(t[:j]+dump(d)+t[j+e:])
