"""One spinal level, side view and view from above. Own drawing."""
I='#3d0a18';CA='#46b9e6'
_n=[0]
def bone(d,g='b1'):
    _n[0]+=1;c=f'bc{_n[0]}'
    return (f'<clipPath id="{c}"><path d="{d}"/></clipPath><path d="{d}" fill="url(#{g})"/><g clip-path="url(#{c})"><path d="{d}" fill="none" stroke="#a87b3c" stroke-width="26" opacity=".32" transform="translate(-5,-7)" filter="url(#sf)"/><path d="{d}" fill="none" stroke="#fff" stroke-width="16" opacity=".75" transform="translate(5,6)" filter="url(#sf)"/></g><path d="{d}" fill="none" stroke="{I}" stroke-width="4.500" stroke-linejoin="round"/>')
DEF='<defs><filter id="sf" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="5"/></filter><linearGradient id="b1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff3d0"/><stop offset="1" stop-color="#e6cc93"/></linearGradient><linearGradient id="b2" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f6e2b4"/><stop offset="1" stop-color="#d3b273"/></linearGradient><radialGradient id="ge"><stop offset="0" stop-color="#e6f8ff"/><stop offset="1" stop-color="#9ddcf3"/></radialGradient></defs>'
V='M22 -52Q110 -43 196 -53Q206 -52 202 -40Q190 0 202 40Q206 53 196 53Q110 45 22 53Q13 52 17 40Q25 20 23 4Q10 -7 -8 -3Q-32 3 -46 24Q-62 44 -70 62Q-74 90 -82 110Q-94 126 -110 112Q-122 92 -118 64Q-116 48 -124 42Q-154 62 -198 68Q-228 66 -228 38Q-228 8 -198 4Q-152 4 -116 -8Q-88 -12 -74 -26Q-66 -38 -64 -50L-52 -92Q-44 -112 -28 -102Q-13 -86 -15 -58Q-9 -44 8 -43Q18 -43 17 -46Q15 -52 22 -52Z'
ln=lambda d,c,w:f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def pin(x,y,t,tx,ty):
    return ln(f'M{x} {y}L{tx} {ty}',I,5)+f'<circle cx="{tx}" cy="{ty}" r="7" fill="{I}" stroke="#fff" stroke-width="3"/><circle cx="{x}" cy="{y}" r="23" fill="{I}" stroke="#fff" stroke-width="5"/><text x="{x}" y="{y+10}" text-anchor="middle" font-family="Fira Sans" font-weight="800" font-size="29" fill="#fff">{t}</text>'
def side():
    tp=lambda y:f'<ellipse cx="-34" cy="{y-24}" rx="21" ry="15" fill="#fff6dc" stroke="{I}" stroke-width="4" transform="rotate(-14 -34 {y-24})"/>'
    S=155
    disc=f'<path d="M20 48H200Q216 78 200 107H20Q6 78 20 48Z" fill="#e58a90" stroke="{I}" stroke-width="4.500"/>'+''.join(f'<path d="M{x} 58Q{x+k} 78 {x} 98" fill="none" stroke="#b55f69" stroke-width="4" stroke-linecap="round"/>' for x,k in((34,-8),(47,-7),(174,7),(187,8)))+f'<ellipse cx="110" cy="78" rx="50" ry="17" fill="url(#ge)" stroke="#3f9dc4" stroke-width="4"/>'
    nerve=ln('M4 -330Q0 60 6 520',I,27)+ln('M4 -330Q0 60 6 520','#ffc84a',19)
    j='M-60 57Q-66 88 -76 116'
    joint=ln(j,'#46b9e655',44)+ln(j,I,21)+ln(j,CA,13)+ln('M-61 62Q-64 76 -67 88','#d9f4ff',4)
    return DEF+nerve+disc+f'<g transform="translate(0,{S})">{bone(V)}</g>'+bone(V)+tp(0)+tp(S)+joint+pin(158,-88,'1',150,72)*0+pin(110,176-20,'1',110,82)+pin(-150,128,'2',-72,96)
def top():
    m=lambda x:x+f'<g transform="scale(-1,1)">{x}</g>'
    body='M0 -48Q-44 -40 -84 -56Q-134 -84 -128 -140Q-112 -214 0 -216Q112 -214 128 -140Q134 -84 84 -56Q44 -40 0 -48Z'
    ring='M60 -66Q54 -30 58 -8Q58 8 70 14Q96 26 108 58Q112 76 126 68Q144 52 138 26Q172 18 212 26Q232 22 224 4Q182 -20 134 -26Q118 -38 114 -72Z'
    arch='M0 62Q22 46 40 22Q48 10 58 26Q82 38 92 64Q98 86 82 95Q54 100 34 113Q19 124 17 160Q19 196 14 210Q0 224 -14 210Q-19 196 -17 160Q-19 124 -34 113Q-54 100 -82 95Q-98 86 -92 64Q-82 38 -58 26Q-48 10 -40 22Q-22 46 0 62Z'
    disc=lambda k,f,w=4,c='#b55f69':f'<path d="{body}" transform="translate(0,-132) scale({k}) translate(0,132)" fill="{f}" stroke="{c}" stroke-width="{w}"/>'
    j='M62 19Q90 31 101 66'
    joint=ln(j,'#46b9e655',40)+ln(j,I,20)+ln(j,CA,12)
    dura=f'<ellipse cx="0" cy="-8" rx="38" ry="27" fill="#fff0c2" stroke="{I}" stroke-width="4"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="5.500" fill="#ffc02e" stroke="#a87412" stroke-width="2"/>' for x,y in((-20,-14),(-7,-18),(7,-18),(20,-14),(-24,0),(-10,-3),(10,-3),(24,0),(-14,10),(0,11),(14,10)))
    return DEF+m(bone(ring,'b2'))+disc(1,'#e58a90',4.5,I)+disc(.86,'none')+disc(.73,'none')+disc(.6,'none')+f'<path d="{body}" transform="translate(0,-132) scale(.47) translate(0,132)" fill="url(#ge)" stroke="#3f9dc4" stroke-width="8"/>'+dura+bone(arch)+m(joint)+pin(178,-190,'1',70,-128)+pin(-172,112,'2',-90,44)+pin(172,112,'3',90,44)
CSS=""".vw{display:grid;grid-template-columns:1fr 1fr;gap:20px}.vw div{background:#fff;border:7px solid #3d0a18;border-radius:40px;overflow:hidden;position:relative;height:580px;display:flex;align-items:center;padding-top:56px}.vw svg{width:100%;display:block;overflow:visible}.two b{white-space:nowrap;font-size:45px!important}.vw u{position:absolute;top:0;left:0;right:0;background:#3d0a18;color:#fff;text-decoration:none;font-weight:700;font-size:38px;text-align:center;padding:8px 0 14px}.vw em{position:absolute;bottom:16px;font-style:normal;font-size:30px;font-weight:600;color:#8a6670}.two i{display:inline-block;width:48px;height:48px;border-radius:50%;background:#3d0a18;color:#fff;font:800 29px/48px 'Fira Sans';text-align:center;margin-right:8px;vertical-align:4px}"""
