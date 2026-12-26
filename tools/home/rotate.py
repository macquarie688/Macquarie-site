"""Puts the ten activities at the bottom of the animated home page; the scene changes every 15 minutes. ?act=skiing shows one."""
import sys,re,json
sys.path.insert(0,'/home/claude/macquarie-site/tools/home');sys.path.insert(0,'/home/claude/m')
import sports as Z
import swapfaces as F
from hats import add as hatadd
src=open('/home/claude/m/minipage.py').read();exec(re.search(r'^KEEP=.*$',src,re.M)[0]);exec(re.search(r'^def pre\(.*?(?=^\S)',src,re.S|re.M)[0])
R='/home/claude/macquarie-site/'
def build(l):
    h=css=''
    for i,k in enumerate(Z.ORDER):
        b,c=pre('z'+k,Z.SC[k][0],Z.fix(Z.SC[k][1])+Z.COM)
        F.used=set();F.log=[];b=hatadd(F.heads(b));css+=F.css(c)+'\n'
        h+=f'<sc-if value="{{{{a{i}}}}}" hint-placeholder-val="{{{{ {"true" if i==0 else "false"} }}}}"><svg role="img" aria-label="{Z.LABEL[l].format(Z.WHAT[l][i])}" viewBox="0 0 600 400" style="display: block; width: 100%; height: auto">{b}</svg></sc-if>'
    return h,css.strip()
JS='''/* activities: a new one every 15 minutes */
const ACTS = %s;
const actNow = () => { try { const q = ACTS.indexOf(new URLSearchParams(location.search).get('act')); if (q >= 0) return q; } catch (e) {} return Math.floor(Date.now() / 9e5) %% ACTS.length; };
const actVals = Component.prototype.renderVals, actMount = Component.prototype.componentDidMount;
Component.prototype.renderVals = function () { const v = actVals.call(this), k = actNow(); this.act = k; ACTS.forEach((_, i) => { v['a' + i] = i === k; }); return v; };
Component.prototype.componentDidMount = function () { if (actMount) actMount.call(this); setInterval(() => { if (actNow() !== this.act) this.setState({}); }, 15000); };
'''%json.dumps(Z.ORDER)
def swap(s,l):
    i=s.index('id="clinics"');h,css=build(l)
    old=s.find('<sc-if value="{{a0}}"',i)
    if old>=0: a=old;z=s.index('</svg></sc-if>',s.index('<sc-if value="{{a9}}"',i))+len('</svg></sc-if>')
    else: a=s.index('<svg role="img"',i);z=s.index('</svg>',a)+6
    return s[:a]+h+s[z:],css
def clean(c): return '\n'.join(x for x in c.split('\n') if not re.match(r'\.(run|z(?:'+'|'.join(Z.ORDER)+r'))-',x) and not x.startswith('/*acts*/'))
if __name__=='__main__':
    for l,n in(('en','Style-bony'),('zh','Zh-Animated'),('ms','Ms-Animated'),('ta','Ta-Animated')):
        p=R+f'm/{l}.json';d=json.load(open(p));d['b'],css=swap(d['b'],l);d['c']=clean(d['c'])+'\n'+css
        if 'const ACTS' not in d['s']: d['s']=d['s'].rstrip()+'\n'+JS
        open(p,'w').write(json.dumps(d,ensure_ascii=False,separators=(',',':')))
        p=f'/home/claude/m/dn/project/{n}.dc.html';s=open(p).read();s,css=swap(s,l)
        a,z=s.index('<style>')+7,s.index('</style>');s=s[:a]+clean(s[a:z]).rstrip()+'\n'+css+'\n'+s[z:]
        if 'const ACTS' not in s: j=s.rindex('</script>');s=s[:j].rstrip()+'\n'+JS+s[j:]
        open(p,'w').write(s);need=set(re.findall(r'href="#(mcf-[\w-]+)"',d['b']))-set(re.findall(r'id="(mcf-[\w-]+)"',d['b']));print(l,len(json.dumps(d)),len(s),'missing',need)
