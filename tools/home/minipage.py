import re,json,os
exec(open('/home/claude/m/anim.py').read().split("import os\ndef fix")[0])
from importlib.machinery import SourceFileLoader as SF
INS=SF('inside_','/home/claude/m/inside.py').load_module();IN=INS.IN
CDN='https://cdn.jsdelivr.net/gh/macquarie688/macquarie-site@main/p/%s.webp'
raw=open('/home/claude/macquarie-site/mcsite.js').read();i0=raw.index('DATA=')+5;LIVE,_=json.JSONDecoder().raw_decode(raw[i0:])
un=lambda x:re.sub('§(\\d+)§',lambda m:LIVE['t'][int(m[1])],x)
BOOK='https://clinic.platomedical.com/book/ZHJtYWNxdWFyaWU=/f2dc5f38581047f8af4997bda239b086';B=lambda i:'/_blob/'+i
PH=dict(Brian='2c6a538d967f4702c7b846fe64548c8d',Varthini='d6b77c8ede43493ee4bd41198b558cd5',Caren='d5c7aebe2079e613f2eac3b9710a3c7f',Kia='519d9e45831e8cbf38a49bb1d629538f')
KEEP={'ha','hb','pt','pf','so','sl','bsk','bsd'}
def pre(p,b,c):   # give every class and keyframe its own name, so the pictures don't mix on one page
    for n in sorted(set(re.findall(r'@keyframes (\w+)',c)),key=len,reverse=True): c=re.sub(r'(@keyframes |animation:|animation-name:|infinite,)'+n+r'\b',r'\g<1>'+p+'_'+n,c)
    c=re.sub(r'\.([a-z][a-z0-9]*)(?=[{,.:])',lambda m:'.'+(m[1] if m[1] in KEEP else p+'-'+m[1]),c)
    b=re.sub(r'class="([^"]+)"',lambda m:'class="'+' '.join(x if x in KEEP else p+'-'+x for x in m[1].split())+'"',b)
    return b,c
ORDER=['desk','phone','drive','lift','gym','sleep'];BGC=['#dff0ea','#e4e6fb','#ffe9b8','#dff0ea','#fbe9ec','#e4e6fb']
TX=dict(
en=dict(lang='en',src='Special',h1='What did your back do today?',group='What your back did today',
 picks=[('Sat at a desk','Hunched at a screen since morning?','Stand up, roll your shoulders back and look out of a window. Do it now, we’ll wait.'),('Stared at my phone','Head down, scrolling again?','Bring the phone up to your eyes, not your eyes down to the phone.'),('Drove around','Stuck in traffic with a sore back?','Slide your seat closer and sit all the way back. Your lower back wants the support.'),('Carried things','Groceries, boxes, sleepy kids?','Bend your knees, keep it close to you and don’t twist while you lift.'),('Worked out','Went a bit too hard today?','Go lighter, squeeze your glutes and don’t lean back to get the weight up.'),('Slept badly','Woke up stiffer than you went to bed?','Your pillow should keep your head in line with your spine. Not up, not down.')],
 inn=[('Bulging disc',['A healthy disc: soft gel in the middle','You slouch, and the front gets squeezed','The disc bulges back, towards the nerve']),('Overstretched ligaments',['Head up: your neck ligaments relax','Head down: its weight pulls forward','Ligaments stretch tight like a rubber band']),('Squashed disc',['A healthy disc: full and springy','Hours of sitting, plus every bump','Water gets squeezed out, so less cushion']),('Slipped disc',['A healthy disc holds its gel inside','Round back, heavy box: pressure shoots up','The gel pushes out and hits the nerve']),('Compressed disc',['Standing tall: even load on the disc','You lean back: the load tips backwards','Squashed at the back, nerve pinched']),('Stuck neck joint',['Neck joints glide as you move','Pillow too high, neck bent all night','One joint gets stuck and the muscle tightens'])],
 lab=dict(desk=('Disc','Nerve'),drive=('Disc','Nerve'),lift=('Disc','Nerve'),phone=('Ligament','Bone'),gym=('Disc','Nerve'),sleep=('Joint','Muscle')),
 start=('Tap what you did today','We’ll zoom in and show you what happens inside your spine.','Your spine was there for all of it.','Pick what you did today and see what it does inside your back.'),stand='Cartoon of our chiropractor, standing with a smile',hint='Tap to look inside again.',going='Zooming into the spine…',credit='Spine model adapted from',see='Look inside',out='Zoom out',
 note='This shows what can happen. An examination shows what’s going on in yours.',cta='Still sore? First visit $68',was='Original price <s>$320</s>. You save $252.',
 act=['sits at a desk and slumps','bends over a phone','drives on a bumpy road','lifts a box with a round back','lifts dumbbells with an arched back','sleeps with the neck bent on a high pillow'],
 steps_h='Your first visit, step by step',steps=[('wave','Cartoon of our chiropractor waving hello','Come say hi','Tell us what hurts and how your days look. Bring any scans you have.','#fbe9ec'),('stretch','Cartoon of our chiropractor bending to touch his toes, then standing tall','We check how you move','Your spine and joints, right down to your knees and ankles.','#dff0ea'),('jump','Cartoon of our chiropractor jumping for joy','You leave with a plan','What we found, what we suggest and what it costs, before you decide.','#ffe9b8')],
 q_h='Real people. Real backs.',pat='patient',Q=[('Brian','Brian','“I’d already tried physio, clinics, even hospitals — this was the first thing that actually helped.”'),('Varthini','Varthini','“I could barely stand — the change after treatment was drastic.”'),('Caren','Caren','“I didn’t just feel less pain — I understood my body better.”'),('Kia Meng','Kia','“From the first visit, the problem was clearly identified.”')],
 t_h='Now meet the real ones',T=[('Dr Disney Seow','Chiropractor and founder','Trained at Macquarie University and founded Macquarie Chiropractic in 2018. Registered with AHPRA in Australia.','B.Sc.Chiro, M.Chiro. These are chiropractic qualifications, not medical or dental qualifications.','Dr Disney Seow, chiropractor'),('Dr Ayden Emir','Associate chiropractor','Trained at International Medical University. Registered in Malaysia. Helps patients understand their pain and how to manage it.','B.Sc.Chiro. This is a chiropractic qualification, not a medical or dental qualification.','Dr Ayden Emir, chiropractor')],
 end='Your back has waited long enough.',book='Book my first visit, $68',CL=['Tanjong Pagar','Ang Mo Kio','Serangoon'],addr='Addresses and opening hours',contact='/contact-us',run='Cartoon of our chiropractor out for a run',
 msg='Hi, I would like to book an appointment at {}.'),
zh=dict(lang='zh',src='Zh-Special',eq='Zh-Home',h1='今天，您的背都做了什么？',group='今天您的背做了什么',
 picks=[('久坐办公','从早上就弓着背看屏幕？','站起来，肩膀往后转几圈，看看窗外。现在就做，我们等您。'),('低头看手机','又在低头刷手机？','把手机举到眼前，别让脖子去迁就手机。'),('开车','堵在路上，腰又酸了？','座椅往前调，整个背靠住椅背，给腰一点支撑。'),('搬重物','买菜、搬箱子、抱孩子？','弯膝盖，东西贴近身体，搬的时候别扭腰。'),('健身','今天练过头了？','先减重量，收紧臀部和腹部，别靠腰往后仰来举。'),('没睡好','睡醒比睡前还僵？','枕头要让头和脊椎成一直线，不高也不低。')],
 inn=[('椎间盘膨出',['健康的椎间盘：中间是柔软的胶质','弓着背坐，前侧一直被挤压','椎间盘往后鼓，靠近神经']),('韧带过度拉伸',['抬头时，颈部韧带很放松','低头时，头的重量往前拉','韧带像橡皮筋一样被拉紧']),('椎间盘受压',['健康的椎间盘：饱满有弹性','坐上几个小时，再加一路颠簸','水分被挤出来，缓冲变少']),('椎间盘突出',['健康的椎间盘把胶质包在里面','弓背搬重物，压力猛增','胶质挤出来，压到神经']),('腰椎后侧受压',['站直时，椎间盘受力平均','腰往后仰，压力全压到后侧','椎间盘后侧被压扁，夹到神经']),('颈部小关节卡住',['活动时，颈部关节顺畅滑动','枕头太高，脖子弯了一整晚','一个小关节卡住，肌肉跟着绷紧'])],
 lab=dict(desk=('椎间盘','神经'),drive=('椎间盘','神经'),lift=('椎间盘','神经'),phone=('韧带','骨头'),gym=('椎间盘','神经'),sleep=('关节','肌肉')),
 start=('点一下您今天做了什么','我们放大给您看，脊椎里面发生了什么。','您做的每件事，脊椎都有份。','选一件您今天做过的事，看看背里面会怎么样。'),stand='我们脊椎治疗师的卡通形象，微笑站着',hint='点一下，再看看里面。',going='正在放大到脊椎里面……',credit='脊椎模型改编自',see='看看里面',out='缩小',
 note='画面说明可能发生的情况。检查之后，才知道您的背是怎么回事。',cta='还是不舒服？首次就诊 $68',was='原价 <s>$320</s>，省 $252。',
 act=['坐在桌前弯腰驼背','低头看手机','在颠簸的路上开车','弓着背搬箱子','腰往后仰举哑铃','枕头太高，弯着脖子睡觉'],
 steps_h='首次就诊，一步一步来',steps=[('wave','脊椎治疗师的卡通形象在挥手','来跟我们聊聊','告诉我们哪里不舒服、平时怎么过。有片子就带来。','#fbe9ec'),('stretch','脊椎治疗师的卡通形象弯腰摸脚尖，然后站直','检查您怎么活动','脊椎和关节，一直到膝盖和脚踝。','#dff0ea'),('jump','脊椎治疗师的卡通形象开心地跳起来','带着方案回家','先说明检查结果、建议和费用，再由您决定。','#ffe9b8')],
 q_h='真实的人，真实的背。',pat='患者',Q=[('Brian','Brian','“我试过物理治疗、诊所，甚至医院，这是第一个真正有帮助的方法。”'),('Varthini','Varthini','“我之前几乎站不起来，治疗后的变化非常大。”'),('Caren','Caren','“我不仅感觉疼痛减轻了，也更了解自己的身体。”'),('Kia Meng','Kia','“第一次就诊，就清楚找出了问题所在。”')],
 t_h='见见他们本人',T=[('Dr Disney Seow','脊椎治疗师、创始人','毕业于麦考瑞大学，2018 年创立迈钶瑞脊椎矫正诊所。在澳大利亚 AHPRA 注册。','B.Sc.Chiro, M.Chiro。以上为脊椎治疗专业资格，并非医科或牙科资格。','Dr Disney Seow，脊椎治疗师'),('Dr Ayden Emir','助理脊椎治疗师','毕业于国际医科大学，在马来西亚注册。帮助患者了解自己的疼痛，并学会如何应对。','B.Sc.Chiro。此为脊椎治疗专业资格，并非医科或牙科资格。','Dr Ayden Emir，脊椎治疗师')],
 end='别让您的背再等了。',book='预约首次就诊，$68',CL=['丹戎巴葛','宏茂桥','实龙岗'],addr='诊所地址和营业时间',contact='/zh/contact-us',run='脊椎治疗师的卡通形象在跑步',
 msg='您好，我想预约{}诊所。'))
from tr2 import TX2
from langs import tr,trjs,fonts as lfonts,TITLE,NAV
TX.update(TX2)
PHN=['6598235262','6591119880','6596898886']
def equip(H,FF,W,lh,cj,src):
    P_=LIVE['pages'][src];b=un(P_['b']);i=b.index('id="equipment"');i=b.rindex('<section',0,i);e=b[i:b.index('</section>',i)+10]
    a=e.index('<h2');z=e.index('</h2>',a);h2=e[e.index('>',a)+1:z]
    p0=e.index('<p',z);p1=e.index('</p>',p0);lead=e[e.index('>',p0)+1:p1]
    m0=e.index('<sc-if');m1=e.rindex('</sc-if>')+8;media=e[m0:m1].replace('border-radius: 4px; background: #ffffff; color: #a81e3a','border-radius: 22px; background: #ffffff; color: #a81e3a')
    return f'''<section id="equipment" style="background: #fbe9ec"><div style="{W}; padding-top: clamp(48px, 7vw, 96px); padding-bottom: clamp(48px, 7vw, 96px)"><div style="display: flex; flex-wrap: wrap; align-items: end; gap: 14px 48px; margin: 0 0 32px"><h2 style="margin: 0; flex: 1.3 1 340px; {H}; font-size: clamp({30 if cj else 36}px, {3.8 if cj else 4.6}vw, {50 if cj else 62}px); line-height: {lh}">{h2}</h2><p style="margin: 0; flex: 1 1 320px">{lead}</p></div>
<div style="display: flex; flex-wrap: wrap; gap: 24px 40px; align-items: center"><div class="gm" style="flex: 1.5 1 min(100%, 440px); min-width: 0; aspect-ratio: 3 / 2; scroll-margin: 16px; background: #571024; overflow: hidden; box-sizing: border-box; border: 3px solid #571024; border-radius: 26px">{media}</div>
<div style="flex: 1 1 320px; min-width: 0; display: flex; flex-direction: column; gap: 10px"><sc-for list="{{{{gear}}}}" as="g" hint-placeholder-count="5"><button type="button" onClick="{{{{g.pick}}}}" aria-pressed="{{{{g.on}}}}" style="display: block; width: 100%; box-sizing: border-box; padding: 13px 18px; border: 3px solid #571024; border-radius: 20px; background: {{{{g.bg}}}}; color: {{{{g.fg}}}}; text-align: left; font: 400 16px/1.4 {FF}; cursor: pointer"><span style="display: block; font-size: 19px; font-weight: 700; line-height: 1.25">{{{{g.name}}}}</span><sc-if value="{{{{g.on}}}}" hint-placeholder-val="{{{{ true }}}}"><span style="display: block; margin-top: 4px">{{{{g.text}}}}</span></sc-if></button></sc-for></div></div></div></section>'''
def gearjs(src):
    s=un(LIVE['pages'][src]['s']);G=s[s.index('const G = [')+10:];G=G[:G.index('\n];')+2];m=s[s.index('\npop() {')+1:s.index('\nsg() {')]
    lab=re.search(r"hillLabel: this\.state\.hillStill \? '([^']+)' : '([^']+)'",s)
    return G,m,lab[1],lab[2]
def eqcss():
    c=un(LIVE['pages']['Refined']['c']);out=[];keep=re.compile(r'\.(hdisc|hv\d?|hwet|har|hd|hdn|hup|hc\d?|lj|lc\d|lp|lw|lq|sa|sm|sd|sc\d|wa|wp|wt|z1c?|z2c?|zm|zd|s1|s2|s3|w[1-4]|sf|sk|fu|fl|fr|fx|fb|fk|fp|f[1-4])\b')
    for ln in c.split('\n'):
        if ln.startswith('@media(prefers-reduced-motion:no-pref'): out.append('@media(prefers-reduced-motion:no-preference){#mc .lc0{display:none}\n}')
        elif ln.startswith('@keyframes'): out.append(ln)
        elif ln.startswith('#mc') and keep.search(ln): out.append(ln if 'animation:none' not in ln else '@media(prefers-reduced-motion:reduce){'+ln+'\n}')
    return '#mc #equipment p a{color:#a81e3a}\n'+'\n'.join(out)
def build(l,live=True):
    INS.IMG=CDN if live else '/_blob/%s'
    t=TX[l];zh=l=='zh';cj=l in('zh','ta');TRL=(lambda x:tr(x,l)) if l in('ms','ta') else (lambda x:x);sp=un(LIVE['pages'][t['src']]['b']);css=[]
    head=sp[sp.index('<header'):sp.index('</header>')+9]
    # this is the home page: mark Home, and point the language link at the other home page
    cur='<a href="/special" aria-current="page"' if not zh else '<a href="/special?lang=zh" aria-current="page"'
    assert head.count(cur)==1;head=head.replace(cur,cur.replace(' aria-current="page"','')).replace('color: #a81e3a; text-decoration: none; font-weight: 500">'+('First visit' if not zh else '首次就诊'),'color: #2a2325; text-decoration: none">'+('First visit' if not zh else '首次就诊'))
    hm='<a href="/" style="display: inline-flex' if not zh else '<a href="/zh/home" style="display: inline-flex';assert head.count(hm)==1
    j=head.index(hm);k=head.index('</a>',j);seg=head[j:k].replace('" style="display','" aria-current="page" style="display',1).replace('color: #2a2325; text-decoration: none"','color: #a81e3a; text-decoration: none; font-weight: 500"');head=head[:j]+seg+head[k:]
    head=head.replace('href="/special?lang=zh" lang="zh"','href="/zh/home" lang="zh"') if not zh else head.replace('href="/special" lang="en"','href="/" lang="en"')
    head=TRL(head)
    HF="'Bricolage Grotesque', 'Archivo Black', Arial, sans-serif" if not zh else "'Noto Sans SC', 'PingFang SC', 'Microsoft YaHei', sans-serif"
    if l=='ta': HF="'Noto Sans Tamil', 'Tamil Sangam MN', sans-serif"
    H=f"font-family: {HF}; font-weight: {900 if cj else 800}; letter-spacing: {'0' if cj else '-0.035em'}"
    FF="'Fira Sans', 'Segoe UI', sans-serif" if not zh else "'Fira Sans', 'PingFang SC', 'Noto Sans SC', 'Microsoft YaHei', sans-serif"
    if l=='ta': FF="'Fira Sans', 'Noto Sans Tamil', 'Tamil Sangam MN', 'Segoe UI', sans-serif"
    W='max-width: 1240px; margin: 0 auto; padding-left: 20px; padding-right: 20px; box-sizing: border-box';lh={'zh':1.2,'ta':1.32}.get(l,1.02)
    def sc(k,label,wrap=''):
        b,c=pre(k,*[SC[k][0],SC[k][1].replace('.fl{animation:tw','.fl{animation:pu')+COM+'@keyframes pu{50%{opacity:.35}}']);css.append(c)
        return f'<svg role="img" aria-label="{label}" viewBox="0 0 600 400" style="display: block; width: 100%; height: auto">{b}</svg>'
    def ins(k,label):
        b,c=pre('in'+k,*IN[k](t['lab'][k]));css.append(c)
        return f'<svg role="img" aria-label="{label}" viewBox="0 0 600 400" style="display: block; width: 100%; height: auto">{b}</svg>'
    F_='{{ false }}'
    acts=''.join(f'<sc-if value="{{{{s{i}}}}}" hint-placeholder-val="{{{{ false }}}}">{sc("x"+k,t["act"][i])}</sc-if>' for i,k in enumerate(ORDER))
    acts=f'<sc-if value="{{{{idle}}}}" hint-placeholder-val="{{{{ true }}}}">{sc("xidle",t["stand"])}</sc-if>'+acts
    deep=''.join(f'<sc-if value="{{{{d{i}}}}}" hint-placeholder-val="{F_}">{ins(k,t["inn"][i][0]+". "+". ".join(t["inn"][i][1]) if not zh else t["inn"][i][0]+"。"+"。".join(t["inn"][i][1]))}</sc-if>' for i,k in enumerate(ORDER))
    wa=lambda i:'https://api.whatsapp.com/send?phone='+PHN[i]+'&text='+__import__('urllib.parse').parse.quote(t['msg'].format(t['CL'][i]))
    body=f'''<div class="{{{{who}}}}" style="font-family: {FF}; font-size: 18px; line-height: {1.7 if cj else 1.5}; color: #2a0a14; background: #ffffff; overflow-x: clip">
{head}
<main>
<section style="background: {{{{bg}}}}; transition: background-color .4s"><div class="hero" style="{W}; padding-top: clamp(24px, 3.6vw, 48px); padding-bottom: clamp(28px, 3.6vw, 52px); display: grid; grid-template-columns: minmax(0, 5fr) minmax(0, 7fr); gap: 22px clamp(24px, 3.6vw, 52px); align-items: center">
<div style="min-width: 0"><h1 style="margin: 0 0 22px; {H}; font-size: clamp({36 if cj else 40}px, {4.6 if cj else 5.2}vw, {60 if cj else 70}px); line-height: {lh}">{t['h1']}</h1>
<div role="group" aria-label="{t['group']}" style="display: flex; flex-wrap: wrap; gap: 10px"><sc-for list="{{{{picks}}}}" as="p" hint-placeholder-count="6"><button class="pk" type="button" onClick="{{{{p.pick}}}}" aria-pressed="{{{{p.on}}}}" style="min-height: 50px; padding: 0 19px; border: 3px solid #571024; border-radius: 25px; background: {{{{p.bg}}}}; color: {{{{p.fg}}}}; font: 600 18px {FF.replace(chr(34),chr(39))}; cursor: pointer">{{{{p.name}}}}</button></sc-for></div></div>
<div ref="{{{{stage}}}}" style="min-width: 0; scroll-margin: 12px 12px 86px"><div style="border: 3px solid #571024; border-radius: 26px; overflow: hidden; background: #ffffff">
<div style="position: relative; aspect-ratio: 3 / 2; overflow: hidden; background: {{{{soft}}}}"><div class="mini" style="position: absolute; left: 0; top: 0; width: 100%; height: 100%; transform-origin: {{{{ox}}}}% {{{{oy}}}}%; transform: scale({{{{sc}}}}); opacity: {{{{mo}}}}; transition: {{{{mt}}}}">{acts}</div>
<sc-if value="{{{{inn}}}}" hint-placeholder-val="{F_}"><div class="deep" style="position: absolute; left: 0; top: 0; width: 100%; height: 100%; clip-path: circle({{{{cr}}}}% at {{{{ox}}}}% {{{{oy}}}}%); transition: clip-path .8s cubic-bezier(.5, 0, .3, 1)">{deep}</div></sc-if></div>
<div class="cap" style="display: flex; align-items: center; justify-content: space-between; gap: 14px; min-height: 92px; padding: 12px 16px 12px 20px; box-sizing: border-box; border-top: 3px solid #571024"><div style="min-width: 0"><p style="margin: 0 0 2px; {H}; font-size: 23px; line-height: 1.15; letter-spacing: {'0' if cj else '-0.02em'}">{{{{title}}}}</p><p style="margin: 0; font-size: 17px; line-height: 1.35">{{{{line}}}}</p></div><sc-if value="{{{{chosen}}}}" hint-placeholder-val="{F_}"><button type="button" onClick="{{{{flip}}}}" style="flex: 0 0 auto; min-height: 48px; padding: 0 16px; border: 0; border-radius: 24px; background: #a81e3a; color: #ffffff; font: 600 16px {FF}; cursor: pointer">{{{{flipName}}}}</button></sc-if></div></div></div>
</div></section>
<section style="background: #571024; color: #ffffff"><div class="hero" style="{W}; padding-top: clamp(28px, 3.6vw, 48px); padding-bottom: clamp(28px, 3.6vw, 48px); display: grid; grid-template-columns: minmax(0, 1fr) auto; gap: 24px 48px; align-items: center"><div aria-live="polite" style="min-width: 0"><p style="margin: 0 0 8px; {H}; font-size: clamp(27px, 3vw, 40px); line-height: {1.3 if cj else 1.08}">{{{{ask}}}}</p><p style="margin: 0 0 10px; max-width: 36em; font-size: 20px; color: #f7dde2">{{{{tip}}}}</p><p style="margin: 0; max-width: 40em; font-size: 16px; color: #f0b9c4">{t['note']}</p><p style="margin: 6px 0 0; font-size: 13px; line-height: 1.4; color: #e3a3b0">{t['credit']} <a href="https://commons.wikimedia.org/wiki/File:Lumbar_vertebrae_-_close-up_-_lateral_view.png" style="color: #e3a3b0">BodyParts3D</a>, © DBCLS, <a href="https://creativecommons.org/licenses/by-sa/2.1/jp/deed.en" style="color: #e3a3b0">CC BY-SA 2.1 JP</a></p></div><div><a href="{BOOK}" style="display: inline-flex; align-items: center; min-height: 64px; padding: 0 30px; border-radius: 32px; background: #ffc93c; color: #2a0a14; font-size: 20px; font-weight: 700; text-decoration: none">{t['cta']}</a><p style="margin: 10px 0 0; font-size: 16px; color: #f7dde2">{t['was']}</p></div></div></section>
<section style="background: #ffffff"><div style="{W}; padding-top: clamp(48px, 7vw, 96px); padding-bottom: clamp(48px, 7vw, 96px)"><h2 style="margin: 0 0 32px; {H}; font-size: clamp({30 if cj else 36}px, {3.8 if cj else 4.6}vw, {50 if cj else 62}px); line-height: {lh}">{t['steps_h']}</h2><div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 280px), 1fr)); gap: 28px 24px">'''+''.join(f'<div style="min-width: 0"><div style="border-radius: 24px; overflow: hidden; background: {c}">{sc(k,a)}</div><h3 style="margin: 18px 0 6px; {H}; font-size: 27px; line-height: 1.15; letter-spacing: {"0" if cj else "-0.02em"}">{n}</h3><p style="margin: 0">{d}</p></div>' for k,a,n,d,c in t['steps'])+f'''</div></div></section>
'''+TRL(equip(H,FF,W,lh,cj,t.get('eq','Refined')))+f'''
<section style="background: #ffe9b8"><div style="{W}; padding-top: clamp(48px, 7vw, 96px); padding-bottom: clamp(48px, 7vw, 96px)"><h2 style="margin: 0 0 32px; {H}; font-size: clamp({30 if cj else 36}px, {3.8 if cj else 4.6}vw, {50 if cj else 62}px); line-height: {lh}">{t['q_h']}</h2><div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 420px), 1fr)); gap: 24px 32px">'''+''.join(f'<figure style="display: flex; align-items: center; gap: 20px; margin: 0"><img src="{B(PH[p])}" alt="" style="flex: 0 0 104px; width: 104px; height: 104px; box-sizing: border-box; border-radius: 50%; border: 4px solid #571024; object-fit: cover"><div style="min-width: 0"><blockquote style="margin: 0 0 4px; font-size: 21px; line-height: {1.5 if cj else 1.32}; font-weight: 600">{q}</blockquote><figcaption style="font-size: 16px">{n}{"，" if zh else ", "}{t["pat"]}</figcaption></div></figure>' for n,p,q in t['Q'])+f'''</div></div></section>
<section id="team" style="background: #dff0ea"><div style="{W}; padding-top: clamp(48px, 7vw, 96px); padding-bottom: clamp(48px, 7vw, 96px)"><h2 style="margin: 0 0 32px; {H}; font-size: clamp({30 if cj else 36}px, {3.8 if cj else 4.6}vw, {50 if cj else 62}px); line-height: {lh}">{t['t_h']}</h2><div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 420px), 1fr)); gap: 40px 32px">'''+''.join(f'<div style="min-width: 0"><img src="{B(im)}" alt="{alt}" style="display: block; width: 100%; aspect-ratio: 6 / 5; box-sizing: border-box; object-fit: cover; object-position: 50% {op}%; border-radius: 24px; border: 3px solid #571024"><h3 style="margin: 18px 0 0; {H}; font-size: 30px; line-height: 1.15; letter-spacing: {"0" if cj else "-0.02em"}">{n}</h3><p style="margin: 2px 0 10px; font-weight: 600; color: #a81e3a">{r}</p><p style="margin: 0 0 10px; max-width: 34em">{d}</p><p style="margin: 0; max-width: 38em; font-size: 15px">{qf}</p></div>' for (n,r,d,qf,alt),im,op in zip(t['T'],('475e94963576d3821c5a1a9c4b74ecdb','00a1eff9d0cabfaaf52a1c931b2b84ed'),(14,18)))+f'''</div></div></section>
<section id="clinics" style="background: #a81e3a; color: #ffffff"><div class="hero" style="{W}; padding-top: clamp(40px, 5vw, 72px); padding-bottom: clamp(40px, 5vw, 72px); display: grid; grid-template-columns: minmax(0, 5fr) minmax(0, 6fr); gap: 28px clamp(28px, 5vw, 72px); align-items: center"><div style="border-radius: 24px; overflow: hidden; background: #fbe9ec">{sc('run',t['run'])}</div><div style="min-width: 0"><h2 style="margin: 0 0 20px; {H}; font-size: clamp({32 if cj else 38}px, {4 if cj else 5}vw, {54 if cj else 68}px); line-height: {1.2 if cj else 1}">{t['end']}</h2><a href="{BOOK}" style="display: flex; align-items: center; justify-content: center; min-height: 68px; border-radius: 34px; background: #ffc93c; color: #2a0a14; font-size: 21px; font-weight: 700; text-decoration: none">{t['book']}</a><div style="display: flex; flex-wrap: wrap; gap: 10px; margin-top: 12px">'''+''.join(f'<a href="{wa(i)}" style="flex: 1 1 150px; display: flex; flex-direction: column; justify-content: center; align-items: center; min-height: 68px; border-radius: 34px; border: 2px solid #ffffff; box-sizing: border-box; color: #ffffff; font-size: 16px; line-height: 1.25; text-decoration: none"><strong>{n}</strong>WhatsApp</a>' for i,n in enumerate(t['CL']))+f'''</div><p style="margin: 10px 0 0"><a href="{t['contact']}" style="display: inline-flex; align-items: center; min-height: 48px; color: #ffffff; text-underline-offset: 5px">{t['addr']}</a></p></div></div></section>
</main>
<footer style="background: #571024; color: #ffffff"><div style="{W}; padding-top: 14px; padding-bottom: 14px; display: flex; flex-wrap: wrap; justify-content: space-between; gap: 4px 32px; font-size: 15px"><a href="mailto:admin@macquariechiropractic.com" style="display: inline-flex; align-items: center; min-height: 44px; color: #ffffff">admin@macquariechiropractic.com</a><a href="https://www.facebook.com/macquariechiropractic" style="display: inline-flex; align-items: center; min-height: 44px; color: #ffffff">Facebook</a><a href="https://instagram.com/macquariechiropractic" style="display: inline-flex; align-items: center; min-height: 44px; color: #ffffff">Instagram</a><span style="display: inline-flex; align-items: center; min-height: 44px">{ {'zh':'迈钶瑞脊椎矫正诊所，新加坡','ms':'Macquarie Chiropractic, Singapura','ta':'Macquarie Chiropractic, சிங்கப்பூர்'}.get(l,'Macquarie Chiropractic, Singapore')}</span></div></footer>
'''+TRL(sp[sp.index('<div class="bar"'):].replace('#request','#clinics'))
    C=un(LIVE['pages'][t['src']]['c'])
    page='#mc .mini>div>svg,#mc .mini>svg{animation:popin .38s cubic-bezier(.3,1.5,.5,1)}@keyframes popin{0%{transform:scale(.9);opacity:0}100%{transform:none;opacity:1}}\n'+C.replace('#mc a{color:#a81e3a}\n#mc a:hover{color:#571024}\n','')+'\n#mc .who0 .hb,#mc .who1 .ha,#mc.x{display:none}\n#mc .who1 .bsk{fill:#ffe3cd}\n#mc .who1 .bsd{fill:#f3c0a0}\n#mc .bar a[href="#clinics"]{color:#a81e3a}\n@media(max-width:480px){#mc .cap{min-height:130px!important}\n#mc .pk{font-size:17px!important;padding:0 14px!important}\n}\n@media(max-width:860px){#mc .hero{grid-template-columns:minmax(0,1fr)!important}\n}\n'.replace(',#mc.x','')
    svg='\n'.join(css)+'\n'+eqcss()+'\n@media(prefers-reduced-motion:reduce){svg,svg *{animation:none!important}}'
    P=[[*p,*n] for p,n in zip(t['picks'],t['inn'])]
    js='''class Component extends DCLogic {
constructor(p) {
super(p);
// Dr Disney and Dr Ayden swap at random hours; everyone sees the same one in the same hour
let h = Math.floor(Date.now() / 36e5) + 7919;
h = Math.imul(h ^ (h >>> 15), 0x2c1b3c6d); h = Math.imul(h ^ (h >>> 12), 0x297a2d39); h = (h ^ (h >>> 15)) >>> 0;
let who = h & 1;
try { const q = new URLSearchParams(location.search).get('mini'); if (q) who = q === 'ayden' ? 1 : 0; } catch (e) {}
this.state = { i: -1, on: true, inn: false, z: false, going: false, n: 0, who, gear: 4 };
this.T = [];
this.stage = (el) => { this.el = el; };
}
later(f, ms) { this.T.push(setTimeout(f, ms)); }
stop() { this.T.forEach(clearTimeout); this.T = []; }
still() { try { return matchMedia('(prefers-reduced-motion: reduce)').matches; } catch (e) { return false; } }
zoom(wait) {
const s = this.still();
this.later(() => this.setState({ inn: true, n: s ? 2 : 0 }), wait);
this.later(() => { this.setState({ z: true, going: false }); if (!s) this.steps(); }, wait + 60);
}
steps() {
this.setState({ n: 0 });
this.later(() => this.setState({ n: 1 }), 2000);
this.later(() => this.setState({ n: 2 }), 4300);
this.later(() => this.steps(), 9000);
}
pick(i) {
this.stop();
this.setState({ i, on: false, inn: false, z: false, going: true, n: 0 });
this.later(() => this.setState({ on: true }), 40);
this.zoom(this.still() ? 60 : 1700);
const r = this.el && this.el.getBoundingClientRect();
if (r && (r.bottom > innerHeight - (innerWidth > 760 ? 0 : 76) || r.top < 0)) this.el.scrollIntoView({ block: r.height > innerHeight ? 'start' : 'end', behavior: this.still() ? 'auto' : 'smooth' });
}
flip() {
if (!this.state.z) { this.pick(this.state.i); return; }
this.stop();
this.setState({ z: false, going: false });
this.later(() => this.setState({ inn: false }), 850);
}
componentDidMount() {
BONES.forEach((u) => { const m = new Image(); m.src = u; });
this.onTrk = (e) => {
const a = e.target && e.target.closest ? e.target.closest('a[href]') : null;
if (!a) return;
const h = a.href, name = /platomedical/.test(h) ? 'book_online_click' : /whatsapp/.test(h) ? 'whatsapp_click' : /^mailto:/.test(h) ? 'email_click' : '';
if (!name) return;
const c = { 98235262: 'Tanjong Pagar', 91119880: 'Ang Mo Kio', 96898886: 'Serangoon' }[(h.match(/65(\\d{8})/) || [])[1]] || '';
(window.dataLayer = window.dataLayer || []).push({ event: name, clinic: c, page_name: 'home_animated', page_language: 'LANG' });
};
document.addEventListener('click', this.onTrk, true);
}
GEARM
componentWillUnmount() { this.stop(); document.removeEventListener('click', this.onTrk, true); }
renderVals() {
const P = PICKS, O = SPOTS, C = COLS, S = START;
const { i, on, inn, z, going, n, who } = this.state;
const has = i >= 0, spot = has ? O[i] : [50, 50];
const v = { who: 'who' + who, stage: this.stage, inn, idle: !has, chosen: has, bg: has ? C[i] : '#dff0ea', soft: '#ffffff', ox: spot[0], oy: spot[1], sc: z ? 7 : 1, mo: z ? 0 : 1, cr: z ? 130 : 0,
mt: on ? 'transform .9s cubic-bezier(.5, 0, .3, 1), opacity .35s .45s' : 'none',
title: !has ? S[0] : z ? P[i][3] : P[i][0], line: !has ? S[1] : z ? P[i][4][n] : going ? GOING : HINT,
flip: () => this.flip(), flipName: z ? OUT : SEE, ask: has ? P[i][1] : S[2], tip: has ? P[i][2] : S[3],
picks: P.map((p, k) => ({ name: p[0], on: k === i, bg: k === i ? '#571024' : '#ffffff', fg: k === i ? '#ffffff' : '#571024', pick: () => this.pick(k) })) };
const G = GEARS, gr = this.state.gear, hs = this.state.hillStill;
Object.assign(v, { hillPlay: hs ? 'paused' : 'running', hillLabel: hs ? 'GPLAY' : 'GPAUSE', hillToggle: () => this.setState({ hillStill: !hs }), pop: () => this.pop(), popRef: this.popRef = this.popRef || ((el) => { this.popEl = el; }),
gear: [4, 0, 1, 2, 3].map((k) => ({ name: G[k][0], text: G[k][1], on: k === gr, bg: k === gr ? '#571024' : '#ffffff', fg: k === gr ? '#ffffff' : '#571024', pick: (e) => { this.setState({ gear: k }); const m = e && e.currentTarget && e.currentTarget.closest('section').querySelector('.gm'); if (m && innerWidth < 860) m.scrollIntoView({ block: 'start', behavior: this.still() ? 'auto' : 'smooth' }); } })) });
for (let k = 0; k < 5; k++) v['e' + k] = gr === k;
for (let k = 0; k < 6; k++) { v['s' + k] = on && i === k; v['d' + k] = i === k; }
return v;
}
}'''
    J=lambda x:json.dumps(x,ensure_ascii=False)
    G_,M_,pl_,pa_=gearjs(t.get('eq','Refined'));G_=trjs(G_,l) if l in('ms','ta') else G_;pl_,pa_=({'ms':('Main','Jeda'),'ta':('இயக்கு','நிறுத்து')}.get(l,(pl_,pa_)));js=js.replace('GEARM',M_).replace('GEARS',G_).replace('GPLAY',pl_).replace('GPAUSE',pa_)
    js=js.replace('PICKS',J(P)).replace('SPOTS',J([SPOT[k] for k in ORDER])).replace('COLS',J(BGC)).replace('START',J(t['start'])).replace('BONES',J([INS.IMG%x for x in INS.IDS[1:]])).replace('GOING',J(t['going'])).replace('HINT',J(t['hint'])).replace('OUT :',J(t['out'])+' :').replace(': SEE',': '+J(t['see'])).replace('LANG',l)
    fonts='https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Fira+Sans:wght@400;500;600;700&family='+('Noto+Sans+SC:wght@900' if zh else 'Bricolage+Grotesque:wght@800')+'&display=swap'
    if l in('ms','ta'): fonts=lfonts(fonts,l);page+=NAV+'\n'
    if l=='ta': body=body.replace("'Fira Sans', sans-serif","'Fira Sans', 'Noto Sans Tamil', sans-serif")
    if l=='ms': body=re.sub(r'font-size: clamp\((\d+)px, ([\d.]+)vw, (\d+)px\)',lambda m:f'font-size: clamp({int(m[1])*.9:.0f}px, {float(m[2])*.88:.2f}vw, {int(m[3])*.88:.0f}px)' if int(m[3])>=48 else m[0],body)
    return dict(t=TITLE['Refined'][l=='ta'] if l in('ms','ta') else LIVE['pages']['Zh-Home' if zh else 'Refined']['t'],l=l,f=fonts,c=page+svg,b=body,s=js)
if __name__=='__main__':
    os.makedirs('/home/claude/m/mini',exist_ok=True)
    import gzip
    from langs import page as lpage
    out={l:build(l) for l in('en','zh','ms','ta')}
    for l in('ms','ta'):
        for n,k in(('Refined','classic'),('Special','special'),('Contact','contact')): out[f'{l}-{k}']=lpage(LIVE,un,n,l)
    for k,p in out.items():
        hd=LIVE['base'];p['c']+='\n'+hd[hd.index('#mc header>a:first-child svg{flex'):]  # logo sizes travel with the page, so an older cached mcsite.js still fits
        s=json.dumps(p,ensure_ascii=False,separators=(',',':'));assert '\u00a7' not in s
        open(f'/home/claude/m/mini/{k}.json','w').write(s);print(k,len(s.encode()),len(gzip.compress(s.encode())))
