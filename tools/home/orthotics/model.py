"""3D patient, spine and blocks, sculpted as distance fields. Units: 1 = one pixel at 1080p. Body rest space: (s along spine to head, o to the front, z sideways)."""
import numpy as np
from skimage.measure import marching_cubes
f32=np.float32
rng=np.random.default_rng(7);LAT=rng.random((64,64,64)).astype(f32)
def vn(x,y,z):
    xi,yi,zi=[np.floor(a).astype(np.int32) for a in(x,y,z)];fx,fy,fz=x-xi,y-yi,z-zi
    fx,fy,fz=[a*a*(3-2*a) for a in(fx,fy,fz)];o=0
    for i in(0,1):
        for j in(0,1):
            for k in(0,1): o=o+LAT[(xi+i)&63,(yi+j)&63,(zi+k)&63]*(fx if i else 1-fx)*(fy if j else 1-fy)*(fz if k else 1-fz)
    return o*2-1
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def smax(a,b,k): return -smin(-a,-b,k)
def ell(p,c,r):
    x,y,z=[(p[i]-c[i])/r[i] for i in range(3)];k0=np.sqrt(x*x+y*y+z*z)+1e-6;k1=np.sqrt((x/r[0])**2+(y/r[1])**2+(z/r[2])**2)+1e-6
    return k0*(k0-1)/k1
def cap(p,a,b,ra,rb=None,sq=(1,1,1)):
    rb=ra if rb is None else rb;a,b=np.array(a,f32),np.array(b,f32);d=b-a
    q=[p[i]-a[i] for i in range(3)];h=np.clip((q[0]*d[0]+q[1]*d[1]+q[2]*d[2])/float(d@d+1e-9),0,1)
    r=[(q[i]-h*d[i])/sq[i] for i in range(3)]
    return (np.sqrt(r[0]**2+r[1]**2+r[2]**2)-(ra+(rb-ra)*h))*min(sq)
def path(p,P,R,sq=(1,1,1),k=6):
    f=None
    for i in range(len(P)-1):
        g=cap(p,P[i],P[i+1],R[i],R[i+1],sq);f=g if f is None else smin(f,g,k)
    return f
def rbox(p,c,h,r): 
    q=[np.abs(p[i]-c[i])-(h[i]-r) for i in range(3)]
    return np.sqrt(sum(np.maximum(a,0)**2 for a in q))+np.minimum(np.maximum(np.maximum(q[0],q[1]),q[2]),0)-r
def tab(T,x):
    T=np.array(T,float);from scipy.interpolate import PchipInterpolator as PI
    return PI(T[:,0],T[:,1],extrapolate=False)(np.clip(x,T[0,0],T[-1,0])).astype(f32)
def grid(lo,hi,h): return np.meshgrid(*[np.arange(l,u+h,h,dtype=f32) for l,u in zip(lo,hi)],indexing='ij')
def mesh(fn,lo,hi,h):
    p=grid(lo,hi,h);v,t,n,_=marching_cubes(fn(p).astype(f32),0,spacing=(h,)*3,gradient_direction='ascent')
    v=v+np.array(lo);g=n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-6)
    # make normals point outward
    e=1.5;a=fn([ (v+g*e)[:,i].astype(f32) for i in range(3)]);b=fn([(v-g*e)[:,i].astype(f32) for i in range(3)])
    if np.median(a-b)<0:g=-g
    return v.astype(f32),g.astype(f32),t.astype(np.int32)
L=988
BACK=[[-600,60],[-80,110],[0,118],[70,122],[150,100],[260,95],[340,98],[470,112],[600,120],[690,118],[760,100],[820,80],[870,72],[L+60,74]]
FRONT=[[-600,60],[-80,100],[0,108],[70,116],[170,130],[280,136],[400,152],[520,168],[610,164],[690,136],[750,100],[800,76],[850,66],[920,70],[L+60,84]]
WID=[[-600,100],[-140,206],[-60,238],[0,250],[70,243],[150,205],[215,190],[290,200],[400,222],[520,236],[610,240],[670,222],[705,186],[735,142],[765,104],[800,80],[830,69],[870,64],[L+60,68]]
def loft(p,n=2.35,B=BACK,F=FRONT,W=WID):
    s,o,z=p;ro=np.where(o>0,tab(F,s),tab(B,s));w=tab(W,s)
    return ((np.abs(o)/ro)**n+(np.abs(z)/w)**n+1e-9)**(1/n)*np.minimum(ro,w)-np.minimum(ro,w)
def delt(p,sg): return ell(p,(628,8,sg*222),(84,74,66))
def torso(p):
    f=loft(p)
    for g in(1,-1): f=smin(f,delt(p,g),85)
    # shoulder blades and spine groove for the back view
    for g in(1,-1): f=smin(f,ell(p,(575,-92,g*112),(84,38,60)),32)
    f=smax(f,-cap(p,(120,-128,0),(640,-140,0),16),30)
    return f
def folds(p,amp):
    s,o,z=p;wx=vn(s/120,o/120,z/120)
    q=lambda x:1.1-np.sqrt(x*x+.018);a=np.clip(q(vn(s/44+wx*1.1+z/210,o/210+7,z/260+3)),0,1);b=np.clip(q(vn((s+o*.7+z*.35)/62+wx,(o-s*.6)/230+17,z/240+9)),0,1)
    return -amp*(a**5*.9+b**6*.75)+.45*vn(s/30,o/30,z/30)
def shirt(kind):
    def fn(p):
        s,o,z=p;f=torso(p)-7
        if kind=='sag': arms=[path(p,[(650,8,238),(590,14,262),(500,20,276)],[66,62,57],k=20)]
        else: k_=50;arms=[path(p,[(628,8,g*228),(622,120,g*222),(622,215,g*205)],[62,58,54],k=20) for g in(1,-1)]
        if kind=='sag': arms=[smax(arms[0],470-s+.10*(z-276),3)]
        for a in arms: f=smin(f,a,26 if kind=='sag' else 60)
        wv=np.exp(-((s-110)/75)**2)+.9*np.exp(-((s-600)/70)**2)*(np.abs(z)>90)+.28
        f=f+folds(p,1.)*4.6*wv
        col=(s-(752-.36*o));f=smax(f,col,6)
        f=smax(f,(20+5*vn(o/60,z/60,s*0+3))-s,7)
        if kind=='sag':
            cut=np.where(z>205,(512-s)+.18*(o-20),-99);f=smax(f,np.where((z>205)&(s<540),np.where(np.sqrt((o-20)**2*0+(z-276)**2)<75,cut*0-99,-99),-99),4)
        return f
    return mesh(fn,(4,-165,-335),(800,300,335),5)
def sleevecut(m):  # nothing to cut: the sleeve capsule ends by itself
    return m
def jeans():
    def fn(p):
        s,o,z=p;f=loft(p,2.3)
        f=smax(f,-125-s,70)
        for g in(1,-1):
            f=smin(f,path(p,[(10,-6,g*122),(-120,-6,g*116),(-300,-4,g*104),(-470,-2,g*96),(-640,-2,g*92)],[112,106,90,74,66],k=20),34)
            f=smin(f,ell(p,(-28,-62,g*98),(88,58,92)),30)
        wv=np.exp(-((s+40)/60)**2)*.9+np.exp(-((s+470)/90)**2)+.35
        f=f+folds([s*1.0,o,z],1.)*4*wv
        t_=np.clip((s-2)/26,0,1);f=f+11*t_*t_*(3-2*t_)
        return smax(f,s-46,5)
    return mesh(fn,(-640,-150,-330),(60,150,330),5)
def neck():
    def fn(p):
        f=loft(p,2.15)
        for g in(1,-1): f=smin(f,cap(p,(735,70,g*20),(975,-22,g*60),13,15),22)
        f=smin(f,ell(p,(872,56,0),(24,15,13)),14)
        return smax(f,630-p[0],6)
    return mesh(fn,(620,-135,-260),(L+50,170,260),4)
def arm():
    E,Wr=(398,16,276),(262,138,158)
    def fn(p):
        f=path(p,[(572,15,266),(500,18,274),E],[40,43,38],k=14)
        f=smin(f,path(p,[E,(350,58,248),Wr],[38,37,21],k=16),12)
        f=smin(f,ell(p,(396,-2,282),(26,28,24)),16)
        # hand lying on the belly, fingers toward the middle
        f=smin(f,path(p,[Wr,(232,150,128),(212,153,104)],[20,22,21],(1,.72,1),k=12),10)
        fg=[((222,155,92),(212,151,62),(206,143,38)),((208,155,90),(194,151,58),(186,143,32)),((195,153,92),(178,149,64),(168,141,40)),((186,149,100),(167,144,78),(156,137,60))]
        g=None
        for a,b,c in fg:
            q=path(p,[a,b,c],[8.6,7.8,6.6],k=4);g=q if g is None else smin(g,q,1.6)
        f=smin(f,g,7)
        return smin(f,path(p,[(246,150,118),(252,155,88),(244,153,64)],[11,9,7],k=5),8)
    return mesh(fn,(140,-50,20),(620,190,330),3)
# ---- head: u to the crown, v to the face, z sideways
VF=[[-94,140],[-90,154],[-80,165],[-68,166],[-54,155],[-42,157],[-20,158],[0,157],[12,154],[30,147],[60,150],[78,158],[92,164],[112,160],[140,147],[172,117],[194,74],[206,20],[209,0]]
VB=[[-94,128],[-86,112],[-70,84],[-52,55],[-36,30],[-20,2],[-4,-38],[16,-74],[45,-104],[95,-121],[140,-108],[172,-80],[194,-44],[206,-8],[209,0]]
WH=[[-94,10],[-90,24],[-80,36],[-60,54],[-36,69],[-8,79],[20,86],[50,93],[85,99],[115,101],[150,90],[178,66],[198,34],[209,4]]
def headbase(p):
    u,v,z=p;vf,vb,w=tab(VF,u),tab(VB,u),tab(WH,u);c=np.clip(tab([[-94,134],[-60,86],[-20,40],[30,18],[90,5],[209,0]],u),vb+4,vf-4)
    fr=v>c;d=np.maximum(np.where(fr,vf-c,c-vb),2);n=np.where(fr,1.92+.42*np.exp(-((u-62)/34)**2)+.12*np.clip((u-95)/60,0,1),2.1);m=np.minimum(d,w)
    f=(((np.abs(v-c)/d)**n+(np.abs(z)/w)**n+1e-9)**(1/n)-1)*m
    return np.maximum(f,np.maximum(u-208,-93-u))
HL=np.array([[-60,-140],[-42,-90],[-24,-76],[-14,-48],[6,-34],[30,-27],[62,-25],[72,-6],[56,12],[28,22],[14,28],[12,38],[34,44],[62,56],[88,70],[108,92],[120,118],[142,136],[158,150],[170,190]],float)
def hairdist(u,v):
    """signed distance to the hairline, positive inside the hair"""
    from matplotlib.path import Path
    poly=np.vstack([HL,[[260,190],[260,-200],[-60,-200]]]);sh=u.shape;P=np.c_[u.ravel(),v.ravel()];d=np.full(len(P),1e9)
    for a,b in zip(HL[:-1],HL[1:]):
        q=b-a;h=np.clip(((P-a)@q)/(q@q),0,1);d=np.minimum(d,np.linalg.norm(P-a-h[:,None]*q,axis=1))
    return np.where(Path(poly).contains_points(P),d,-d).reshape(sh).astype(f32)
LIPU=[(-18.5,157,0),(-20,154,12),(-23.5,146,25),(-28,136,36)]
LIPL=[(-38,155,0),(-37,152,12),(-33.5,144,24),(-29,136,35)]
MOUTH=[(-28.2,170,0),(-27.6,160,11),(-28.4,149,25),(-30.5,137,38)]
def head():
    def fn(p):
        u,v,z=p;az=np.abs(z);q=[u,v,az];f=smin(np.where(u<190,headbase(p),50),ell(p,(98,20.5,0),(110,141,100)),4)
        f=smin(f,cap(p,(-64,116,0),(-60,34,0),17,46),24)
        f=smin(f,ell(q,(27,106,62),(18,36,21)),24)                       # cheekbone
        f=smax(f,-ell(q,(-16,104,84),(30,34,13)),24)                     # hollow under it
        f=smin(f,cap(q,(-46,42,60),(-84,126,22),13,13),24)               # jaw edge
        f=smin(f,ell(p,(-78,148,0),(14,17,22)),13);f=smin(f,ell(q,(-82,150,8),(8,12,9)),8)      # chin
        f=smin(f,ell(p,(-8,146,0),(20,16,30)),14)                        # muzzle
        f=smin(f,cap(q,(87,155,10),(84,132,52),8.5,8),15)                # brow
        f=smax(f,-ell(q,(59,152,34),(15,15,22)),13)                      # eye socket
        f=smin(f,ell(q,(56.5,124.5,33),(19.5,20.5,21)),4.5)              # eyeball under the lids
        LL=lambda t:(48.5+2.2*((t-33)/19)**2)
        lid=np.abs(u-LL(az)-2.6)-0;band=np.clip((az-11)/6,0,1)*np.clip((57-az)/6,0,1)*np.clip((v-112)/10,0,1)
        f=f-1.5*band*np.exp(-((u-LL(az)-5.5)/4.2)**2)                    # upper lid thickness
        f=f+1.5*band*np.exp(-((u-LL(az))/1.7)**2)                        # where the lids meet
        f=f+1.3*band*np.exp(-((u-LL(az)-18.5+.018*(az-33)**2)/2.6)**2)   # lid crease
        f=f+.9*band*np.exp(-((u-LL(az)+11)/4.)**2)                       # under the eye
        vn_=tab([[-4,150],[2,168],[6,184],[12,194],[17,196],[24,191],[38,178],[52,165],[70,150]],u);wn=tab([[-4,8],[3,16],[12,18],[22,14.5],[40,11],[70,9]],u)
        nz=(((np.maximum(v-138,0)/(vn_-138))**1.75+(az/wn)**1.75+1e-9)**(1/1.75)-1)*np.minimum(wn,vn_-138);nz=np.maximum(np.maximum(nz,np.maximum(u-70,-3-u)),118-v)
        f=smin(f,nz,9);f=smin(f,ell(q,(10,167,14.5),(9.5,12.5,7.8)),5)   # nose, wing
        f=smax(f,-path(q,[(20,160,18),(13,154,22.5),(4,153,21.5)],[1.6,2.2,1.6],k=3),4)   # crease behind the wing
        f=smax(f,-ell(q,(1.2,177,7.5),(4.5,8.5,4)),3)                    # nostril
        f=smax(f,-cap(p,(-1,169,0),(-15,167,0),2.2,2.6),5)               # groove above the lip
        f=smin(f,path(q,LIPU,[6.2,6.2,4.7,2.0],k=5),4.5);f=smin(f,path(q,LIPL,[7.4,7.2,5.4,2.0],k=5),4.5)
        f=smax(f,-path(q,MOUTH,[1.4,1.5,1.6,1.7],k=2),2.6)
        f=smax(f,-path(q,[(10,152,27),(-8,142,38),(-30,130,46)],[1.5,2.4,1.4],k=4),9)      # smile line
        f=smax(f,-ell(p,(-52,170,0),(6,9,22)),7)                         # dip under the lip
        hd=hairdist(u,v);t=np.clip(hd/26,0,1);t=t*t*(3-2*t)
        return f-np.where(hd>0,t*7,0)
    return mesh(fn,(-104,-140,-122),(226,206,122),1.7)
def ear():
    c,s_=np.cos(.16),np.sin(.16)
    def fn(p):
        u,v,z=p;U=(u-24)*c-(v+2)*s_;V=(u-24)*s_+(v+2)*c;W=z-(94-.30*V);q=[U,V,W]   # tips the back edge outward
        f=ell(q,(0,-1,-1),(31,17.5,5.5));f=smin(f,cap(q,(0,8,-14),(4,4,-4),15,13),8)
        rim=[(2,15),(18,14),(29,6),(32,-5),(27,-15),(12,-19),(-6,-16),(-20,-9)]
        f=smin(f,path(q,[(a,b,2.5) for a,b in rim],[2.8,3.5,3.9,4,3.9,3.5,3,2.6],k=3),3)
        f=smin(f,path(q,[(20,2,1.5),(12,-7,2.5),(0,-9,3),(-12,-6,3)],[2.6,3.4,3.6,3.4],k=3),4)
        f=smax(f,-ell(q,(-1,3,5),(11,8,7.5)),4)
        f=smin(f,ell(q,(-2,13,2),(6.5,4,5)),4);f=smin(f,ell(q,(-26,-1,1),(10,9,5)),6)
        return f
    v,n,t=mesh(fn,(-22,-34,66),(66,34,112),1.1);return v,n,t
# ---- bones: a to the head, o to the front, z sideways
def bone(kind,**k):
    def body(p,h,d,w):
        a,o,z=p;x=1-.13*(1-np.clip(a/h,-1,1)**2)+.03*np.clip(a/h,-1,1)**6
        r=np.sqrt((o/(d*x))**2+(z/(w*x))**2+1e-9);f=(r-1)*min(d,w);f=smax(f,-(np.sqrt((o+d*1.35)**2+(z*.8)**2)-d*.52),5)
        return smax(f,np.abs(a)-h+1.2*np.exp(-(r/.6)**2),3)
    def L_(p):
        a,o,z=p;q=[a,o,np.abs(z)];f=body(p,18,27,37)
        f=smin(f,cap(q,(7,-17,18),(5,-44,20),7.2,7),6)
        f=smin(f,cap(q,(4,-44,19),(-8,-60,3),7.5,7,(1,1,1)),6)
        f=smin(f,ell(q,(17,-47,22),(13,8.5,7.5)),5);f=smin(f,ell(q,(-19,-54,14),(14,7,7)),5);f=smin(f,ell(q,(20,-51,24),(8,6,6)),3)
        f=smin(f,path(q,[(5,-44,22),(7,-49,42),(9,-54,63)],[6.5,5,4.4],(1,.75,1),k=5),5)
        sp=rbox([a-.30*(o+62)+7+.004*(o+80)**2*np.sign(a+8)*-1,o,z],(0,-79,0),(10.5+2.2*np.clip((-o-70)/30,0,1),27,4.6+2.6*np.clip((-o-82)/18,0,1)),4.4)
        return smin(f,sp,6)
    def T_(p):
        a,o,z=p;q=[a,o,np.abs(z)];f=body(p,13.5,21,24)
        f=smin(f,cap(q,(5,-14,13),(4,-34,14),5.6,5.6),5);f=smin(f,cap(q,(4,-34,14),(-5,-46,2),6.5,6),5)
        f=smin(f,ell(q,(14,-37,13),(9,4.5,7)),4);f=smin(f,ell(q,(-14,-43,11),(10,4.5,7)),4)
        f=smin(f,path(q,[(3,-37,15),(4,-47,30),(3,-54,40)],[6,5.4,6.6],k=4),5)
        return smin(f,path(p,[(-3,-46,0),(-16,-61,0),(-33,-76,0)],[7,5.6,5],(1,1,.72),k=5),5)
    def C_(p):
        a,o,z=p;q=[a,o,np.abs(z)];f=body(p,9.5,14.5,19);f=smin(f,cap(q,(8,-6,17),(9,6,17),3,2.6),3)
        c,s=np.cos(.6),np.sin(.6);A=a*c+(o+23)*s;O=-a*s+(o+23)*c
        f=smin(f,ell([A,O,np.abs(z)],(0,0,22),(13,8.2,8.5)),4)
        f=smin(f,cap(q,(1,-8,19),(0,-20,22),4.6,5),3);f=smin(f,path(q,[(1,-4,20),(0,-2,29),(-2,-8,31)],[4,4.2,3.8],k=3),3)
        f=smin(f,cap(q,(0,-28,19),(-3,-40,2),5,5),4);ln=k.get('sp',14)
        return smin(f,path(q,[(-3,-40,0),(-7,-40-ln*.6,1.5),(-10,-40-ln,4)],[5.2,4.2,4],k=3),3)
    def C1(p):
        a,o,z=p;q=[a,o,np.abs(z)];r=np.sqrt((o+18)**2/1.0+(z/1.15)**2);f=np.sqrt((r-24)**2+(a/1.15)**2)-4.6
        f=smin(f,ell(q,(0,-12,23),(9.5,13,8.5)),4);f=smin(f,path(q,[(0,-14,28),(0,-16,42)],[5,5.4],k=3),4)
        return smin(f,cap(p,(-6,3,0),(10,4,0),6.4,5.2),2)
    def S_(p):
        a,o,z=p;t=np.clip(-a/128,0,1);oc=-70*t**1.5+6*t;d=tab([[0,28],[.2,24],[.5,17],[.8,10],[1,6]],t);w=tab([[0,56],[.18,60],[.45,42],[.75,22],[1,8]],t)
        f=((((o-oc)/d)**2+(np.abs(z)/w)**2.2+1e-9)**.5-1)*np.minimum(d,w);f=smax(f,a-1,3);f=smax(f,-128-a,4)
        for i in range(4):
            aa=-20-i*22;tt=-aa/128;ocx=-70*tt**1.5+6*tt;f=smax(f,-cap([a,o,np.abs(z)],(aa,ocx-40,25-i*4.2),(aa,ocx+40,25-i*4.2),4.6-i*.5),3)
            f=smin(f,ell(p,(aa+2,ocx-24+i*4,0),(9,9,3.6)),6)
        f=smin(f,cap([a,o,np.abs(z)],(-14,-18,22),(9,-33,22),9,6.5),7);return f
    fn,lo,hi={'L':(L_,(-40,-112,-74),(38,34,74)),'T':(T_,(-46,-88,-52),(30,28,52)),'C':(C_,(-24,-78,-42),(20,20,42)),'C1':(C1,(-16,-56,-54),(20,18,54)),'S':(S_,(-136,-110,-68),(22,38,68))}[kind]
    return mesh(fn,lo,hi,1.5 if kind in('L','S') else 1.15)
def rib(i,n=12):
    """one rib pair in the frame of thoracic vertebra i (0 = lowest)"""
    lv=n-1-i;R=[95,140,170,190,202,210,214,212,206,190,150,95][lv];dp=[70,95,115,130,140,148,150,148,140,110,70,40][lv];V=[];N=[];T=[];off=0
    end=[2.9,2.8,2.7,2.7,2.6,2.6,2.5,2.4,2.3,1.9,1.35,1.0][lv];drop=[40,60,75,85,95,105,112,118,118,95,60,30][lv]
    for g in(1,-1):
        th=np.linspace(0,end,64);z=g*(14+(R-14)*np.sin(np.minimum(th,np.pi/2)*1.0)**.85*np.where(th>np.pi/2,np.cos((th-np.pi/2)*.75),1));o=-30-np.where(th<.8,30*np.sin(th/.8*np.pi/2),30)+(1-np.cos(np.maximum(th-.45,0)))*dp*.9
        a=2-drop*(th/2.9)**1.15;C=np.c_[a,o,z];t=np.gradient(C,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True)
        up=np.array([1,0,0.]);b=np.cross(t,up);b/=np.linalg.norm(b,axis=1,keepdims=True)+1e-9;c=np.cross(b,t);ph=np.linspace(0,2*np.pi,14,endpoint=False);w=np.interp(th/end,[0,.06,.95,1],[4.5,4.2,4.2,1.5])[:,None,None]
        n=(np.cos(ph)[None,:,None]*b[:,None]*1.0+np.sin(ph)[None,:,None]*c[:,None]);v=C[:,None]+n*w*np.array(1.0)+np.sin(ph)[None,:,None]*c[:,None]*w*.75
        V.append(v.reshape(-1,3));N.append(n.reshape(-1,3));m=len(ph);I=np.arange(63)[:,None]*m+np.arange(m);J=np.arange(63)[:,None]*m+(np.arange(m)+1)%m
        T.append(np.concatenate([np.stack([I,J,I+m],-1).reshape(-1,3),np.stack([J,J+m,I+m],-1).reshape(-1,3)])+off);off+=len(v.reshape(-1,3))
    return np.vstack(V).astype(f32),np.vstack(N).astype(f32),np.vstack(T).astype(np.int32)
if __name__=='__main__':
    import pickle,time;t0=time.time();M={}
    for k,fn in dict(shirt_sag=lambda:shirt('sag'),shirt_cor=lambda:shirt('cor'),jeans=jeans,neck=neck,arm=arm,head=head,ear=ear,L=lambda:bone('L'),T=lambda:bone('T'),C=lambda:bone('C'),C7=lambda:bone('C',sp=30),C2=lambda:bone('C',sp=22),C1=lambda:bone('C1'),S=lambda:bone('S')).items():
        M[k]=fn();print(k,len(M[k][0]),len(M[k][2]),round(time.time()-t0,1),flush=True)
    for i in range(12):M[f'rib{i}']=rib(i)
    pickle.dump(M,open('model.pkl','wb'))
