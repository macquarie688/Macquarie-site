"""Santa hats on every caricature until 31 Dec 2026 (midnight Singapore). Safe to run again."""
import re,json,glob,os,sys
O='stroke="#3d0a18" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"'
def hat(x0,x1,y,r):
    w=x1-x0;c=(x0+x1)/2
    return (f'<g transform="rotate({r} {c:.0f} {y})"><path d="M{x0+5} {y-6}C{x0+8} {y-44} {c-22:.0f} {y-60} {c+12:.0f} {y-59}C{x1-2} {y-57} {x1+20} {y-42} {x1+22} {y-18}C{x1+8} {y-34} {x1-4} {y-36} {x1-12} {y-34}C{x1-6} {y-24} {x1-6} {y-14} {x1-6} {y-6}Z" fill="#d7263d" {O}/>'
     f'<path d="M{c-22:.0f} {y-40}C{c-10:.0f} {y-50} {c+6:.0f} {y-52} {c+20:.0f} {y-49}" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".35"/>'
     f'<circle cx="{x1+22}" cy="{y-10}" r="13" fill="#fff" {O}/><rect x="{x0-3}" y="{y-15}" width="{w+6}" height="27" rx="13.500" fill="#fff" {O}/></g>')
HAT={'d':hat(-52,62,-119,-3),'y':hat(-54,68,-119,-3)}
def add(s): 
    s=re.sub(r'<g class="xhat">.*?<!--h--></g>','',s,flags=re.S)
    return re.sub(r'<use href="#mcf-([dy])-smile"/>',lambda m:m[0]+f'<g class="xhat">{HAT[m[1]]}<!--h--></g>',s)
END='Date.now() < Date.UTC(2026, 11, 31, 16)'
if __name__=='__main__':
    R='/home/claude/macquarie-site/'
    for l in('en','zh','ms','ta'):
        p=R+f'm/{l}.json';d=json.load(open(p));d['b']=add(d['b'])
        if '.xhat{' not in d['c']: d['c']+='\n#mc .xhat{display:none}#mc .xm .xhat{display:inline}'
        if 'xm' not in re.search(r"who: 'who'[^,]*",d['s'])[0]: d['s']=d['s'].replace("who: 'who' + who","who: 'who' + who + ("+END+" ? ' xm' : '')",1)
        open(p,'w').write(json.dumps(d,ensure_ascii=False,separators=(',',':')))
    for n in('Style-bony','Zh-Animated','Ms-Animated','Ta-Animated'):
        p=f'/home/claude/m/dn/project/{n}.dc.html';s=add(open(p).read())
        if '.xhat{' not in s: s=s.replace('</style>','.xhat{display:none}.xm .xhat{display:inline}\n</style>',1)
        if "? ' xm'" not in s: s=s.replace("who: 'who' + who","who: 'who' + who + ("+END+" ? ' xm' : '')",1)
        assert "? ' xm'" in s;open(p,'w').write(s)
    os.makedirs(R+'a/x',exist_ok=True)
    for f in glob.glob(R+'a/*.svg'):
        s=add(open(f).read());open(R+'a/x/'+os.path.basename(f),'w').write(s)
    print('ok',len(glob.glob(R+'a/x/*.svg')))
