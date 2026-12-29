"""spine picture, one lit picture per level, figure. python3 make.py"""
import sys;sys.argv=['x'];sys.path.insert(0,'/home/claude/m/r8')
from spine import *
import json
from PIL import Image
os.chdir(P8);LV=[f'C{i}' for i in range(1,8)]+[f'T{i}' for i in range(1,13)]+[f'L{i}' for i in range(1,6)]+['S1','SI','CO']
K=2.6;TH=np.radians(-45);B=pickle.load(open('bones.pkl','rb'));p=pose();PT=[(n,yaw(m,TH,0),r,k) for n,m,r,k in parts(p,B)]
X0,X1,Y0,Y1=-205,175,-232,952;WD,HT=int((X1-X0)*K)//2*2,int((Y1-Y0)*K)//2*2;cx,cy=(X0+X1)/2,(Y0+Y1)/2
dn2=lambda x:cv2.resize(x,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
def pic(ps,**k):
    b=show(K,WD,HT,cx,cy,ps,ao=30,**k);m=np.clip(dn2(b[1]),0,1);return tn(dn2(b[0])/np.maximum(m,1e-3)[...,None]),m,b[2]
SP=[q for q in PT if q[0]!='IL'];IL=[q for q in PT if q[0]=='IL']
t0=time.time();rgb,al,_=pic([(m,r,k,None) for n,m,r,k in SP]);print('spine',time.time()-t0,flush=True)
ir,ia,_=pic([(m,r,k,None) for n,m,r,k in IL]);print('pelvis',flush=True)
ID={n:i+1 for i,n in enumerate(LV)};_,_,idm=pic([(m,r,8,np.full(len(r),float(ID[n]),f32)) for n,m,r,k in SP],occ=False,shadow=False);idm=np.rint(idm).astype(int)
# base: hip bones as a faint shadow behind and over
def over_(c,a,c2,a2):
    A=a2+a*(1-a2);return (c2*a2[...,None]+c*(a*(1-a2))[...,None])/np.maximum(A,1e-3)[...,None],A
ga=ia*.30;c,A=over_(ir,ia*.20,rgb,al);c,A=over_(c,A,ir,ga*(al>.02)*.55)
def save(c,a,f,q=84):
    im=Image.fromarray(np.dstack([(np.clip(c,0,1)*255+.5).astype('u1'),(np.clip(a,0,1)*255+.5).astype('u1')]));im.save(f,quality=q,method=6,alpha_quality=88);print(f,im.size,os.path.getsize(f),flush=True)
save(c,A,'spine.webp',80)
# lit version of each level: hot bone, brighter nerve, soft glow around it
lum=rgb@np.array([.3,.6,.1]);g=np.clip((lum-.18)/.78,0,1)[...,None];lo,mi,hi=np.array([.55,.03,.05]),np.array([1.,.30,.20]),np.array([1.,.86,.70]);hot=np.where(g<.62,lo+(mi-lo)*(g/.62),mi+(hi-mi)*((g-.62)/.38))
_,_,nv=pic([(m,r,8,np.full(len(r),2. if k==21 else 1.,f32)) for n,m,r,k in SP],occ=False,shadow=False);yk=np.clip(dn2((np.rint(nv)==2).astype(f32)),0,1)[...,None];hot=hot*(1-yk)+(np.array([1.,.86,.36])*(.55+.6*lum[...,None]))*yk
tiles=[];pos={}
for n in LV:
    m=(idm==ID[n]).astype(f32);m=np.clip(dn2(m),0,1)
    if n=='SI':m=np.maximum(m,0)
    ys,xs=np.where(m>.3);pad=34;y0,y1,x0,x1=max(ys.min()-pad,0),min(ys.max()+pad,HT),max(xs.min()-pad,0),min(xs.max()+pad,WD);k=m[y0:y1,x0:x1];gl=np.clip(cv2.GaussianBlur(k,(0,0),11)*1.15,0,1)*.62;e=np.minimum(1,np.minimum(np.minimum(np.arange(k.shape[0])[:,None],np.arange(k.shape[0])[::-1,None]),np.minimum(np.arange(k.shape[1])[None],np.arange(k.shape[1])[None,::-1]))/14.);gl=gl*np.where((y0==0)&(np.arange(k.shape[0])[:,None]<14),1,e)
    cc,aa=over_(np.ones((*k.shape,3))*np.array([1.,.34,.22]),gl,hot[y0:y1,x0:x1],k);tiles.append((n,cc,aa));yy=(ys.min()+ys.max())/2 if n not in('S1',) else ys.min()+(ys.max()-ys.min())*.3
    big=idm==ID[n];body=np.where(big)[0];pos[n]=dict(x=int(x0),y=int(y0),w=int(x1-x0),h=int(y1-y0),c=round(float(np.median(body)/2),1),r=int(xs.max()),l=int(xs.min()))
pos['S1']['c'],pos['SI']['c']=2322.,2420.;print({n:v['c'] for n,v in pos.items()})
# pack
AW=1024;x=y=rh=0
for n,cc,aa in sorted(tiles,key=lambda t:-t[1].shape[0]):
    h,w=aa.shape
    if x+w>AW:x=0;y+=rh+4;rh=0
    pos[n]['ax'],pos[n]['ay']=x,y;x+=w+4;rh=max(rh,h)
AH_=y+rh;C=np.zeros((AH_,AW,3));A2=np.zeros((AH_,AW))
for n,cc,aa in tiles:q=pos[n];C[q['ay']:q['ay']+q['h'],q['ax']:q['ax']+q['w']]=cc;A2[q['ay']:q['ay']+q['h'],q['ax']:q['ax']+q['w']]=aa
save(C,A2,'lit.webp',66)
# figure: warm, darker, so the glow reads
F=np.load('fig.npy').astype(f32);out=[]
for f in F:
    a=f[...,3];ys,xs=np.where(a>.1);out.append(f)
ys,xs=np.where(np.maximum(out[0][...,3],out[1][...,3])>.1);y0,y1,x0,x1=ys.min()-6,ys.max()+6,xs.min()-6,xs.max()+6;Zf=.62
J=np.hstack([f[y0:y1,x0:x1] for f in out]);l=(J[...,:3]@np.array([.3,.6,.1]))[...,None];l=np.clip((l-.35)/.6,0,1);col=np.array([.42,.17,.24])*(1-l)+np.array([.90,.74,.76])*l;s=.80;J2=cv2.resize(np.dstack([col,J[...,3:]]).astype(f32),None,fx=s,fy=s,interpolation=cv2.INTER_AREA);save(J2[...,:3],J2[...,3],'figure.webp',82)
h0,w0=F.shape[1:3];meta=dict(K=K,W=WD,H=HT,aw=AW,ah=AH_,lv=pos,fig=dict(w=J2.shape[1],h=J2.shape[0],half=J2.shape[1]/2,k=Zf*s,cx=(w0/2-x0)*s,cy=(h0/2-y0)*s,s0=-32))
json.dump(meta,open('meta.json','w'));print(meta['fig'],WD,HT,AH_)
bg=np.array([.34,.063,.14]);P=c*A[...,None]+bg*(1-A[...,None])
for n in('C6','T7','L5','SI'):
    q=pos[n];s_=np.s_[q['y']:q['y']+q['h'],q['x']:q['x']+q['w']];i=[t for t in tiles if t[0]==n][0];P[s_]=i[1]*i[2][...,None]+P[s_]*(1-i[2][...,None])
cv2.imwrite('pv.png',(np.clip(P,0,1)[...,::-1]*255).astype('u1'));Q=J2[...,:3]*J2[...,3:]+bg*(1-J2[...,3:]);cv2.imwrite('fv.png',(np.clip(Q,0,1)[...,::-1]*255).astype('u1'))
