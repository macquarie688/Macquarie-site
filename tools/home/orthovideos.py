"""Adds the three orthotic videos to Tradition x Technology (all home pages, live files and design copies).
python3 orthovideos.py live SHA   |  python3 orthovideos.py design"""
import json,re,sys
R='/home/claude/macquarie-site/';DP='/home/claude/m/dn/project/'
T={'en':[('Neck and low back orthotics','Lie back on two orthotics at once: one for the curve in your neck, one for the curve in your low back.'),
 ('Lumbar scoliosis orthotic','Lie on your side, curve side down, while the orthotic eases your lower spine towards straight.'),
 ('Thoracic scoliosis orthotic','The same idea, shaped for a curve in the middle of your back.')],
'zh':[('颈椎和腰椎矫形枕','同时躺在两个矫形枕上：一个托住颈椎的弧度，一个托住腰椎的弧度。'),
 ('腰椎侧弯矫形垫','侧躺，弯曲的一侧朝下，让矫形垫把腰椎慢慢推向笔直。'),
 ('胸椎侧弯矫形垫','同样的原理，专为背部中段的弯曲而设计。')],
'ms':[('Ortotik leher dan pinggang','Baring di atas dua ortotik serentak: satu untuk lengkung leher, satu untuk lengkung pinggang anda.'),
 ('Ortotik skoliosis lumbar','Baring mengiring dengan bahagian lengkung di bawah, sementara ortotik menolak bahagian bawah tulang belakang ke arah lurus.'),
 ('Ortotik skoliosis torasik','Prinsip yang sama, dibentuk untuk lengkung di bahagian tengah belakang anda.')],
'ta':[('கழுத்து மற்றும் கீழ் முதுகு ஆதரவு','ஒரே நேரத்தில் இரண்டு ஆதரவுகளில் படுங்கள்: ஒன்று கழுத்தின் வளைவுக்கு, மற்றொன்று கீழ் முதுகின் வளைவுக்கு.'),
 ('கீழ் முதுகு வளைவு (ஸ்கோலியோசிஸ்) ஆதரவு','வளைந்த பக்கம் கீழே இருக்கப் பக்கவாட்டில் படுங்கள். இந்த ஆதரவு கீழ் முதுகெலும்பை நேராக்கும் திசையில் மெதுவாகத் தள்ளுகிறது.'),
 ('மார்பு முதுகு வளைவு (ஸ்கோலியோசிஸ்) ஆதரவு','அதே முறை, முதுகின் நடுப்பகுதி வளைவுக்கு ஏற்ற வடிவில்.')]}
N=('neck-back','lumbar','thoracic')
VID="vidRef: this.vidRef = this.vidRef || ((el) => { this.vidEl = el; if (!el) return; el.muted = true; el.loop = true; el.playsInline = true; el.setAttribute('playsinline', ''); if (!matchMedia('(prefers-reduced-motion: reduce)').matches) { const p = el.play(); if (p && p.catch) p.catch(() => {}); } }), popRef: this.popRef ="
def sub(s,x,y,n=1):
    assert s.count(x)==n,(s.count(x),x);return s.replace(x,y)
def code(s):
    """the script part that picks what is shown"""
    s=sub(s,'popRef: this.popRef =',VID);s=sub(s,'gear: [4, 0, 1, 2, 3].map','gear: [4, 0, 1, 2, 3, 5, 6, 7].map')
    if "v['e' + k]" in s: return sub(s,"for (let k = 0; k < 5; k++) v['e' + k]","for (let k = 0; k < 8; k++) v['e' + k]")
    s=sub(s,'e4: gear === 4,','e4: gear === 4, e5: gear === 5, e6: gear === 6, e7: gear === 7,')
    return sub(s,'pick: () => this.setState({ gear: i })',"pick: () => { this.setState({ gear: i }); if (i > 4 && innerWidth < 860) setTimeout(() => { if (this.vidEl) this.vidEl.scrollIntoView({ block: 'center', behavior: 'smooth' }); }, 60); }")
def names(s,l):
    a=s.index('const G = [');e=s.index('\n]',a);return s[:e]+''.join(',\n'+json.dumps(list(t),ensure_ascii=False) for t in T[l])+s[e:]
def body(b,l,url):
    assert 'vidRef' not in b,'already added'
    i=b.index('<sc-if value="{{e3}}"');k=b.index('list="{{gear}}"',i);j=b.rindex('</sc-if>',i,k)+8
    v=''.join(f'<sc-if value="{{{{e{5+n}}}}}" hint-placeholder-val="{{{{ false }}}}"><video src="{url(N[n],"mp4")}" poster="{url(N[n],"jpg")}" controls="controls" preload="metadata" ref="{{{{vidRef}}}}" aria-label="{T[l][n][0]}" style="display: block; width: 100%; height: 100%; object-fit: contain; background: #571024"></video></sc-if>' for n in range(3))
    return re.sub(r'(list="\{\{gear\}\}" as="g" hint-placeholder-count=")\d"',r'\g<1>8"',b[:j]+v+b[j:])
def add(b,s,l,url): return body(b,l,url),code(names(s,l))
if __name__=='__main__':
    if sys.argv[1]=='design':
        ids=json.load(open(sys.argv[2])) if len(sys.argv)>2 else None
        for l,fs in {'en':('Refined','Style-bony'),'zh':('Zh-Home','Zh-Animated'),'ms':('Ms-Home','Ms-Animated'),'ta':('Ta-Home','Ta-Animated')}.items():
            for f in fs:
                t=open(DP+f+'.dc.html').read();i=t.index('<script',t.index('list="{{gear}}"'));b,s=add(t[:i],t[i:],l,lambda n,e:ids[f'{n}-{l}.{e}']);open(DP+f+'.dc.html','w').write(b+s);print(f)
    else:
        U=lambda l:(lambda n,e:f'https://cdn.jsdelivr.net/gh/macquarie688/macquarie-site@{sys.argv[2]}/a/o-{n}-{l}.{e}')
        for f,l in (('en','en'),('zh','zh'),('ms','ms'),('ta','ta'),('ms-classic','ms'),('ta-classic','ta')):
            p=R+f'm/{f}.json';raw=open(p).read();d=json.loads(raw);d['b'],d['s']=add(d['b'],d['s'],l,U(l));open(p,'w').write(json.dumps(d,ensure_ascii=False,separators=(',',':') if '": ' not in raw[:20] else None));print(f)
        p=R+'mcsite.js';t=open(p).read();j=t.index('DATA=')+5;d,e=json.JSONDecoder().raw_decode(t[j:])
        old=t[j:j+e];sp=(',',':') if old==json.dumps(d,ensure_ascii=False,separators=(',',':')) else None;asc=False
        if sp is None:
            for asc in(True,False):
                for q in((',',':'),(', ',': ')):
                    if json.dumps(d,ensure_ascii=asc,separators=q)==old:sp=q;break
                if sp:break
        assert sp or print('json style differs')
        print('style',sp,asc,type(d['pages']['Refined']),list(d['pages']['Refined'])if isinstance(d['pages']['Refined'],dict) else str(d['pages']['Refined'])[:80])
        for f,l in(('Refined','en'),('Zh-Home','zh')):
            g=d['pages'][f];g['b']=body(g['b'],l,U(l));g['s']=names(g['s'],l)
        ix=[i for i,x in enumerate(d['t']) if 'popRef: this.popRef' in x or 'gear: [4, 0' in x];print(ix)
        J='\x00';u=code(J.join(d['t'][i] for i in ix)).split(J)
        for i,x in zip(ix,u):d['t'][i]=x
        n=json.dumps(d,ensure_ascii=asc,separators=sp or (',',':'));open(p,'w').write(t[:j]+n+t[j+e:])
