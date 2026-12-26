"""Refresh the face pictures already inside m/*.json and a/*.svg from faces/faces.json (after a touch-up)."""
import re,json,glob,os
F=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/faces/faces.json'))
for f in ['m/en.json','m/zh.json','m/ms.json','m/ta.json']+glob.glob('a/*.svg'):
    s=open(f,encoding='utf-8').read()
    t,n=re.subn(r'(id=\\?"mcf-([dy])-(\w+)\\?"[^>]*?base64,)[A-Za-z0-9+/=]+',lambda m:m[1]+F[m[2]]['img'][m[3]],s)
    assert n;open(f,'w',encoding='utf-8').write(t);print(f,n,t!=s)
