"""Malay and Tamil versions of the main pages, made from the English ones."""
import re,json
from tr1 import T,J,SAME
IX={'ms':0,'ta':1}
def esc(s): return s.replace('&','&amp;') if '&' in s and '&amp;' not in s else s
def tr(b,l):
    i=IX[l]
    def tx(m):
        s=m[1];k=s.strip()
        if k in T: return '>'+s.replace(k,T[k][i])+'<'
        assert k in SAME or not k or re.fullmatch(r'(\{\{[^}]*\}\}\s*)+',k),k
        return m[0]
    b=re.sub(r'>([^<>]+)<',tx,b)
    b=re.sub(r'(aria-label|alt|title|placeholder)="([^"{}]+)"',lambda m:f'{m[1]}="{T[m[2]][i]}"' if m[2] in T else m[0],b)
    n=b.find('</header>')
    if l=='ms' and n>0: b=b[:n].replace('>Tempah sekarang<','>Tempah<')+b[n:]
    for u in('/','/special','/contact-us'): b=b.replace(f'href="{u}"',f'href="{u}?lang={l}"')
    return b
def trjs(s,l):
    i=IX[l]
    for a,*v in J:
        if v[i]: s=s.replace(a,v[i])
    sh={'ms':"['Isn', 'Sel', 'Rab', 'Kha', 'Jum', 'Sab', 'Ahd']",'ta':"['திங்', 'செவ்', 'புத', 'வியா', 'வெள்', 'சனி', 'ஞாயி']"}[l]
    s=s.replace('n.slice(0, 3)',sh+'[i]').replace('names[dow(d)].slice(0, 3)',sh+'[dow(d)]' if l=='ms' else 'names[dow(d)]')
    return s.replace("page_language: 'en'",f"page_language: '{l}'")
SERIF="'Cormorant Garamond', Georgia, serif";SANS="'Fira Sans', 'Segoe UI', sans-serif"
TAF='family=Noto+Sans+Tamil:wght@400;500;600;700;900&family=Noto+Serif+Tamil:wght@500;600'
def look(b,l,k=None):
    """longer words need smaller headings; Tamil letters also need taller lines and their own fonts"""
    k=k or {'ms':.86,'ta':.66}[l]
    def f(m):
        a,v,c=[float(x) for x in m.group(1,2,3)];lh=float(m[4])
        return f'font-size: clamp({a*k:.0f}px, {v*k:.2f}vw, {c*k:.0f}px); line-height: {max(lh,1.08) if l=="ms" else 1.34:g}' if c>=36 else m[0]
    b=re.sub(r'font-size: clamp\((\d+)px, ([\d.]+)vw, (\d+)px\); line-height: ([\d.]+)',f,b)
    if l=='ta':
        b=re.sub(r'letter-spacing: -[\d.]+em','letter-spacing: 0',b)
        b=b.replace(SERIF,"'Cormorant Garamond', 'Noto Serif Tamil', 'Tamil Sangam MN', Georgia, serif").replace("'Fira Sans', 'Segoe UI', sans-serif","'Fira Sans', 'Noto Sans Tamil', 'Tamil Sangam MN', 'Segoe UI', sans-serif").replace("'Fira Sans', sans-serif","'Fira Sans', 'Noto Sans Tamil', sans-serif")
        b=re.sub(r'(font-family: \'Cormorant Garamond\', \'Noto Serif Tamil\'[^;"]*; font-size: )(\d+)px(; line-height: )(1(?:\.\d+)?)\b',lambda m:f'{m[1]}{int(m[2])*.8:.0f}px{m[3]}1.35',b)
    return b
TITLE={'Refined':('Kiropraktor Singapura | Macquarie Chiropractic','சிங்கப்பூர் கைரோபிராக்டர் | Macquarie Chiropractic'),'Special':('Lawatan pertama $68 | Macquarie Chiropractic','முதல் வருகை $68 | Macquarie Chiropractic'),'Contact':('Klinik kami | Macquarie Chiropractic','எங்கள் மருந்தகங்கள் | Macquarie Chiropractic')}
NAV='\n@media(max-width:760px){#mc header nav{gap:0 8px!important;font-size:14px!important}\n#mc header nav .mclg a,#mc header nav .mclg span{font-size:17px}\n}'
def fonts(f,l): return f if l=='ms' else f.replace('&display=swap','&'+TAF+'&display=swap')
def page(LIVE,un,name,l):
    p=LIVE['pages'][name]
    return dict(t=TITLE[name][IX[l]],l=l,f=fonts(un(p['f']),l),c=un(p['c'])+NAV,b=look(tr(un(p['b']),l),l),s=trjs(un(p['s']),l))
