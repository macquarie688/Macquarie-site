"""Builds the clinic promo pages (/special-sbf, /special-amk, /special-srg) from the First visit, Contact and home pages.
Run from the repository root after changing prices, hours or wording on those pages:  python3 tools/clinics.py
English and Chinese go into mcsite.js; Malay and Tamil into m/ms-clinic.json and m/ta-clinic.json.
One page serves all three clinics: it reads the clinic from the address."""
import json,re
ALL='https://clinic.platomedical.com/book/ZHJtYWNxdWFyaWU=/f2dc5f38581047f8af4997bda239b086'
CODES=['OKOFL38','MdFrPsl','Piq35D4'] # Tanjong Pagar, Ang Mo Kio, Serangoon
SLUGS=['/special-sbf','/special-amk','/special-srg']
W={
'en':dict(h1='Neck, shoulder or back pain from desk work?',book='Book at {{name}}',sound='Sound like your workday?',items=['Your neck hurts more by the end of the day','Your head drifts towards the screen','Your shoulders round as you type','Your lower back aches after sitting'],clinic='{{name}} clinic',ask=('Choose a clinic, a day and a time.','Choose a day and a time.'),title="'$68 first visit, '+N+' | Macquarie Chiropractic Singapore'",t='First visit, $68 | Macquarie Chiropractic Singapore'),
'zh':dict(h1='久坐办公，颈肩腰背痛？',book='预约{{name}}',sound='您上班时也这样吗？',items=['一到下班，颈部更痛','头不知不觉往屏幕前倾','打字时肩膀往前缩','久坐之后下背酸痛'],clinic='{{name}}',ask=('选好诊所、日期和时段','选好日期和时段'),title="N+'，首次就诊 $68 | 迈钶瑞脊椎矫正诊所'",t=None),
'ms':dict(h1='Sakit leher, bahu atau belakang akibat kerja di meja?',book='Tempah di {{name}}',sound='Macam hari kerja anda?',items=['Leher makin sakit menjelang petang','Kepala makin condong ke arah skrin','Bahu membongkok ketika menaip','Pinggang lenguh selepas lama duduk'],clinic='Klinik {{name}}',ask=('Pilih klinik, hari dan masa.','Pilih hari dan masa.'),title="'Lawatan pertama $68, '+N+' | Macquarie Chiropractic'",t=None),
'ta':dict(h1='மேசை வேலையால் கழுத்து, தோள்பட்டை அல்லது முதுகு வலியா?',book='{{name}} முன்பதிவு',sound='உங்கள் வேலை நாளும் இப்படியா?',items=['மாலை நெருங்க நெருங்க கழுத்து வலி அதிகமாகிறது','தலை திரையை நோக்கி முன்னே சாய்கிறது','தட்டச்சு செய்யும்போது தோள்கள் முன்னே வளைகின்றன','நீண்ட நேரம் உட்கார்ந்த பிறகு கீழ் முதுகு வலிக்கிறது'],clinic='{{name}} மருந்தகம்',ask=('மருந்தகம், நாள், நேரம் ஆகியவற்றைத்','நாள், நேரம் ஆகியவற்றைத்'),title="'முதல் வருகை $68, '+N+' | Macquarie Chiropractic'",t=None)}
def one(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:90]); return s.replace(a,b)
def sub(s,a,b):
    r,n=re.subn(a,lambda m:b,s,flags=re.S); assert n==1,(n,a[:90]); return r
def grab(s,a):
    m=re.findall(a,s,re.S); assert len(m)>=1,a[:90]; return m[0]
def build(L,sp,co,ho):
    w=W[L]; b,s=sp['b'],sp['s']; cb,cs=co['b'],co['s']
    # ---- wording and links
    oldh1=grab(b,r'<h1[^>]*>(.*?)</h1>'); lead=grab(b,r'</h1>\s*<p[^>]*>(.*?)</p>')
    b=one(b,'>'+oldh1+'</h1>','>'+w['h1']+'</h1>'); b=one(b,'>'+lead+'</p>','>'+oldh1+('' if L=='zh' else ' ')+lead+'</p>')
    hero=re.search(r'<a href="#request"([^>]*)>([^<]*)</a><a href="'+re.escape(ALL)+r'"([^>]*)>[^<]*</a>',b)
    b=b.replace(hero[0],f'<a href="{{{{book}}}}"{hero[1]}>{w["book"]}</a><a href="#request"{hero[3]}>{hero[2]}</a>')
    b=b.replace(ALL,'{{book}}')
    cur=re.search(r'<a href="[^"]*" aria-current="page"[^>]*>',b)[0]
    b=one(b,cur,cur.replace(' aria-current="page"','').replace('color: #a81e3a','color: #2a2325').replace('; font-weight: 500',''))
    b=one(b,*w['ask'])
    b=sub(b,r'<div role="group" aria-label="[^"]*"><p[^>]*>[^<]*</p><div[^>]*><sc-for list="\{\{picks\}\}".*?</sc-for></div></div>\n','')
    H2=re.search(r'<h2 style="margin: 0 0 14px; ([^"]*)"',b)[1]; SER=re.search(r'font-family: [^;]*Garamond[^;]*',H2)[0]
    # ---- new sections
    li=''.join(f'<li style="flex: 1 1 230px; min-width: 0; padding-top: 16px; border-top: 1px solid #d3c6c9; {SER}; font-size: 27px; line-height: 1.18; font-weight: 600; text-wrap: balance">{x}</li>' for x in w['items'])
    sound=f'''<section style="background: #f4f1f0">
<div style="max-width: 1240px; margin: 0 auto; padding: clamp(44px, 6vw, 84px) 20px; box-sizing: border-box">
<h2 style="margin: 0 0 30px; {H2}">{w['sound']}</h2>
<ul style="margin: 0; padding: 0; list-style: none; display: flex; flex-wrap: wrap; gap: 22px 32px">{li}</ul>
</div>
</section>
'''
    call=grab(cb,r'<a href="\{\{c\.tel\}\}"[^>]*>([^<]*)</a>'); way=grab(cb,r'<a href="\{\{c\.map\}\}"[^>]*>([^<]*)</a>')
    LK='display: inline-flex; align-items: center; min-height: 48px; text-underline-offset: 5px'
    clinic=f'''<section id="clinic" style="background: #f4f1f0">
<div style="max-width: 1240px; margin: 0 auto; padding: clamp(48px, 7vw, 96px) 20px; box-sizing: border-box; display: flex; flex-wrap: wrap; gap: 36px 80px">
<div style="flex: 1 1 360px; min-width: 0; display: flex; flex-direction: column; align-items: flex-start; gap: 16px">
<h2 style="margin: 0; {H2}">{w['clinic']}</h2>
<p style="margin: 0; font-weight: 500; color: {{{{color}}}}">{{{{open}}}}</p>
<p style="margin: 0; max-width: 24em">{{{{a1}}}}<br>{{{{a2}}}}</p>
<a href="{{{{wa}}}}" style="display: inline-flex; align-items: center; justify-content: center; min-height: 54px; padding: 0 30px; border-radius: 4px; background: #a81e3a; color: #ffffff; font-weight: 600; text-decoration: none"><span>WhatsApp {{{{phone}}}}</span></a>
<div style="display: flex; flex-wrap: wrap; gap: 0 28px"><a href="{{{{tel}}}}" style="{LK}">{call}</a><a href="{{{{map}}}}" style="{LK}">{way}</a></div>
</div>
<div style="flex: 1 1 360px; min-width: 0"><div style="border-bottom: 1px solid #d3c6c9">
<sc-for list="{{{{week}}}}" as="d" hint-placeholder-count="7"><div style="display: flex; justify-content: space-between; gap: 16px; padding: 10px 0; border-top: 1px solid #d3c6c9; color: {{{{d.color}}}}; font-weight: {{{{d.weight}}}}"><span>{{{{d.name}}}}</span><span style="text-align: right">{{{{d.text}}}}</span></div></sc-for>
</div></div>
</div>
</section>
'''
    hb=ho['b']; sec=hb[hb.index('<section id="stories"'):]; sh=grab(sec,r'<h2[^>]*>(.*?)</h2>')
    cards=dict((m[2],m[0]) for m in re.finditer(r'<a href="#stories"( )data-vid="(\d)".*?</a>',hb,re.S)); assert len(cards)==4,cards.keys()
    card=''.join(sub(cards[k],r'order: \{\{s\d\}\}; flex: 0 0 min\(80%, 370px\)','flex: 1 0 min(78%, 270px)') for k in '2301')
    stories=f'''<section id="stories" style="max-width: 1240px; margin: 0 auto; padding: clamp(48px, 7vw, 96px) 20px; box-sizing: border-box">
<h2 style="margin: 0 0 30px; {H2}">{sh}</h2>
<div style="display: flex; gap: 24px; overflow-x: auto; scroll-snap-type: x mandatory; padding-bottom: 10px">{card}</div>
</section>
'''
    secs=[m.start() for m in re.finditer('<section',b)]; assert len(secs)==4 # hero, what you get, request, how it goes
    b=b[:secs[1]]+sound+b[secs[1]:secs[2]]+clinic+stories+b[secs[2]:]
    # ---- behaviour
    s=one(s,'clinic: 0, date',"clinic: Math.max(0, %s.indexOf(location.pathname.replace(/\\/+$/, ''))), date"%json.dumps(SLUGS).replace('"',"'"))
    s=one(s,"[1]] || ''","[1]] || ['Tanjong Pagar', 'Ang Mo Kio', 'Serangoon'][this.state.clinic]")
    s=one(s,"page_name: 'special'","page_name: location.pathname.slice(1)")
    s=one(s,'componentDidMount() {','componentDidMount() {\nconst N = this.base().data[this.state.clinic].name;\ndocument.title = '+w['title']+';')
    pick=lambda k:grab(cs,r'\n('+k+r': .*?),?\n(?:\w+: |\}|h|w)')
    closed=grab(cs,r"closed = '([^']*)'")
    info=f'''info() {{
const {{ PH, names, data, iso, dow, range, hours, wa }} = this.base();
const now = this.sg(), c = data[this.state.clinic], h = hours(c, now), hol = PH[iso(now)], closed = '{closed}';
return {{
name: c.name, a1: c.a1, a2: c.a2, phone: c.phone, book: '{ALL}/' + {json.dumps(CODES)}[this.state.clinic],
color: h.length ? '#a81e3a' : '#6e6265',
{pick('today').replace('today:','open:',1)},
{pick('wa')},
{pick('tel')},
{pick('map')},
{grab(cs,r'(week: [^\n]*)')}
}};
}}
'''
    s=one(s,'renderVals() {',info+'renderVals() {'); i=s.index('renderVals() {')
    s=s[:i]+one(s[i:],'return {\npicks:','return {\n...this.info(),\npicks:'); s=sub(s,r'\npicks: [^\n]*','')
    return dict(t=w['t'] or sp['t'],l=L,f=sp['f'],c=sp['c'],b=b,s=s)

src=open('mcsite.js').read(); i=src.index('DATA=')+5; D,e=json.JSONDecoder().raw_decode(src[i:])
dump=lambda d:json.dumps(d,ensure_ascii=False,separators=(',',':'))
assert json.loads(dump(D))==D and dump(D)==src[i:i+e],'mcsite.js data does not round-trip'
def full(p):
    p=dict(p)
    for k in 'cbs':
        while re.search(r'§\d+§',p[k]): p[k]=re.sub(r'§(\d+)§',lambda m:D['t'][int(m[1])],p[k])
    return p
tab=sorted(((x,n) for n,x in enumerate(D['t']) if '§' not in x and len(x)>12),key=lambda z:-len(z[0]))
def pack(p):
    p=dict(p)
    for k in 'cbs':
        for x,n in tab:
            if x in p[k]: p[k]=p[k].replace(x,'§%d§'%n)
    return p
for L,z in (('en',''),('zh','Zh-')):
    P=D['pages']; pg=build(L,full(P[z+'Special']),full(P[z+'Contact']),full(P['Zh-Home' if z else 'Refined']))
    k=pack(pg); assert full(k)==pg; P[z+'Clinic']=k
for x in SLUGS: D['routes'][x]='Clinic'
src=src[:i]+dump(D)+src[i+e:]
def rt(a,b):
    global src
    if b not in src: src=one(src,a,b)
rt("""q.get('lang')==='zh')key='Zh-Special';\n""","""q.get('lang')==='zh')key='Zh-Special';\nif(key==='Clinic'&&q.get('lang')==='zh')key='Zh-Clinic';\n""")
rt("Contact:LG+'-contact'}","Contact:LG+'-contact',Clinic:LG+'-clinic'}")
rt("Contact:2,'Zh-Contact':2}","Contact:2,'Zh-Contact':2,Clinic:3,'Zh-Clinic':3}")
rt("'/contact-us?lang=ta']][k]","'/contact-us?lang=ta'],[path,path+'?lang=zh',path+'?lang=ms',path+'?lang=ta']][k]")
open('mcsite.js','w').write(src)
for L in ('ms','ta'):
    r=lambda n:json.load(open(f'm/{L}-{n}.json')); json.dump(build(L,r('special'),r('contact'),r('classic')),open(f'm/{L}-clinic.json','w'),ensure_ascii=False,separators=(',',':'))
print('ok',len(src))
