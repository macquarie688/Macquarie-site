"""small 3D organs for the levels. python3 organs.py"""
import sys;sys.argv=['x'];sys.path.insert(0,'/home/claude/m/r8')
from spine import *
from PIL import Image
os.chdir(P8);vnn=model.vn
def tubep(p,P,R,n=7,k=5):
    Q=spl(P,n);r=np.interp(np.linspace(0,1,len(Q)),np.linspace(0,1,len(R)),R);f=None
    for i in range(len(Q)-1):
        g=cap(p,Q[i],Q[i+1],r[i],r[i+1]);f=g if f is None else (np.minimum(f,g) if k<=0 else smin(f,g,k))
    return f
bump=lambda p,s,a:a*vnn(p[0]/s,p[1]/s,p[2]/s)
def m2(p):return [np.abs(p[0]),p[1],p[2]]
O={}
def heart():
    b=lambda p:smin(smin(smin(cap(p,(-10,22,0),(30,-52,8),50,20),ell(p,(34,16,-4),(36,40,34)),16),ell(p,(-40,18,0),(28,36,30)),12),ell(p,(2,-8,18),(36,42,28)),14)-1+1.2*np.exp(-((p[0]+.55*p[1]+4)/4)**2)*(p[2]>8)*(p[1]<34)*2
    return [(b,0),(lambda p:tubep(p,[(-2,40,0),(-4,72,2),(16,96,-2),(42,88,-10),(50,60,-16)],[16,15,14,13,12]),1),(lambda p:np.minimum(cap(p,(6,94,-2),(4,116,-4),6,5.5),np.minimum(cap(p,(18,96,-4),(20,118,-6),5.5,5),cap(p,(32,93,-8),(38,114,-10),5.5,5))),1),(lambda p:tubep(p,[(14,34,20),(18,58,16),(36,72,4),(64,72,-6)],[15,13,11.5,10]),2),(lambda p:np.minimum(cap(p,(-40,30,-4),(-38,104,-8),12,11),cap(p,(-42,-6,-10),(-40,-56,-12),12,11)),2),(lambda p:np.minimum(tubep(p,[(10,30,37),(6,6,47),(20,-24,38),(34,-50,25)],[2.6,2.6,2.2,1.6],6,2),tubep(p,[(8,16,45),(-14,4,47),(-30,-12,38)],[2.2,2,1.6],6,2)),3)]
def lungs():
    def l(g):
        def f(p):
            x=p[0]*g;q=[x,p[1],p[2]];b=smin(ell(q,(46,-14,0),(36,74,38)),ell(q,(38,34,0),(27,46,30)),20);b=smax(b,-ell(q,(4,-10,0),(26,90,60)),10)
            if g>0:b=smax(b,-ell(q,(14,-34,18),(28,34,40)),10)
            b=smax(b,-ell(q,(48,-104,0),(52,42,60)),9);d=np.abs(q[1]-(.55*(q[0]-46)-8 if g>0 else .4*(q[0]-46)-20));b=b+2.6*np.exp(-(d/2.4)**2)
            if g<0:b=b+2.6*np.exp(-(np.abs(q[1]-22+.1*q[0])/2.4)**2)*(q[1]>0)
            return b
        return f
    tr=lambda p:np.minimum(cap(p,(0,108,0),(0,38,0),9.5,9.5)-1.6*np.maximum(np.sin(p[1]*.62),0),np.minimum(cap(p,(0,38,0),(28,8,0),8,6),cap(p,(0,38,0),(-28,8,0),8,6)))
    return [(l(1),0),(l(-1),0),(tr,1)]
def oeso():
    t=lambda p:tubep(p,[(0,112,0),(-3,60,0),(3,10,0),(0,-40,2),(12,-72,4),(34,-86,4)],[13,11.5,12,12,15,26])+1.2*np.sin(np.arctan2(p[2],p[0])*6)*.8-bump(p,14,1.2)
    return [(lambda p:smax(t(p),p[1]-108,3),0),(lambda p:smax(ell(p,(52,-84,0),(46,34,34)),p[0]-88,4),1),(lambda p:smax(np.sqrt(p[0]**2+p[2]**2)-8.5,np.abs(p[1]-107)-3,1),2)]
def diaph():
    def dome(p,k):
        x,y,z=p;q=[np.abs(x),y,z];return smin(ell(q,(44,-8,0),(62-k,62-k,66-k)),ell(p,(0,-8,0),(70-k,50-k,60-k)),16)
    rib=lambda p:1.3*np.sin(np.arctan2(p[0],np.maximum(p[1]+70,1))*46)*np.clip((44-p[1])/30,0,1)
    f=lambda p:smax(smax(dome(p,0)+rib(p),-dome(p,10),2),-(p[1]+26-10*(p[0]/100)**2),4)
    return [(f,0),(lambda p:smax(smax(dome(p,-1.2),-dome(p,9),2),(np.sqrt((p[0]/60)**2+((p[1]-52)/26)**2)-1)*24,4),1)]
def stomach():
    return [(lambda p:smin(ell(p,(40,46,0),(37,40,33)),tubep(p,[(42,44,0),(44,6,2),(26,-34,4),(-10,-52,4),(-44,-40,2),(-64,-20,0)],[34,38,34,25,16,12],6,14),20)-bump(p,26,1.6),0),(lambda p:cap(p,(8,112,-4),(18,60,-2),11,13),1),(lambda p:tubep(p,[(-62,-22,0),(-78,-8,0),(-84,-34,0),(-78,-66,0)],[13,13,12.5,12]),1)]
def liver():
    def f(p):
        b=smin(ell(p,(-32,6,0),(72,56,48)),ell(p,(38,22,2),(62,34,34)),26);b=smax(b,-(p[1]+30-.34*(p[0]+10)),14);return b+3.2*np.exp(-((p[0]-14)/2.6)**2)*(p[2]>0)-bump(p,40,1.5)
    return [(f,0),(lambda p:smin(cap(p,(-26,-22,20),(-34,-44,24),12,17),cap(p,(-26,-22,20),(-14,-8,10),9,5),6),1)]
def gall():
    return [(lambda p:tubep(p,[(16,54,0),(6,34,0),(-4,6,0),(-10,-34,0),(-10,-48,0)],[7,15,28,37,32],7,10),0),(lambda p:tubep(p,[(16,54,0),(26,72,0),(42,80,0),(48,56,0),(50,0,0),(46,-60,0)],[7.5,6.5,6.5,7,7,7]),1),(lambda p:np.minimum(cap(p,(42,80,0),(28,112,0),6.5,6),cap(p,(44,80,0),(64,110,0),6.5,6)),1)]
def panc():
    return [(lambda p:tubep(p,[(-62,-26,0),(-56,2,0),(-26,8,4),(20,14,2),(62,30,0),(92,44,-4)],[28,30,22,20,17,8],7,10)-3.4*np.abs(vnn(p[0]/13,p[1]/13,p[2]/13))-bump(p,8,1.2),0),(lambda p:tubep(p,[(-70,50,-6),(-96,34,-6),(-98,-20,-6),(-88,-56,-6),(-52,-66,-6),(-10,-58,-8)],[13,14,14,14,14,13]),1)]
def spleen():
    return [(lambda p:smax(ell([p[0]*.85+p[1]*.5,p[1]*.85-p[0]*.5,p[2]],(0,0,0),(46,82,36)),-ell([p[0]*.85+p[1]*.5,p[1]*.85-p[0]*.5,p[2]],(-46,4,16),(24,40,30)),12)-bump(p,30,1.4),0),(lambda p:np.minimum(tubep(p,[(-22,2,16),(-52,6,14),(-84,0,8)],[7,6.5,6]),cap(p,(-26,-14,16),(-62,-20,12),5,5)),1),(lambda p:tubep(p,[(-24,16,16),(-54,20,14),(-84,20,8)],[6.5,6.5,6]),2)]
def small():
    P=[(-20,78,0),(30,80,8)];ys=[58,36,14,-8,-30,-52]
    for i,y in enumerate(ys):
        s=1 if i%2==0 else -1;w=[58,68,70,66,56,40][i];P+=[(s*w,y+8,6),(s*w*.35,y,26),(-s*w*.35,y-3,26)]
    P+=[(-34,-72,6),(-62,-66,-4)];return [(lambda p:tubep(p,P,[13.5]*2,5,0)+1.0*np.sin((p[0]+p[1]*.4)*.55),0)]
def large():
    P=[(-70,-60,0),(-74,0,0),(-72,56,0),(-46,70,8),(0,54,12),(44,72,8),(74,72,0),(76,10,0),(72,-44,0),(44,-66,0),(14,-58,2),(2,-80,0),(0,-112,0)];Q=spl(P,9);L_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]
    def f(p):
        g=None
        for i in range(len(Q)-1):
            t=i/(len(Q)-2);r=lambda s:(21-5.5*t)*(1-.16*(np.cos(s*2*np.pi/21)>.55))
            h=cap(p,Q[i],Q[i+1],r(L_[i]),r(L_[i+1]));g=h if g is None else smin(g,h,3)
        return g
    return [(f,0),(lambda p:tubep(p,[(-62,-78,4),(-54,-96,6),(-62,-110,4)],[6,5,4]),1),(lambda p:cap(p,(-52,-44,2),(-20,-40,4),10,9),1)]
def kidney():
    def k(g):
        def f(p):
            x=p[0]*g;q=[x-.12*p[1],p[1],p[2]];return smax(ell(q,(50,2,0),(32,56,26)),-ell(q,(17,0,6),(16,22,30)),12)
        return f
    ad=lambda p:(lambda q:smin(ell(q,(50,58,0),(26,13,13)),ell(q,(44,70,0),(12,14,10)),8))(m2(p));ur=lambda p:(lambda q:np.minimum(tubep(q,[(30,-4,4),(20,-24,4),(18,-70,2),(12,-112,0)],[8,6.5,5,5]),1e3))(m2(p))
    return [(k(1),0),(k(-1),0),(ad,1),(ur,2),(lambda p:np.minimum(cap(p,(-9,104,-8),(-9,-112,-8),8,8),cap(p,(-9,8,-6),(-34,6,0),6,5)),4),(lambda p:np.minimum(cap(p,(9,104,-8),(9,-112,-8),8,8),cap(p,(9,14,-6),(34,10,0),5.5,4.5)),3)]
def bladder():
    return [(lambda p:smin(ell(p,(0,0,0),(62,54,48)),cap(p,(0,-46,0),(0,-84,0),20,9),20)-bump(p,28,1.6),0),(lambda p:(lambda q:tubep(q,[(40,34,-14),(58,54,-14),(56,88,-12),(50,112,-10)],[6.5,6.5,6,6]))(m2(p)),1),(lambda p:cap(p,(0,-84,0),(0,-110,0),8,8),1)]
def womb():
    return [(lambda p:smin(ell(p,(0,14,0),(35,42,28)),cap(p,(0,-20,0),(0,-62,0),19,17),18),0),(lambda p:cap(p,(0,-62,0),(0,-104,0),20,24),1),(lambda p:(lambda q:smin(tubep(q,[(24,38,0),(48,56,0),(76,52,2),(90,30,4)],[8.5,7,7,9.5]),cap(q,(90,30,4),(94,14,4),10,14),6))(m2(p)),0),(lambda p:ell(m2(p),(70,8,8),(17,13,13))-bump(p,9,1.4),2),(lambda p:cap(m2(p),(30,20,0),(56,10,6),4,4),1)]
def eye():
    s=lambda p:np.sqrt(p[0]**2+p[1]**2+p[2]**2)-68;c=lambda p:np.sqrt(p[0]**2+p[1]**2)
    return [(lambda p:smax(s(p),-(c(p)-31),2),0),(lambda p:smax(s(p)+2,np.maximum(c(p)-31,-(c(p)-13)),1)+.8*np.sin(np.arctan2(p[1],p[0])*30),1),(lambda p:smax(s(p)+3,np.maximum(c(p)-13,-p[2]),1),2)]
C=lambda *a:np.array(a,float)
# dark, mid, light for each part
COL=dict(heart=[(C(.38,.02,.04),C(.80,.13,.13),C(1,.62,.52)),(C(.45,.03,.03),C(.90,.22,.16),C(1,.70,.60)),(C(.08,.12,.32),C(.27,.40,.75),C(.72,.82,1)),(C(.6,.25,.05),C(.98,.72,.35),C(1,.92,.7))],
lungs=[(C(.45,.12,.16),C(.90,.48,.50),C(1,.82,.80)),(C(.40,.34,.28),C(.86,.80,.72),C(1,.98,.93))],oeso=[(C(.45,.12,.12),C(.88,.45,.40),C(1,.80,.72)),(C(.42,.14,.10),C(.86,.50,.38),C(1,.82,.68)),(C(.2,.02,.03),C(.4,.07,.08),C(.6,.2,.2))],
diaph=[(C(.40,.06,.07),C(.80,.26,.24),C(1,.66,.58)),(C(.50,.38,.30),C(.92,.82,.70),C(1,.97,.90))],stomach=[(C(.45,.12,.10),C(.93,.50,.42),C(1,.82,.72)),(C(.45,.18,.14),C(.90,.60,.50),C(1,.86,.78))],liver=[(C(.26,.05,.03),C(.62,.20,.13),C(.95,.62,.48)),(C(.10,.22,.05),C(.42,.62,.20),C(.85,.95,.6))],
gall=[(C(.10,.24,.05),C(.42,.65,.20),C(.88,.97,.62)),(C(.32,.30,.06),C(.74,.76,.32),C(.98,.98,.72))],panc=[(C(.48,.26,.06),C(.95,.70,.34),C(1,.93,.70)),(C(.45,.16,.13),C(.90,.56,.48),C(1,.84,.76))],spleen=[(C(.24,.04,.12),C(.58,.18,.32),C(.94,.62,.70)),(C(.45,.03,.03),C(.90,.22,.16),C(1,.7,.6)),(C(.08,.12,.32),C(.27,.40,.75),C(.72,.82,1))],
small=[(C(.48,.16,.14),C(.95,.58,.50),C(1,.87,.80))],large=[(C(.45,.16,.10),C(.90,.52,.38),C(1,.84,.70)),(C(.45,.16,.14),C(.95,.60,.52),C(1,.86,.8))],kidney=[(C(.32,.05,.05),C(.70,.20,.18),C(.98,.62,.54)),(C(.50,.32,.05),C(.96,.76,.32),C(1,.95,.68)),(C(.48,.38,.12),C(.95,.86,.50),C(1,.98,.80)),(C(.45,.03,.03),C(.88,.20,.15),C(1,.7,.6)),(C(.08,.12,.32),C(.27,.40,.75),C(.72,.82,1))],
bladder=[(C(.46,.22,.12),C(.95,.68,.45),C(1,.92,.76)),(C(.48,.36,.14),C(.95,.84,.52),C(1,.97,.8))],womb=[(C(.45,.10,.14),C(.90,.42,.46),C(1,.80,.78)),(C(.48,.18,.20),C(.93,.58,.58),C(1,.86,.84)),(C(.50,.38,.24),C(.96,.88,.72),C(1,.99,.92))],
eye=[(C(.50,.44,.44),C(.95,.93,.91),C(1,1,1)),(C(.10,.05,.03),C(.42,.24,.12),C(.82,.58,.36)),(C(.02,.02,.03),C(.05,.05,.07),C(.5,.5,.55))])
FN=dict(eye=eye,heart=heart,lungs=lungs,oeso=oeso,diaph=diaph,stomach=stomach,liver=liver,gall=gall,panc=panc,spleen=spleen,small=small,large=large,kidney=kidney,bladder=bladder,womb=womb);S=168
if __name__=='__main__':
    out=[];t0=time.time()
    for n,fn in FN.items():
        P=[]
        for f,c in fn():
            m=model.mesh(f,(-130,-125,-85),(130,128,85),2.2);P.append((smooth(m,2),m[0]*1.4,22,np.full(len(m[0]),float(c+1),f32)))
        A=np.vstack([m[0][0] for m in P]);lo,hi=A.min(0),A.max(0);cx,cy=(lo[0]+hi[0])/2,(lo[1]+hi[1])/2;R=max(hi[0]-lo[0],hi[1]-lo[1])/2*1.05;Z=S*2/(2*R)
        yw=np.radians(-14);P=[(yaw(m,yw,cx),r,k,t) for m,r,k,t in P];ps=[(m,r,k,None) for m,r,k,t in P];b=show(Z,S*2,S*2,cx,cy,ps,ao=40);i=show(Z,S*2,S*2,cx,cy,P,occ=False,shadow=False)[2];d=lambda x:cv2.resize(x,(S,S),interpolation=cv2.INTER_AREA)
        lum=tn(b[0])@np.array([.3,.6,.1]);g=np.clip((lum-.22)/.72,0,1)[...,None];I=np.rint(i).astype(int);col=np.zeros((*I.shape,3))
        for c,(a_,m_,h_) in enumerate(COL[n]):
            k=(I==c+1)[...,None];col+=k*np.where(g<.66,a_+(m_-a_)*(g/.66),m_+(h_-m_)*(np.maximum(g-.66,0)/.34)**1.6)
        al=np.clip(b[1],0,1)*(I>0);D=d((col*al[...,None]).astype(f32));a=d(al.astype(f32));out.append(np.dstack([D/np.maximum(a,1e-3)[...,None],a]));print(n,round(time.time()-t0,1),flush=True)
    np.save('organs.npy',np.array(out).astype(np.float16));J=np.hstack(out);im=Image.fromarray((np.clip(J,0,1)*255+.5).astype('u1'));im.save('organs.webp',quality=84,method=6,alpha_quality=90);print(im.size,os.path.getsize('organs.webp'))
    bg=np.array([.34,.063,.14]);J=J[...,:3]*J[...,3:]+bg*(1-J[...,3:]);h=8*S;J=np.pad(J,((0,0),(0,16*S-J.shape[1]),(0,0)));cv2.imwrite('o.png',(np.vstack([J[:,:h],J[:,h:]])[...,::-1]*255).astype('u1'))
