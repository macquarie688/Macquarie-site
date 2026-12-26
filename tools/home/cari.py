# The caricature: big heads drawn from the profile photos + the body from Dr Disney's own sketch.
import math
INK,HOT,RED='#3d0f1c','#ff2347','#a81e3a'
SHIRT,SHADE,PANT,GOLD='#ffffff','#e6e1ec','#1f1b20','#c98a2b'
SHOE,SOLE='#2c262a','#8f8288'
SK=('#ffe2cb','#ffe3cd');SD=('#f3be9d','#f3c0a0');BSK,BSD='#ffe2cc','#f3be9e';LN=('#c98768','#cb8b6c');LIP=('#d98a78','#e4958a')
def G(t,inner,cls=''): return f'<g transform="{t}">'+(f'<g class="{cls}">{inner}</g>' if cls else inner)+'</g>'
def P(d,fill='none',s=INK,w=4,x=''): return f'<path d="{d}" fill="{fill}"'+(f' stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' if s else '')+f'{x}/>'
# ---- faces. Origin = chin; the head looks a little to the left, as in the photos.
def eyes(kind,t):
    L,R=((-20,-64),(16,-66)) if t==0 else ((-22,-67),(14,-68));w=4;D='#1d1210'
    lid=LN[t]
    if kind=='shut': e=P(f'M{L[0]-9} {L[1]}q8 7 17 0M{R[0]-9} {R[1]}q9 7 18 0',s=D,w=w)
    elif kind=='happy': e=P(f'M{L[0]-9} {L[1]+3}q8 -10 17 0M{R[0]-9} {R[1]+3}q9 -10 18 0',s=D,w=w)
    elif kind=='ouch': e=P(f'M{L[0]-7} {L[1]-6}l12 6l-12 6M{R[0]+8} {R[1]-6}l-13 6l13 6',s=D,w=w)
    else:
        h=8.5 if t==0 else 10
        e='<g class="blink">'+''.join(f'<path d="M{x-11} {y+2}Q{x-2} {y-h} {x+11} {y}Q{x+1} {y+7} {x-11} {y+2}Z" fill="#fff"/><circle cx="{x}" cy="{y-.6}" r="{5.6 if t==0 else 6}" fill="{"#2b1712" if t==0 else "#3c2418"}"/><circle cx="{x-2}" cy="{y-1.4}" r="1.900" fill="#fff"/>'+P(f'M{x-11.5} {y+2.5}Q{x-2} {y-h-1.2} {x+12} {y-.6}',s=D,w=3.6 if t==0 else 4) for x,y in(L,R))+('' if t==0 else P(f'M{L[0]-9} {L[1]-8}q9 -6 18 -1M{R[0]-9} {R[1]-9}q9 -5 19 1',s=lid,w=2.2))+'</g>'
    up=-3 if kind=='wow' else 0
    if t==0: b=P('M-35 -84L-12 -80M28 -88L6 -82',s=D,w=4.6) if kind=='ouch' else f'<path d="M-37 {-81+up}Q-27 {-91+up} -11 {-87+up}Q-10 {-85+up} -11 {-83+up}Q-25 {-86+up} -37 {-81+up}Z M5 {-84+up}Q4 {-87+up} 6 {-89+up}Q20 {-94+up} 32 {-83+up}Q19 {-89+up} 5 {-84+up}Z" fill="{D}" stroke="{D}" stroke-width="1.600" stroke-linejoin="round"/>'
    else: b=P('M-37 -86L-12 -79M28 -87L4 -80',s=D,w=6.8) if kind=='ouch' else f'<path d="M-40 {-82+up}Q-29 {-91+up} -11 {-88+up}L-10 {-82+up}Q-26 {-85+up} -40 {-82+up}Z M2 {-83+up}L3 {-89+up}Q18 {-93+up} 33 {-83+up}Q18 {-87+up} 2 {-83+up}Z" fill="{D}" stroke="{D}" stroke-width="2.400" stroke-linejoin="round"/>'
    if kind=='shut': m=P('M-13 -26q9 6 19 -1',w=3.6)+P('M-8 -18q5 3 10 0',s=LIP[t],w=3)
    elif kind=='ouch': m=P('M-21 -23q5 -10 10 -2t10 -1t10 -2t7 -1',w=4)
    else:
        o=4 if kind in('happy','wow') else 0
        if t==0:   # wide, thin-lipped
            m=(P(f'M-12 {-12.5+o}Q-1 {-9+o} 10 {-13+o}',s=LIP[0],w=3)
              +P(f'M-22 -32C-11 -28 7 -28 18 -34C16 {-22+o} 8 {-16.5+o} -2 {-16.5+o}C-12 {-16.5+o} -20 {-22+o} -22 -32Z','#7d1a2e',w=3.2)
              +f'<path d="M-19.500 -30C-10 -26.500 7 -26.500 15.800 -31.500C14 -25 7 {-20.5+o*.5} -2 {-20.5+o*.5}C-11 {-20.5+o*.5} -17.500 -24.500 -19.500 -30Z" fill="#fff"/>'
              +P('M-26 -39C-30 -34 -30 -30 -27 -26M23 -41C28 -37 28 -31 25 -28',s=LN[0],w=2.2))
        else:      # smaller, fuller lower lip
            m=(f'<path d="M-14 {-20+o}C-11 {-12+o} -7 {-10.5+o} -2 {-10.5+o}C4 {-10.5+o} 8 {-12.5+o} 11 {-21+o}C5 {-14+o} -8 {-14+o} -14 {-20+o}Z" fill="{LIP[1]}"/>'
              +P(f'M-20 -32.500C-10 -29.500 6 -29.500 16 -34C14 {-22+o} 7 {-16.5+o} -2 {-16.5+o}C-11 {-16.5+o} -18 {-22+o} -20 -32.500Z','#7d1a2e',w=3)
              +f'<path d="M-17.500 -30.500C-9 -28 5 -28 13.800 -31.700C12 -25 6 {-21+o*.5} -2 {-21+o*.5}C-10 {-21+o*.5} -15.500 -25 -17.500 -30.500Z" fill="#fff"/>'
              +P('M-24 -37q-3 4 -1 8M20 -39q4 4 2 9',s=LN[1],w=2))
    sw=P('M47 -122q10 14 0 18q-10 -4 0 -18Z','#8fd3f4',w=3) if kind=='ouch' else ''
    return e+b+m+sw
def head(t,kind='smile',top=''):
    a,_,b=kind.partition('>')
    fc=f'<g class="f1">{eyes(a,t)}</g><g class="f2" opacity="0">{eyes(b,t)}</g>' if b else eyes(a,t)
    s,d,l=SK[t],SD[t],LN[t]
    if t==0:   # Dr Disney: tall swept quiff, faded sides, thin gold glasses, high forehead, narrow chin
        ears=P('M-36 -74C-49 -85 -61 -72 -57 -56C-54 -43 -45 -36 -35 -42Z',s)+P('M-41 -71q-10 -4 -10 9q1 8 6 10',s=l,w=2.6)+P('M40 -78C55 -92 70 -78 67 -60C64 -43 52 -34 40 -42Z',s)+P('M45 -73C56 -79 61 -68 57 -58M48 -62q6 4 1 11',s=l,w=2.6)
        face='M-40 -108C-44 -88 -43 -68 -41 -52C-38 -34 -29 -14 -15 -4C-8 1 2 1 9 -3C26 -13 40 -32 45 -52C48 -70 48 -90 44 -108C30 -128 -26 -128 -40 -108Z'
        body=P(face,s,w=4.6)+P('M43 -56C39 -34 25 -14 8 -4.500C3 -2 -1 -1.800 -4 -2C14 -10 30 -30 35 -60Z',d,s='')+f'<path d="M-37 -88C-33 -101 -26 -108 -13 -111C3 -113 24 -110 37 -113L41 -100C26 -103 4 -105 -11 -102C-23 -99 -31 -92 -37 -80Z" fill="{d}" opacity=".75"/>'
        hair=(P('M44 -112L31 -112C36 -101 38 -92 38.500 -80L42 -66L46.500 -70C47 -86 47 -98 44 -112Z','#96786a',s='')+P('M46 -112L31 -112C37 -102 40 -96 41 -88L46.500 -84Z','#5e4640',s='')
          +P('M-42 -78C-52 -99 -53 -125 -40 -140C-37 -146 -30 -151 -24 -153L-22 -157L-14 -156C-3 -161 9 -162 18 -160L26 -166L29 -157L39 -160L39 -151L49 -150L47 -141L54 -138C61 -124 59 -106 54 -92C53 -84 51 -77 48 -70C48 -84 46 -100 37 -113C24 -110 2 -113 -14 -110C-27 -108 -35 -99 -37 -88Z','#120d0c')
          +'<path d="M-24 -114C-22 -132 -8 -145 14 -150C4 -138 -4 -128 -5 -114Z M10 -114C14 -126 26 -136 42 -138C34 -130 28 -122 28 -114Z" fill="#33292b"/>'
          +P('M-33 -110C-32 -130 -20 -144 0 -150M-14 -114C-11 -132 3 -143 22 -147M0 -115C6 -129 18 -137 34 -140M14 -115C21 -124 31 -129 45 -128M-43 -100C-45 -116 -40 -130 -31 -139M27 -116C34 -120 42 -120 50 -115',s='#5f5052',w=2.6))
        gl=f'<g fill="none" stroke="{GOLD}" stroke-width="2.500">'+'<ellipse cx="-21" cy="-63.500" rx="17" ry="15.500"/><ellipse cx="17" cy="-65.500" rx="18" ry="16"/><path d="M-4.500 -68q2 -4 4 -.5M35 -69L46 -72.500"/></g><path d="M-31 -70q3 -5 8 -6M7 -73q3 -5 8 -6" fill="none" stroke="#fff" stroke-width="2.400" stroke-linecap="round" opacity=".85"/>'
        fc='<ellipse cx="-21" cy="-63.500" rx="17" ry="15.500" fill="#fff" opacity=".22"/><ellipse cx="17" cy="-65.500" rx="18" ry="16" fill="#fff" opacity=".22"/>'+fc
        nose=P('M-5 -60C-7 -55 -9 -52 -10 -49M-15 -47C-16 -41 -10 -40 -7 -42C-4 -39 0 -40 2 -42C6 -41 9 -44 7 -49',s=l,w=2.8)
    else:   # Dr Ayden: tousled waves, straight thick brows, big near ear, round young face
        ears=P('M-41 -76C-50 -84 -59 -72 -56 -58C-53 -46 -47 -40 -40 -44Z',s)+P('M-45 -71q-8 -2 -8 9',s=l,w=2.6)+P('M42 -80C59 -98 80 -83 76 -61C72 -42 56 -32 42 -42Z',s)+P('M49 -75C61 -83 69 -71 63 -58M53 -63q7 4 1 12',s=l,w=2.6)
        face='M-43 -108C-47 -88 -48 -66 -45 -48C-42 -27 -30 -8 -14 -2C-6 1 7 1 15 -2C33 -9 45 -28 49 -50C51 -68 50 -90 46 -108C30 -128 -28 -128 -43 -108Z'
        body=P(face,s,w=4.6)+P('M47 -54C42 -31 29 -12 13 -4C8 -2 2 -1.800 -2 -1.800C18 -9 34 -30 38 -58Z',d,s='')+f'<path d="M-40 -84C-38 -98 -34 -106 -20 -104C-14 -112 -6 -106 -2 -104C6 -106 10 -114 16 -105C24 -104 30 -106 37 -109L43 -92C32 -98 22 -96 14 -99C6 -96 0 -96 -8 -99C-16 -95 -28 -98 -40 -74Z" fill="{d}" opacity=".6"/>'
        hair=(P('M-43 -80C-54 -92 -56 -108 -51 -118C-58 -131 -47 -147 -34 -146C-29 -159 -10 -164 0 -157C10 -167 29 -163 34 -153C47 -155 59 -143 56 -131C65 -122 63 -106 57 -96C56 -84 53 -74 48 -64L43 -70C44 -84 43 -98 37 -110C29 -103 18 -106 12 -114C4 -105 -8 -106 -14 -113C-20 -104 -28 -102 -34 -106C-36 -98 -38 -90 -39 -82Z','#1f1411')
          +'<path d="M-42 -122C-38 -138 -26 -142 -14 -137C-22 -132 -26 -124 -26 -112C-34 -110 -40 -114 -42 -122Z M-4 -118C-2 -136 12 -146 26 -140C16 -134 10 -126 10 -116Z M32 -118C36 -128 46 -130 54 -120C50 -112 48 -104 47 -96C42 -104 38 -112 32 -118Z" fill="#3f2c27"/>'
          +P('M-44 -120C-40 -134 -30 -140 -18 -136M-34 -112C-33 -124 -27 -130 -20 -132M-14 -122C-12 -138 4 -147 18 -140M-2 -116C0 -128 8 -134 18 -134M16 -124C20 -138 34 -143 44 -134M34 -116C42 -122 51 -117 53 -108M-10 -149q9 -5 16 0M26 -149q9 -2 15 5',s='#75574f',w=2.6))
        gl='';nose=P('M-8 -64C-9 -58 -11 -54 -13 -51M-17 -49C-18 -42 -12 -41 -8 -43C-5 -40 -1 -41 2 -44C6 -43 8 -46 6 -51',s=l,w=2.6)
    ck='<ellipse cx="-31" cy="-44" rx="7" ry="5" fill="#ff9d8a" opacity=".55"/><ellipse cx="29" cy="-46" rx="8" ry="5.500" fill="#ff9d8a" opacity=".55"/>'
    return ears+body+ck+nose+hair+fc+gl+top
def both(kind,top=''): return f'<g class="ha">{head(0,kind,top)}</g><g class="hb">{head(1,kind,top)}</g>'
# ---- body parts
def crest(x,y,k=1): return f'<g transform="translate({x},{y}) scale({k})"><path d="M-6 -7H6V1C6 5 3 7.500 0 9.500C-3 7.500 -6 5 -6 1Z" fill="#fff" stroke="#a9a3ab" stroke-width="1.300" stroke-linejoin="round"/><path d="M-2 -5C2.200 -2.600 2.600 2.400 -1.300 6.600C.300 2.600 .200 -1.200 -3.100 -3.400Z" fill="#a81e3a"/><path d="M1.200 -5h.1M3 -2.600h.1M3.600 .300h.1M2.900 3.100h.1" stroke="#5b555c" stroke-width="1.500" stroke-linecap="round"/></g>'
def ln(L,w,c,y=0):
    k=' class="pt"' if c==PANT else ''
    return f'<path{k} d="M0 {y}V{L}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
def fist(s=1): # knuckles face the outside (s=1: right)
    return f'<g transform="scale({s},1)">'+P('M-11 -7C-14 3 -11 13 -2 14H6C14 14 16 9 14 5C17 3 17 -2 14 -3C15 -8 12 -10 8 -10H-7Z',BSK,w=4,x=' class="bsk"')+P('M14 5H6M14 -3H7',w=3)+'</g>'
def palm(s=1): return f'<g transform="scale({s},1)">'+P('M-10 -8C-14 2 -13 10 -9 14L-10 27C-10 32 -4 32 -3 27L-2 18L0 30C1 35 7 34 7 29L6 17L11 25C14 29 19 26 17 21L12 9L19 3C23 -1 19 -6 14 -4L8 -8Z',BSK,w=4,x=' class="bsk"')+'</g>'
def cuff(w=15): return P(f'M{-w} -7H{w}V5H{-w}Z',SHIRT,w=4)+P(f'M{-w+2} -1.500H{w-2}',s='#b9a9b4',w=2)
# ---- the front view, exactly as sketched: boxy shoulders, long sleeves, cuffs, belt, short legs, big shoes
def shoeF(s): return G(f'scale({s},1)',P('M3 327H44C64 325 79 334 78 345C77 354 68 356 58 356H12C5 356 3 352 3 345Z',SHOE,w=4.6,x=' class="so"')+P('M6 347.500H75',s=SOLE,w=3.4,x=' class="sl"')+P('M44 330C48 333 50 338 50 342M58 333Q66 334 69 339',s='#a5979f',w=2.6))
def armF(s,a,b,hand,cls,U=36,W=30):
    lo=G('translate(0,39) scale(1.1)',hand)+ln(26,W+1,INK)+ln(26,W-7,SHIRT)+G('translate(0,26)',cuff(W/2))
    up=ln(U,W+1,INK)+ln(U,W-7,SHIRT)
    return G(f'translate({s*44.500},161) rotate({a})',up+G(f'translate(0,{U}) rotate({b})',lo,cls+'l')+ln(U,W-7,SHIRT)+P(f'M{s*7} {U-9}q{-s*4} 6 {-s*1} 12',s='#cfc3cf',w=2.4),cls+'u')
def front(face,L=(3.500,0),R=(-3.500,0),hl=None,hr=None,legs='',top='',hy=145,hs=.82,cr=1):
    """front view; L and R are (shoulder, elbow) angles of the arms on the left and the right of the picture"""
    shirt=P('M-20 139C-30 141.500 -36 144 -39 150V186L-37 200V223H37V200L39 186V150C36 144 30 141.500 20 139Z',SHIRT,w=4.6)
    sh=P('M23 221C25 211 29 205 35 200V221Z',SHADE,s='')+P('M-30 211q6 5 14 5M30 207q-7 7 -16 8',s='#cfc3cf',w=2.6)
    plk=P('M-6 168V215M6 166V215',s='#d6cad4',w=2.2)+''.join(f'<circle cx="0" cy="{y}" r="2.500" fill="#9b8792"/>' for y in(177,193,209))
    neck=P('M-19 130V140L0 167L19 140V130Z',BSD,w=4,x=' class="bsd"')
    col=P('M-20 132L-33 142L-12 170L0 165L-19 140Z',SHIRT,w=4.2)+P('M20 132L33 142L12 170L0 165L19 140Z',SHIRT,w=4.2)
    pants=legs or (shoeF(-1)+shoeF(1)+f'<path class="pf" d="M-38 225L-41 328H-5L-1 270H1L5 328H41L38 225Z" fill="{PANT}" stroke="{INK}" stroke-width="4.600" stroke-linejoin="round"/>'+P('M-29 238q-5 5 -8 6M29 238q5 5 8 6M0 233V266',s='#5a5058',w=2.2)+P('M-22 244L-24 322M22 244L24 322',s='#3f383e',w=2.4))
    belt=P('M-38 221H38V230H-38Z',PANT,w=4)+P('M-35 229.500H35',s='#4b434a',w=1.800)+'<circle cx="0" cy="225.500" r="2" fill="#6b626a"/>'
    arms=armF(-1,*L,hl or fist(-1),'al')+armF(1,*R,hr or fist(1),'ar')
    patch=P('M-20 139C-32 141.500 -38 144.500 -44.500 147.200L-43 166L-36 188H36L43 166L44.500 147.200C38 144.500 32 141.500 20 139Z',SHIRT,s='')
    edge=P('M-24 139.700C-33 142 -38 144.500 -45 147.200M24 139.700C33 142 38 144.500 45 147.200',w=4.2)+(f'<circle cx="-33.300" cy="188" r="2" fill="{INK}"/>' if abs(L[0])<20 else '')+(f'<circle cx="33.300" cy="188" r="2" fill="{INK}"/>' if abs(R[0])<20 else '')
    shd=P('M-14 172L-11 178L0 172.500L11 178L14 172L0 167Z',SHADE,s='')+P('M39 158C44 172 45 188 46 204L39 205C39 190 38 176 34 164Z',SHADE,s='')*(abs(R[0])<20)
    plk+=crest(-20.500,180)
    return pants+G('translate(0,0)',shirt+sh+belt+arms+patch+edge+shd+plk+neck+col+G(f'translate(3,{hy}) scale({hs})',both(face,top),'fh'),'tb')
COMF='.tb{transform-origin:0 229px}'
