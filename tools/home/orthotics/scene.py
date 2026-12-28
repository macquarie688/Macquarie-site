import numpy as np,ctypes as ct,pickle,cv2
from scipy.ndimage import gaussian_filter1d as g1
from scipy.interpolate import PchipInterpolator as PI
f32=np.float32;lib=ct.CDLL('/home/claude/m/r4/rast.so');M=pickle.load(open('/home/claude/m/r4/model.pkl','rb'))
W,H,SS=1920,1080,2;TY=850;L=988;DS=4;PH=np.radians(6.5)
PXT=np.dtype([('d','f4'),('n','f4',3),('r','f4',3),('t','f4'),('m','i4')])
p_=lambda a:a.ctypes.data_as(ct.c_void_p)
ez=lambda x:(lambda x:x*x*x*(x*(6*x-15)+10))(np.clip(x,0,1))
def spl(P,n=24):
    P=np.array(P,float);o=[]
    for i in range(len(P)-1):
        a,b,d,e=P[max(0,i-1)],P[i],P[i+1],P[min(len(P)-1,i+2)]
        for k in range(n): t=k/n;o.append(.5*(2*b+(d-a)*t+(2*a-5*b+4*d-e)*t*t+(3*b-a-3*d+e)*t**3))
    return np.array(o+[P[-1]])
def angles(P):
    f=spl(P);s=np.r_[0,np.cumsum(np.hypot(*np.diff(f,axis=0).T))];q=np.arange(0,L+DS,DS);x=np.interp(q,s,f[:,0]);y=np.interp(q,s,f[:,1])
    e=(f[-1]-f[-2])/np.linalg.norm(f[-1]-f[-2]);ov=q>s[-1];x[ov]=f[-1,0]+e[0]*(q[ov]-s[-1]);y[ov]=f[-1,1]+e[1]*(q[ov]-s[-1]);return np.arctan2(np.diff(y),np.diff(x))
class Pose:
    def __init__(s,A,anchor,mode,head=0.):
        n=len(A);s.A=A;s.P=np.vstack([anchor,np.array(anchor)+np.cumsum(np.c_[np.cos(A),np.sin(A)]*DS,axis=0)]);s.mode=mode;s.head=head
        ext=np.r_[np.full(60,A[0]),A,np.full(60,A[-1])];s.G=g1(ext,8)[60:-60];s.G2=g1(ext,34,mode='nearest')[60:-60]
    def at(s,q,smooth=False):
        q=np.asarray(q,float);A=s.G if smooth else s.A;n=len(A);x=q/DS;c=np.clip(x,0,n)
        px=np.interp(c,np.arange(n+1),s.P[:,0]);py=np.interp(c,np.arange(n+1),s.P[:,1]);a=np.interp(c-.5,np.arange(n),A);ex=(x-c)*DS
        return px+np.cos(a)*ex,py+np.sin(a)*ex,a
    def _map(s,px,py,a,al,o,z,d=0):      # returns x, y up, z to the viewer
        if s.mode=='sag': u,w=o,z
        else: u,w=z,-o
        return np.stack([np.cos(a)*al+np.sin(a)*u+px,-np.sin(a)*al+np.cos(a)*u-py,w],-1)
    def skin(s,m):
        v,n,t=m;px,py,a=s.at(v[:,0]);_,_,b=s.at(v[:,0],True);z0=0*px
        c=np.clip(v[:,0]/DS-.5,0,len(s.A)-1);b2=np.interp(c,np.arange(len(s.A)),s.G2);k=np.clip((np.abs(v[:,1] if s.mode=='sag' else v[:,2])-40)/110,0,1)*(v[:,1]>0 if s.mode=='sag' else 1);b=b*(1-k)+b2*k
        return s._map(px,py,b,z0,v[:,1],v[:,2]).astype(f32),s._map(z0,z0,b,n[:,0],n[:,1],n[:,2]).astype(f32),t
    def rigid(s,m,q,da=0,rot=0,sc=(1,1,1),off=(0,0,0)):
        v,n,t=m;px,py,a=s.at(q);v=v*np.array(sc,f32)+np.array(off,f32);n=n/np.array(sc,f32);n=n/np.linalg.norm(n,axis=1,keepdims=True)
        c,k=np.cos(rot),np.sin(rot);R=lambda x:(x[:,0],x[:,1]*c+x[:,2]*k,x[:,2]*c-x[:,1]*k)
        return s._map(px,py,a+da,*R(v)).astype(f32),s._map(0,0,a+da,*R(n)).astype(f32),t
def strip(P,N,closed=False):
    """grid of points -> mesh with averaged normals"""
    a,b=P.shape[:2];I=np.arange(a*b).reshape(a,b);q=lambda i,j:I[i,j]
    A,B,C,D=I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:];t=np.concatenate([np.stack([A,B,C],-1).reshape(-1,3),np.stack([A,C,D],-1).reshape(-1,3)]);v=P.reshape(-1,3)
    n=np.cross(np.gradient(P,axis=0).reshape(-1,3),np.gradient(P,axis=1).reshape(-1,3));n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9
    n*=np.sign((n*N).sum(1).mean() if np.ndim(N)==1 else (n*N.reshape(-1,3)).sum(1,keepdims=True)+1e-9);return v.astype(f32),n.astype(f32),t.astype(np.int32)
PROF={'L':[(-150,0),(-146,.12),(-132,.36),(-102,.61),(-64,.745),(-46,.79),(-36,.85),(-24,.95),(-10,1),(6,1),(18,.955),(30,.89),(42,.82),(50,.70),(54,.42),(55,0)],
'C':[(-120,0),(-118,.19),(-108,.235),(-84,.28),(-69,.45),(-62,.62),(-53,.80),(-38,.94),(-20,1),(-5,1),(8,.955),(19,.885),(34,.855),(50,.79),(62,.67),(70,.42),(72,0)],
'SL':[(-124,0),(-123,.17),(-117,.24),(-104,.315),(-88,.365),(-62,.385),(-50,.41),(-42,.49),(-37,.66),(-33,.81),(-23,.935),(-9,.993),(3,1),(14,.965),(24,.885),(32,.85),(42,.79),(49,.69),(51.5,.4),(52,0)],
'ST':[(-136,0),(-128,.15),(-110,.33),(-86,.52),(-62,.665),(-47,.735),(-38,.795),(-28,.91),(-13,.985),(2,1),(13,.96),(22,.88),(30,.84),(38,.75),(42.5,.6),(44,.3),(44.5,0)],
'S':[(-140,0),(-136,.2),(-120,.44),(-92,.67),(-62,.85),(-32,.965),(0,1),(32,.965),(62,.85),(92,.67),(120,.44),(136,.2),(140,0)]}
class Block:
    def __init__(s,kind,x,ht,D):
        k=np.array(PROF[kind],float);s.x,s.ht,s.D=x,ht,D;s.f=PI(k[:,0],k[:,1]*ht);s.lo,s.hi=k[0,0],k[-1,0]
        a=np.linspace(0,1,240);X=s.lo+(s.hi-s.lo)*(.5-.5*np.cos(np.pi*a));Y=s.f(X);tg=np.c_[np.gradient(X),np.gradient(Y)];tg/=np.linalg.norm(tg,axis=1,keepdims=True)+1e-9;nn=np.c_[-tg[:,1],tg[:,0]]
        th=np.linspace(0,np.pi/2,7);rows=[];N=[]
        for zz,inn,cn in [(-D,0,(0,1))]+[(D-7+7*np.sin(q),7*(1-np.cos(q)),(np.sin(q),np.cos(q))) for q in th]:
            rows.append(np.c_[X-nn[:,0]*inn,np.maximum(Y-nn[:,1]*inn,0),np.full(len(X),zz)]);N.append(np.c_[nn*cn[1],np.full(len(X),cn[0])])
        P=np.array(rows);N=np.array(N);a_,b_=P.shape[:2];I=np.arange(a_*b_).reshape(a_,b_);A,B,C,E=I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]
        t=np.concatenate([np.stack([A,B,C],-1).reshape(-1,3),np.stack([A,C,E],-1).reshape(-1,3)]);v=P.reshape(-1,3);n=N.reshape(-1,3)
        F=P[-1];G=F.copy();G[:,1]=0;m=len(v);v=np.vstack([v,F,G]);n=np.vstack([n,np.tile([0,0,1.],(2*len(F),1))]);i=np.arange(len(F)-1);q=len(F)
        t=np.concatenate([t,np.stack([m+i,m+i+1,m+q+i],-1),np.stack([m+i+1,m+q+i+1,m+q+i],-1)])
        r=v.copy();v=v+np.array([x,-TY,0]);s.m=(v.astype(f32),n.astype(f32),t.astype(np.int32));s.r=r.astype(f32)
    def top(s,x):
        u=x-s.x;return np.where((u>s.lo)&(u<s.hi),s.f(np.clip(u,s.lo,s.hi)),0)
def table():
    th=np.linspace(0,np.pi/2,9);pr=[(-900,0),(-300,0),(0,0),(250,0),(334,0)]+[(334+26*np.sin(a),-26+26*np.cos(a)) for a in th[1:]]+[(360,-60),(360,-92)]+[(352+8*np.cos(a),-92-8*np.sin(a)) for a in th[1:]];pr=np.array(pr)
    X=np.linspace(-1200,3200,60);P=np.stack([np.c_[X,np.full(60,-TY+b),np.full(60,a)] for a,b in pr]);v,n,t=strip(P,np.array([0,.7,.7]));return v,n,t
def pillow(x0,x1,h,D,xc=0,r=0,yb=0):
    """soft cushion: one closed skin, with a dip where the head rests"""
    a=np.linspace(0,2*np.pi,150);b=np.linspace(-np.pi/2,np.pi/2,90);A,B_=np.meshgrid(a,b,indexing='ij');p=lambda c,e:np.sign(c)*np.abs(c)**e
    X=p(np.cos(A),.34)*p(np.cos(B_),.42);Zz=p(np.sin(A),.34)*p(np.cos(B_),.42);Yy=p(np.sin(B_),.80)
    x=(x0+x1)/2+X*(x1-x0)/2;z=Zz*D;e=np.clip(1-np.maximum(np.abs(X),np.abs(Zz))**5*.45,0,1);y=h/2+Yy*h/2*e
    if r: y=np.where(Yy>0,y-np.maximum(y-(yb+(np.maximum(np.abs(x-xc)-r*.5,0)/r)**2*46+(np.abs(z+10)/D)**2*30),0),y)
    P=np.stack([x,y-TY,z],-1);C=np.stack([X,Yy,Zz],-1);return strip(P,C)
VERT=[]                 # (mesh, arc, type, half height, half depth, half width, scale)
def _v():
    s=S0+5
    for i in range(5): l=37.5-.6*i;g=11;s+=g/2;VERT.append(('L',s+g/2*0+l/2,'L',l/2,g,(l/36,1-.035*i,1-.045*i),i));s+=l+g/2
    for i in range(12): l=31-.85*i;g=6.5;s+=g/2;k=1-.024*i;VERT.append(('T',s+l/2,'T',l/2,g,(l/27,k*1.03,k*1.05),i));s+=l+g/2
    u=(L-16-s)/6.75
    for i in range(7):
        l=u-6;g=6;s+=g/2;k=1-.02*i
        if i==6:VERT.append(('C1',s+l*.16,'C',l*.3,g,(1,1,1),6));break
        VERT.append((('C7' if i==0 else 'C2' if i==5 else 'C'),s+l/2,'C',l/2,g,(l/19,k,k),i));s+=l+g/2
S0=70;_v()
DIM={'L':(27,37),'T':(21,24),'C':(14.5,19)}
def discs(ps,rots):
    """a soft disc between each pair of bones"""
    ph=np.linspace(0,2*np.pi,40);out=[];seq=[('S',S0+3,'L',0,0,(1,.98,.98),-1)]+VERT[:-1]
    for i in range(len(seq)-1):
        A,B=seq[i],seq[i+1]
        def ring(e,side,r):
            if e[0]=='S':q,al=e[1],0
            else:q,al=e[1],side*e[3]*.93
            d,w=DIM[e[2]];d*=e[5][1]*r;w*=e[5][2]*r;o=np.cos(ph)*d;o=np.where(o<0,o*.86,o);px,py,a=ps.at(q);R=rots[e[1]] if e[0]!='S' else 0;z=np.sin(ph)*w
            return ps._map(px,py,a,al+0*o,o*np.cos(R)+z*np.sin(R),z*np.cos(R)-o*np.sin(R))
        a,b=ring(A,1,1),ring(B,-1,1);rows=[ring(A,1,.02),ring(A,1,.9)]+[a*(1-t)+b*t+(ring(A,1,1+.075*np.sin(np.pi*t))-a) for t in np.linspace(0,1,7)]+[ring(B,-1,.9),ring(B,-1,.02)]
        P=np.array(rows);c=(a.mean(0)+b.mean(0))/2;out.append((strip(P,(P-c)),B[2] if B[2]!='T' or B[6]>0 else 'L'))
    return out
def cat(ms):
    o=0;V,N,T=[],[],[]
    for v,n,t in ms:V.append(v);N.append(n);T.append(t+o);o+=len(v)
    return np.vstack(V),np.vstack(N),np.vstack(T)
LIGHT={'sag':[(-.42,.80,.50),(.75,.18,.62),(.35,.62,-.60)],'cor':[(-.38,.78,.56),(.75,.10,.66),(.30,.66,-.58)]}
LC=np.array([[2.25,2.10,1.90],[.20,.215,.25],[.80,.82,.88]],f32);AMB=np.array([[.40,.42,.46],[.19,.16,.14]],f32)
FO,VX,VY=3300.,900.,560.             # lens: distance, and the point it looks straight at
def camv(v):
    y=v[:,1]+TY;c,s=np.cos(PH),np.sin(PH);return np.stack([v[:,0],y*c-v[:,2]*s-TY,v[:,2]*c+y*s],-1)
def cam(v,Z):
    q=camv(v);p=FO/(FO-q[:,2]);xs=VX+(q[:,0]-VX)*p;ys=VY+(-q[:,1]-VY)*p
    return np.stack([((xs-780)*Z+780)*SS,((ys-1040)*Z+1040)*SS,q[:,2]],-1).astype(f32)
def spot(x,y,z,Z):
    """where a point in the room lands on the picture"""
    r=cam(np.array([[x,y,z]],float),Z)[0]/SS;return float(r[0]),float(r[1])
tl=ct.CDLL('/home/claude/m/r4/trace.so')
KEY=np.array([[2.35,2.16,1.90]],f32)
def light(g,w,h,Z,occ,Lk,NR=22,NSH=10):
    tv=np.concatenate([camv(v.astype(float))[t].reshape(-1,9) for (v,t),m in occ]).astype(f32);mt=np.concatenate([np.full(len(t),m,np.uint8) for (v,t),m in occ])
    tl.build(len(tv),p_(np.ascontiguousarray(tv)),p_(mt));o=np.empty((h//2,w//2,4),f32);f=ct.c_float
    tl.gi(p_(g),w,h,f(SS),f(Z),f(FO),f(VX),f(VY),f(780),f(1040),p_(np.ascontiguousarray(Lk)),p_(KEY),f(.17),NR,NSH,p_(o));return o
def camn(n):
    c,s=np.cos(PH),np.sin(PH);return np.stack([n[:,0],n[:,1]*c-n[:,2]*s,n[:,2]*c+n[:,1]*s],-1).astype(f32)
HAIR=None
def draw(items,Z,mode,shadow=True,aoR=95,tint=None,tk=0.,scale=1,hair=None,occ=None):
    w,h=W*SS,H*SS;g=np.empty(w*h,PXT);lib.clearg(p_(g),ct.c_long(w*h));u=1/(Z*SS);tr=[]
    for (v,n,t),rest,mat,tn in items:
        X=np.ascontiguousarray(cam(v,Z));N=np.ascontiguousarray(camn(n));R=np.ascontiguousarray(rest.astype(f32));t=np.ascontiguousarray(t);T=None if tn is None else np.ascontiguousarray(tn.astype(f32))
        lib.raster(p_(g),w,h,p_(X),p_(N),p_(R),None if T is None else p_(T),p_(t),ct.c_long(len(t)),mat);tr.append((X,t))
    Ld=np.array([np.array(l)/np.linalg.norm(l) for l in LIGHT[mode]],f32);Lv=camn(Ld);sm=None;Lm=np.zeros(13,f32)
    if shadow and not occ:
        l=Lv[0];r=np.cross([0,1,0],l);r/=np.linalg.norm(r);q=np.cross(l,r);SW=2400;ex=[]
        cs=[X*np.array([u,-u,1],f32) for X,_ in tr];bb=np.array([[x*u,-y*u,z] for x in(-300,w+300) for y in(0,h) for z in(-250,350)],float)
        a=bb@r;b=bb@q;sc=SW/max(np.ptp(a),np.ptp(b));Lm[:]=[*(r*sc),-a.min()*sc,*(q*sc),-b.min()*sc,*l,0,sc];sm=np.full((SW,SW),-1e9,f32)
        for c,(X,t) in zip(cs,tr):
            s=np.ascontiguousarray(np.stack([c@r*sc-a.min()*sc,c@q*sc-b.min()*sc,c@l],-1).astype(f32));lib.rasterz(p_(sm),SW,SW,p_(s),p_(t),ct.c_long(len(t)))
    oc=np.empty((h//2,w//2,2),f32);lib.occl(p_(g),w,h,ct.c_float(u),None if sm is None else p_(sm),2400,2400,p_(Lm),ct.c_float(.34),ct.c_float(aoR),p_(oc))
    gi=light(g,w,h,Z,occ,Lv[0].astype(f32)) if occ else None
    if occ: oc[...,0]=np.clip(gi[...,:3].mean(2)/.6,0,1);oc[...,1]=gi[...,3]
    LCu=np.vstack([KEY,LC[1:]*[[.0],[.5]]]).astype(f32) if occ else LC
    E,A,S=[np.empty((h,w,3),f32) for _ in range(3)];K=np.empty((h,w),f32);ti=np.array(tint if tint is not None else (0,0,0),f32)
    lib.shade(p_(g),w,h,ct.c_float(u),p_(oc),p_(np.ascontiguousarray(Lv)),p_(LCu),p_(AMB),p_(ti),ct.c_float(tk),None if gi is None else p_(gi),p_(E),p_(A),p_(S),p_(K))
    m=(g['m'].reshape(h,w)>0)
    if K.max()>0:                               # light spreading under the skin
        ys,xs=np.where(K[::8,::8]>.05);y0,y1,x0,x1=max(ys.min()*8-60,0),min(ys.max()*8+68,h),max(xs.min()*8-60,0),min(xs.max()*8+68,w)
        k=K[y0:y1,x0:x1];e=E[y0:y1,x0:x1];kk=k[...,None];acc=0
        for sg,wt in((3.,(.25,.45,.55)),(9.,(.35,.30,.20)),(20.,(.40,.12,.05))):
            s=sg*Z;acc=acc+cv2.GaussianBlur(e*kk,(0,0),s)/(cv2.GaussianBlur(k,(0,0),s)[...,None]+1e-3)*np.array(wt,f32)
        tot=np.array([1.,.87,.80],f32);E[y0:y1,x0:x1]=e*(1-kk)+(acc+e*(1-tot))*kk
    img=np.ascontiguousarray(np.nan_to_num(A*E+S)).astype(f32);m2=np.ascontiguousarray(m.astype(f32))
    for P,col,wd,bias in (hair or []):
        n,k,_=P.shape;X=np.ascontiguousarray(cam(P.reshape(-1,3),Z));o=np.ascontiguousarray(np.argsort(X[:,2].reshape(n,k)[:,k//2]).astype(np.int32))
        lib.strands(p_(g),w,h,ct.c_float(u),p_(X),p_(col),p_(wd),p_(o),ct.c_long(n),k,p_(oc),p_(np.ascontiguousarray(Lv)),p_(LCu),p_(AMB),ct.c_float(bias),p_(img),p_(m2))
    return img,m2,np.where(m,g['t'].reshape(h,w),0).astype(f32)
dn=lambda x:cv2.resize(x,(W,H),interpolation=cv2.INTER_AREA)
def wall():
    """an out-of-focus treatment room, painted then blurred like a camera lens"""
    im=np.zeros((H,W,3),f32);y,x=np.mgrid[0:H,0:W].astype(f32);lit=np.clip(1.10-.42*((x-330)/1500)**2-.25*((y-260)/900)**2,.3,1.2)[...,None];im[:]=np.array([.66,.645,.615],f32)*lit
    def box(x0,y0,x1,y1,c,k=1.):im[int(y0):int(y1),int(x0):int(x1)]=np.array(c,f32)*k
    r=np.random.default_rng(4)
    box(1010,40,1200,320,(.30,.22,.15));box(1024,54,1186,306,(.80,.79,.75));box(1085,90,1125,270,(.62,.50,.40))      # framed picture
    box(1530,-0,1900,14,(.35,.25,.17));box(1500,250,1920,268,(.36,.26,.17));box(1500,470,1920,488,(.33,.24,.16))      # shelves
    X=1520
    while X<1890:
        w_=r.integers(14,34);hh=r.integers(90,165);box(X,250-hh,X+w_,250,[(.42,.10,.14),(.75,.72,.66),(.16,.24,.34),(.55,.42,.28),(.24,.33,.28)][r.integers(5)]);X+=w_+r.integers(0,5)
        if r.random()<.14:X+=60
    for cx,cy,rr,c in((1590,440,30,(.80,.77,.70)),(1690,452,20,(.42,.10,.14)),(1800,430,38,(.20,.27,.36))):cv2.circle(im,(cx,cy),rr,c,-1)
    for _ in range(90):                                                                                                 # plant
        a=r.uniform(-2.7,-.45);l=r.uniform(110,270);e=(int(1330+np.cos(a)*l),int(560+np.sin(a)*l));cv2.ellipse(im,((e[0]+1330)//2,(e[1]+560)//2),(int(l/2),int(r.uniform(9,20))),np.degrees(a),0,360,tuple(float(v) for v in np.array([.10,.145,.085])*r.uniform(.6,1.7)),-1)
    box(1280,560,1384,760,(.70,.66,.60));im[960:]=np.array([.20,.145,.10],f32)*(1.1-.5*(x[960:,:,None]/W))               # pot, floor
    s=im
    for k in(61,45,31): s=cv2.filter2D(s,-1,(lambda d:d/d.sum())(cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k)).astype(f32)),borderType=cv2.BORDER_REPLICATE)
    return s.astype(f32)
WALL=wall();TAB=table()
VIG=(lambda y,x:(1-.20*np.clip(((x-W/2)/(W*.62))**2+((y-H/2)/(H*.72))**2,0,1.4)**1.4)[...,None].astype(f32))(*np.mgrid[0:H,0:W])
def tone(x):
    """film curve, with a touch of glow and lens falloff"""
    x=np.maximum(x,0).astype(f32)
    if x.shape[:2]==(H,W):x=(x+.05*cv2.GaussianBlur(np.maximum(x-.75,0),(0,0),14))*VIG
    x=x*.80;x=x*(2.51*x+.03)/(x*(2.43*x+.59)+.14);return np.clip(x,0,1)**(1/2.2)
RED,GRN=np.array([.88,.030,.030]),np.array([.035,.52,.085])
