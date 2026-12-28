from video import *
from armrig import SH,E,Wr
nz=lambda a:a/np.linalg.norm(a)
SH,E,Wr=[np.array(a,float) for a in(SH,E,Wr)];LU=np.linalg.norm(E-SH);LF=np.linalg.norm(Wr-E);UP=np.array([0,1.,0]);ZZ=np.array([0,0,1.])
def frame3(ax,ref):
    ax=nz(ax);b=nz(ref-ax*(ref@ax));return np.stack([ax,b,np.cross(ax,b)],1)
def put(m,o0,R0,o1,R1,g):
    v,n,t=m;R=R1@R0.T;v2=(v-o0)@R.T+o1;n2=n@R.T
    if g<0:v2=v2*[1,1,-1];n2=n2*[1,1,-1]
    return v2.astype(f32),n2.astype(f32),t
s=(np.arange(len(t1.A1))+.5)*DS;A1=t1.A1;A0=st(s)
def elbow(th):
    k=ez((s-95)/150);return A1*(1-k)+k*(-th-.10*ez((s-560)/160)-.16*ez((s-720)/150))
def shp(p):return p.skin((SH[None].astype(f32),UP[None].astype(f32),0))[0][0].astype(float)
def mkp(A,h):p=Pose(A,(400,728),'sag',h);p.hot='LC';p.scol=None;return p
lo,hi=0.,.6
for _ in range(30):
    m=(lo+hi)/2;y=shp(mkp(elbow(m),0))[1]+TY
    if y<36+LU*.985:lo=m
    else:hi=m
AE=elbow(lo);print('trunk angle on elbows',np.degrees(lo),'shoulder',shp(mkp(AE,0)))
sm=lambda t,a,b:float(ez((t-a)/(b-a)))
def poseB(t):
    u=s/L;ka=ez((np.clip((t-1.3)/2.6,0,1)-u*.15)/.85);kb=ez((np.clip((t-5.8)/3.2,0,1)-u*.25)/.75)
    A=(A0*(1-ka)+AE*ka)*(1-kb)+A1*kb;hh=-.02+.04*sm(t,7.,9.);return mkp(A,hh)
def arms(p,t):
    S=shp(p);sk=lambda q:p.skin((q[None].astype(f32),UP[None].astype(f32),0));e0=sk(E)[0][0].astype(float);w0,wn,_=sk(Wr);w0=w0[0].astype(float);wn=wn[0].astype(float)
    # resting on the belly: elbow found from shoulder and wrist
    d=w0-S;D=min(np.linalg.norm(d),LU+LF-1);ax=nz(d);x=(LU**2-LF**2+D*D)/(2*D);h=np.sqrt(max(LU**2-x*x,0));pl=e0-S;pl=nz(pl-ax*(pl@ax));eb=S+ax*x+pl*h
    ur,fr=nz(eb-S),nz(w0-eb)
    # leaning on the elbow
    dy=np.clip((-TY+36-S[1])/LU,-.985,1);hz=np.sqrt(1-dy*dy);q=sm(t,5.8,8.6);ut=np.array([-hz*np.cos(.35*q),dy,hz*np.sin(.35*q)]) if True else 0
    ft=nz(np.array([-1,-.055,-.16]))
    k=sm(t,1.3,3.6)*(1-sm(t,8.7,10.1));u=nz(ur*(1-k)+ut*k);f=nz(fr*(1-k)+ft*k+np.array([0,.55*k*(1-k)*2,.25*k*(1-k)]));e=S+u*LU
    lift=-TY+36-e[1]
    up=nz(wn*(1-k)+UP*k);R0u=frame3(E-SH,ZZ);R1u=frame3(u,nz(ZZ+.0*UP));R0f=frame3(Wr-E,UP);R1f=frame3(f,up);out=[]
    for g in(1,-1):
        out+=[(put(M['sleeve'],SH,R0u,S,R1u,g),M['sleeve'][0],1,None),(put(M['upper'],SH,R0u,S,R1u,g),M['upper'][0],3,None),(put(M['fore'],E,R0f,e,R1f,g),M['fore'][0],3,None)]
    return out
M['shirt_sag']=M['shirt2']
import scipy.sparse as sps
def soften(k,ok,it=14):
    v,n,t=M[k];e=np.vstack([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]);e=np.vstack([e,e[:,::-1]]);A=sps.csr_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(len(v),)*2);A=sps.diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1))@A;w=ok(v)[:,None]
    for _ in range(it):v=v*(1-w)+(A@v)*w
    fn=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]);m=np.zeros_like(v)
    for i in range(3):np.add.at(m,t[:,i],fn)
    m*=np.sign((m*n).sum());m/=np.linalg.norm(m,axis=1,keepdims=True)+1e-9
    for _ in range(6):m=m*(1-w)+(A@m)*w
    M[k]=(v.astype(f32),(m/np.linalg.norm(m,axis=1,keepdims=True)).astype(f32),t)
soften('head',lambda v:np.clip((-52-v[:,0])/14,0,1)*np.clip((150-v[:,1])/22,0,1))
import hair as HR
ST=HR.build(M)
def move(p,t):
    S=[]
    for P,c,w,b in ST['head']:
        n,k,_=P.shape;v=p.rigid((P.reshape(-1,3),np.ones((n*k,3),f32),None),L-6,p.head)[0].reshape(n,k,3);S.append((v,c,w,b))
    P,c,w,b=ST['fore'];n,k,_=P.shape;keep=M['fore'];M['fore']=(P.reshape(-1,3),np.ones((n*k,3),f32),np.zeros((0,3),np.int32))
    A=arms(p,t);M['fore']=keep;S.append((A[2][0][0].reshape(n,k,3),c,w,b));return S
class VB(V):
    def __init__(v):
        super().__init__('B');v.ti=[title(c,(14,106,48) if i==3 else (43,10,20),False) for i,c in enumerate(('Neck and low back together','First, lean back onto both elbows','Then lean back onto the neck orthotic','Both curves supported together'))]
    def frame(v,t):
        Z=1+.2*sm(t,6.6,9.9);key=(round(t,4) if 1.3<t<10.1 else (0 if t<=1.3 else 1))
        if key!=v.key:
            tt=min(max(t,1.3),10.1);p=poseB(tt);I=[i for i in items(p,v.bl,'sag') if i[1] is not M['arm'][0]]+arms(p,tt);b=draw(I,Z,'sag',hair=move(p,tt));bm=dn(b[1])[...,None];v.o=dn(b[0])+WALL*(1-bm);sp=spine(p)
            r=draw(sp,Z,'sag',aoR=26,tint=RED,tk=.92);g=draw(sp,Z,'sag',aoR=26,tint=GRN,tk=.92) if t>10 else r
            a=dn(r[1]);f=cv2.dilate(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)));h=np.clip(cv2.GaussianBlur(f,(0,0),15*Z)*1.35,0,1)**1.15*.66;hot=dn(np.clip(r[2],0,1));v.hot=np.clip(cv2.GaussianBlur(cv2.dilate(hot,np.ones((9,9),'u1')),(0,0),17*Z)*1.25,0,1)[...,None]
            v.h,v.a,v.r,v.g,v.key=h[...,None],a[...,None],dn(r[0]),dn(g[0]),key
        ok=sm(t,10.3,11.7);pu=.5+.5*np.cos((t-11.7)*2.6) if t>11.7 else ok
        o=v.o*(1-v.h)+np.array([.62,.64,.66],f32)*v.h;gc=np.array([.95,.10,.08],f32)*(1-ok)+np.array([.12,.80,.22],f32)*ok;hh=v.hot*(.30+.26*pu);o=o*(1-hh)+gc*hh;o=o*(1-v.a)+v.r*(1-ok)+v.g*ok
        x=over(tone(o),v.br,1)
        for L_,(a,b) in zip(v.ti,((.2,1.3),(1.7,5.4),(5.8,10.2),(10.7,99))):
            c=cap(t,a,b)
            if c>0:x=over(x,L_,c)
        la=sm(t,.35,.85)
        if la>0:x=over(x,pills([(n,(q-780)*Z+780,(TY+14-1040)*Z+1040) for n,q in v.lab]),la)
        return (np.clip(x,0,1)*255+.5).astype('u1')
if __name__=='__main__':
    v=VB()
    if sys.argv[1]=='s':
        for t in map(float,sys.argv[2:]):cv2.imwrite(f'b{t}.png',v.frame(t)[...,::-1])
    else:                                   # one part of the frames, so two can run side by side
        a,b=int(sys.argv[2]),int(sys.argv[3]);ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','16','-preset','veryfast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'part{a}.mp4'],stdin=subprocess.PIPE)
        for i in range(a,b):ff.stdin.write(v.frame(i/30).tobytes());(i%30==0) and print(i,time.strftime('%H:%M:%S'),flush=True)
        ff.stdin.close();assert ff.wait()==0;print('done',flush=True)
