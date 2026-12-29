"""whole spine, C1 to tailbone, with pelvis and nerves. python3 spine.py build | view YAW Z"""
import sys,os,pickle,time
sys.path.insert(0,'/home/claude/m/r4');_a=sys.argv;sys.argv=['x']
os.chdir('/home/claude/m/r4')
import scene,model
from scene import *
from model import smin,smax,ell,cap,path,tab
from force import smooth
sys.argv=_a
P8='/home/claude/m/r8/'
# centre line of sacrum and tailbone: (along the spine, front)
SC=np.array([[2,0],[-28,-7],[-58,-21],[-86,-33],[-110,-37],[-130,-33]],float);CC=np.array([[-137,-31],[-150,-25],[-163,-14],[-173,-1]],float)
def curve(P,n=40):
    from scipy.interpolate import CubicSpline
    t=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];t/=t[-1];return CubicSpline(t,P)(np.linspace(0,1,n)),np.linspace(0,1,n)
def local(p,P):
    """nearest place on the centre line: how far along, and how far in front"""
    C,T=curve(P,28);a,o=p[0],p[1];best=np.full(a.shape,1e9,f32);t=np.zeros(a.shape,f32);d=np.zeros(a.shape,f32)
    for i in range(len(C)-1):
        A,B=C[i],C[i+1];e=B-A;L_=np.hypot(*e);e/=L_;q=(a-A[0])*e[0]+(o-A[1])*e[1];lo=-1e9 if i==0 else 0;hi=1e9 if i==len(C)-2 else L_;q=np.clip(q,lo,hi);dx,dy=a-A[0]-q*e[0],o-A[1]-q*e[1];r=np.hypot(dx,dy);m=r<best;best=np.where(m,r,best);t=np.where(m,T[i]+(T[i+1]-T[i])*q/L_,t);d=np.where(m,r*np.sign(dy*-e[0]+dx*e[1]),d)
    return t,d
def sac(p):
    a,o,z=p;t,d=local(p,SC);az=np.abs(z);w=tab([[-.3,74],[0,75],[.18,73],[.34,64],[.55,46],[.8,29],[1,19],[1.3,15]],t);k=tab([[-.3,25],[0,25],[.2,21],[.5,14],[.8,9.5],[1,7.5],[1.3,6]],t)
    arch=7*(az/np.maximum(w,1))**2*np.clip(1-t,0,1);r=((np.abs((d+arch)/k))**2.2+(az/w)**2.6+1e-9)**(1/2.2);f=(r-1)*np.minimum(k,w)*.9
    f=smax(f,-t*138-1+4*(az/70)**2*0-(az>38)*0+np.clip((az-34)/40,0,1)*9,4);f=smax(f,(t-1.0)*138,4)
    C,_=curve(SC,28);at=lambda u:C[int(round(u*27))]
    for i,(u,zz,rr) in enumerate(((.20,30,6.4),(.42,25,5.8),(.63,20,5.),(.82,15.5,4.2))):      # holes for the nerves, front and back
        c=at(u);f=smax(f,-cap([a,o,az],(c[0],c[1]-60,zz),(c[0],c[1]+60,zz),rr),3.5)
    for i,u in enumerate((.12,.32,.52,.70)):
        c=at(u);kk=[24,19,14,10.5][i];f=smin(f,ell(p,(c[0]-3,c[1]-kk-3,0),(11,9.5-i,4.2)),7);f=smin(f,ell([a,o,az],(c[0]-2,c[1]-kk+1,13-1.5*i),(9,4.5,4)),5);f=smin(f,ell([a,o,az],(c[0]-2,c[1]-kk+3,43-6*i),(9,5,6)),7)
    f=smin(f,cap([a,o,az],(-14,-18,24),(12,-34,24),9.5,7),8)
    for g in(.33,.55):c=at(g);f=f+1.2*np.exp(-((t-g)/.018)**2)*(az<w*.45)*(d>0)
    return f
def coc(p):
    a,o,z=p;t,d=local(p,CC);w=tab([[-.2,14],[0,14.5],[.3,10.5],[.6,8],[1,5]],t);k=tab([[-.2,6.6],[0,6.8],[.5,5.6],[1,4.2]],t);f=(np.sqrt((d/k)**2+(z/w)**2+1e-9)-1)*np.minimum(k,w);L_=46
    f=smax(f,np.maximum(-t*L_-1,(t-1)*L_-1),4)
    for g in(.36,.66):f=f+2.*np.exp(-((t-g)/.045)**2)
    return smin(f,cap([a,o,np.abs(z)],(-141,-31,9),(-138,-33,17),3.4,2.6),4)
def ili(p):
    """one hip bone wing, z to the outside; joins the sacrum at the SI joint"""
    a,o,z=p
    # the wing: a thin curved plate, seen from the side it is a fan
    ph=(o+20)/150.;mid=88+tab([[-1.0,0],[-.45,4],[0,30],[.5,72],[1.0,104],[1.4,112]],ph)+.12*(a+20)+18*np.clip((a-20)/80,0,1)**2
    th=tab([[-160,15],[-90,15],[-30,8],[30,6],[80,9.5],[104,10]],a)+4*np.exp(-((o+52)/26)**2)
    crest=tab([[-120,8],[-95,38],[-60,68],[-10,92],[50,99],[100,86],[135,56],[150,22]],o);low=tab([[-120,-6],[-95,-34],[-66,-58],[-40,-78],[-5,-92],[40,-112],[90,-108],[130,-50],[150,0]],o)
    f=np.abs(z-mid)-th;f=smax(f*.86,(a-crest)*.8,9);f=smax(f,(low-a)*.8,9);f=smax(f,np.maximum(-o-112,o-146),8)
    q=[a,o,z-mid];f=smin(f,path([a,o,z],[(24,-96,86),(52,-74,96),(82,-20,122),(94,40,160),(84,104,196),(58,132,206)],[9,10,10.5,11,11,10],k=10),10)
    f=smin(f,ell(p,(-104,52,128),(44,40,36)),22);f=smax(f,-ell(p,(-116,56,166),(33,32,30)),6)                 # hip socket
    f=smin(f,path(p,[(-120,38,122),(-170,14,112),(-214,2,104)],[26,22,20],k=14),14)                              # sitting bone
    f=smin(f,path(p,[(-108,78,112),(-128,112,70),(-150,120,22)],[18,13,14],k=12),14);f=smin(f,path(p,[(-150,120,22),(-186,84,60),(-214,20,98)],[12,10,16],k=10),10)
    f=smin(f,ell(p,(-24,-62,80),(30,26,12)),12)                                                                   # rough patch behind the joint
    return smax(f,-(z-70),4)
def sij(p):
    """the joint itself: a thin ear-shaped pad between sacrum and hip bone"""
    a,o,z=p;C=lambda c,r:ell([a,o,z*0],(c[0],c[1],0),(r[0],r[1],1e3))
    e=smin(ell([a,o,0*z],(-24,-10,0),(24,15,1e3)),ell([a,o,0*z],(-50,-26,0),(20,17,1e3)),8);return smax(e,np.abs(z-(77-.12*np.abs(a+20)))-5.5,3)
def build():
    real=model.mesh;t0=time.time()
    def res(k):return lambda fn,lo,hi,h:real(fn,lo,hi,k)
    B={}
    for k,r in dict(L=.72,T=.62,C=.5,C1=.5).items():
        model.mesh=res(r);B[k]=smooth(model.bone(k));print(k,len(B[k][0]),time.time()-t0,flush=True)
    model.mesh=res(.5);B['C7']=smooth(model.bone('C',sp=30));B['C2']=smooth(model.bone('C',sp=22))
    B['S']=smooth(real(sac,(-136,-80,-86),(26,34,86),1.));B['CO']=smooth(real(coc,(-186,-46,-26),(-130,14,26),.6));print('sacrum',time.time()-t0,flush=True)
    B['IL']=smooth(real(ili,(-245,-130,64),(118,160,226),1.6));B['SJ']=smooth(real(sij,(-84,-50,60),(8,14,92),.7));model.mesh=real;print({k:len(v[0]) for k,v in B.items()},time.time()-t0)
    pickle.dump(B,open(P8+'bones.pkl','wb'))
LS=[-190,0,70,95,145,190,240,290,340,400,470,540,610,680,712,738,768,800,840,890,940,990];LN=[33,33,30,24,9,0,-9,-15,-17,-15,-6,5,17,25,27,26,20,11,4,0,-3,-4]
def pose():
    n=int(np.ceil(988/4))+1;s=(np.arange(n)+.5)*4;ln=PI(LS,LN)(np.clip(s,-190,990))*np.pi/180;p=Pose(-(np.pi/2+ln),(0,0),'sag');p.hot='';return p
NAMES=['L5','L4','L3','L2','L1']+[f'T{12-i}' for i in range(12)]+[f'C{7-i}' for i in range(7)]
def tube(P,r,m=12):
    P=np.array(spl(P,8));t=np.gradient(P,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9;u=np.cross(t,[0,0,1.]);u/=np.linalg.norm(u,axis=1,keepdims=True)+1e-9;w=np.cross(t,u);a=np.linspace(0,2*np.pi,m);R=np.interp(np.linspace(0,1,len(P)),np.linspace(0,1,len(r)),r)[:,None,None];N=np.cos(a)[None,:,None]*u[:,None]+np.sin(a)[None,:,None]*w[:,None];return strip(P[:,None]+N*R,N)
def parts(p,B):
    """list of (level, mesh, rest, material, tint)"""
    out=[];rot={e[1]:0. for e in VERT}
    for nm,(k,q,ty,hh,g,sc,i) in zip(NAMES,VERT):
        m=B[k];out.append((nm,p.rigid(m,q,sc=sc),m[0]+np.array([q*3.1,0,0],f32),8))
        # nerve that leaves under this bone (in the neck, above it)
        w={'L':1.,'T':.60,'C':.56,'C7':.56,'C2':.56,'C1':.6}[k];dn=-1 if ty!='C' else .35
        for g_ in(1,-1):
            if k=='C1':P=[(4,-16,16),(3,-22,30),(-6,-16,44),(-18,-10,54)]
            elif ty=='C':P=[(9,-20,8),(8,-15,18),(2,-6,27),(-14,2,38),(-34,4,48)]
            elif ty=='T':P=[(-6,-28,6),(-14,-24,13),(-19,-15,24),(-22,-14,40),(-30,-10,58)]
            else:P=[(-8,-34,8),(-15,-29,17),(-24,-18,30),(-44,-2,42),(-70,12,52)]
            P=np.array(P,float)*[1,1,g_];r=np.array([3.2,4.6,3.6,2.8,1.4])*(1.25 if ty=='L' else .8 if ty=='T' else .82);t=tube(P,r[:len(P)] if len(P)==5 else r[[0,1,2,4]]);out.append((nm,p.rigid(t,q),t[0],21))
    D=discs(p,rot)
    for i,(d,ty) in enumerate(D):                 # disc i sits under bone i; it lights with the bone above it
        if i<len(NAMES)-1:out.append((NAMES[i],d,d[0],9))
    R=lambda m,g=1:p.rigid((m[0]*np.array([1,1,g],f32),m[1]*np.array([1,1,g],f32),m[2]),S0+3)
    out.append(('S1',R(B['S']),B['S'][0],8));out.append(('CO',R(B['CO']),B['CO'][0],8))
    for g in(1,-1):
        out.append(('IL',R(B['IL'],g),B['IL'][0],8));out.append(('SI',R(B['SJ'],g),B['SJ'][0],9))
        for i,(u,zz) in enumerate(((-26,30),(-54,25),(-80,20))):
            c=[-14,-24,-33][i];t=tube(np.array([(u+6,c+2,zz*.6*g),(u,c-6 if 0 else c+16,zz*g),(u-22,c+24,(zz+12)*g),(u-56,c+30,(zz+18)*g)],float),[3,5,4.2,1.8]);out.append(('S1',R(t),t[0],21))
    return out
def yaw(m,th,X0):
    c,s=np.cos(th),np.sin(th);f=lambda v,o:np.stack([(v[:,0]-o)*c+v[:,2]*s+o,v[:,1],v[:,2]*c-(v[:,0]-o)*s],-1).astype(f32);return f(m[0],X0),f(m[1],0.),m[2]
def setup(w,h,ss):
    """flat lens, no tilt, any picture size"""
    scene.W,scene.H,scene.SS=w,h,ss;scene.FO=1e6;scene.PH=0.
def show(Z,wd,ht,cx,cy,ps,mode='sag',ao=26,shadow=True,occ=True):
    """ps: list of (mesh,rest,mat,tint); cx,cy: world point in the middle of the picture"""
    setup(wd,ht,2);dx=780+(wd/2-780)/Z-cx;dy=-(1040+(ht/2-1040)/Z)-cy;mv=lambda m:(m[0]+np.array([dx,dy,0],f32),m[1],m[2])
    q=[(mv(m),r,k,t) for m,r,k,t in ps];O=[((m[0],m[2]),{8:3,9:3,21:3,22:22}.get(k,3)) for m,r,k,t in q] if occ else None
    return draw(q,Z,mode,aoR=ao,occ=O)
def tn(x):
    x=np.maximum(x,0)*.80;x=x*(2.51*x+.03)/(x*(2.43*x+.59)+.14);return np.clip(x,0,1)**(1/2.2)
if __name__=='__main__':
    if sys.argv[1]=='build':build()
    else:
        B=pickle.load(open(P8+'bones.pkl','rb'));p=pose();PT=parts(p,B);A=np.vstack([m[0] for n,m,r,k in PT if n!='IL']);print(A.min(0),A.max(0));Z=float(sys.argv[2]);ims=[]
        for a in sys.argv[3:]:
            th=np.radians(float(a));ps=[(yaw(m,th,0),r,k,None) for n,m,r,k in PT];b=show(Z,int(520*Z),int(1420*Z),0,(A.min(0)[1]+A.max(0)[1])/2-60,ps);m=cv2.resize(b[1],None,fx=.5,fy=.5,interpolation=3)[...,None];o=cv2.resize(b[0],None,fx=.5,fy=.5,interpolation=3);ims.append(tn(o)*m+np.array([.34,.063,.14])*(1-m))
        cv2.imwrite(P8+'v.png',(np.hstack(ims)[...,::-1]*255).astype('u1'))
