import sys
from rig import *
import sim
from scipy.spatial import cKDTree
_v,_n,_t=BODY;M['under']=((_v*np.array([1,.965,.98],f32)).astype(f32),_n,_t[(_v[_t[:,0],0]<330)&(_v[_t[:,0],0]>70)]);M['under2']=((_v*np.array([1,.985,.99],f32)).astype(f32),_n,_t[_v[_t[:,0],0]<140]);import shirt as _sh;_a,_b=_sh.cut(M['under2'][0].astype(float),M['under2'][2],lambda q:q[:,0]-92,lambda q:q[:,0]>60);_k=cKDTree(BODY[0]).query(_a)[1];M['under2']=(_a.astype(f32),BODY[1][_k],_b.astype(np.int32))
Sh=sim.SHT;SR=Sh['S']@Sh['v'];T2=Sh['T2']
_e=np.sort(np.vstack([T2[:,[0,1]],T2[:,[1,2]],T2[:,[2,0]]]),1);_u,_c=np.unique(_e,axis=0,return_counts=True);BE=_u[_c==1]
_o=sps.csr_matrix((np.ones(2*len(_u)),(np.r_[_u[:,0],_u[:,1]],np.r_[_u[:,1],_u[:,0]])),shape=(len(SR),)*2);_d=np.asarray(_o.sum(1)).ravel();BV=np.unique(BE);_inv=np.full(len(SR),-1);_inv[BV]=np.arange(len(BV))
def cloth_meshes(X,mid=1):
    P=Sh['S']@X.astype(float);fn=np.cross(P[T2[:,1]]-P[T2[:,0]],P[T2[:,2]]-P[T2[:,0]]);n=np.stack([sum(np.bincount(T2[:,k],fn[:,i],len(P)) for k in range(3)) for i in range(3)],1)
    if not hasattr(cloth_meshes,'sg'):
        q=SR;f0=np.cross(q[T2[:,1]]-q[T2[:,0]],q[T2[:,2]]-q[T2[:,0]]);cn=q[T2].mean(1);cloth_meshes.sg=np.sign((f0*(cn*[0,1,1])).sum())
    n*=cloth_meshes.sg;n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9;n=n+.5*(_o@n)/_d[:,None];n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9
    b=P[BV];nb=n[BV];inw=(_o@P)[BV]/_d[BV][:,None]-b;inw-=nb*(inw*nb).sum(1,keepdims=True);inw/=np.linalg.norm(inw,axis=1,keepdims=True)+1e-9     # turned hem gives the edge real thickness
    V=[P];N=[n];R=[SR];T=[T2];o=len(P);prev=BE;m=len(BV);J=_inv[BE]
    for k,(d,s_) in enumerate(((1.,.0),(2.6,.0),(3.2,1.5),(3.2,9.))):
        V.append(b-nb*d-(-inw)*s_);N.append(-inw if k<2 else -nb);R.append(SR[BV]);cur=J+o;T.append(np.vstack([np.stack([prev[:,0],prev[:,1],cur[:,1]],1),np.stack([prev[:,0],cur[:,1],cur[:,0]],1)]));prev=cur;o+=m
    r=np.vstack(R).astype(f32);return [((np.vstack(V).astype(f32),np.vstack(N).astype(f32),np.vstack(T).astype(np.int32)),r,mid,None)]
CO=pickle.load(open('/home/claude/m/r4/coarse.pkl','rb'))
def strands_cor(p):
    S=[]
    for P,c,w,b in ST['head'][:1]:
        n,k,_=P.shape;S.append((p.rigid((P.reshape(-1,3),np.ones((n*k,3),f32),None),L-6,p.head)[0].reshape(n,k,3),c,w,b))
    return S
def together(m):
    v,n,t=m;k=np.clip((-40-v[:,0])/130,0,1);v=v.copy();v[:,2]-=np.sign(v[:,2])*26*k*k*(3-2*k);return v.astype(f32),n,t
M['jeansC'],CO['jeansC']=together(M['jeans']),together(CO['jeans'])
def scene(kind,t,X):
    """everything in view at time t: detailed surfaces, simple copies for the light rays, and hair"""
    p=pose(kind,t);bs,pl=blocks(kind);I=cloth_meshes(X);O=[((X,sim.SHT['t']),1)];CB=t1.press
    for k,mt in(('jeans' if kind=='B' else 'jeansC',2),('neck',3)):
        v,n,tt=p.skin(M[k]);I.append(((press(v,bs),n,tt),M[k][0],mt,None));v,_,tt=p.skin(CO[k]);O.append(((press(v,bs),tt),mt))
    for uk,um in(('under',3),('under2',2)):v,n,tt=p.skin(M[uk]);I.append(((press(v,bs),n,tt),M[uk][0],um,None));O.append(((press(v,bs),tt),um))
    for k,g,m in arms2(kind,p,t):I.append((m,M[k][0],3,M['nail'] if k=='fore' else None))
    keep={k:M[k] for k in('upper','fore')};M['upper'],M['fore']=CO['upper'],CO['fore']
    for k,g,m in arms2(kind,p,t):O.append(((m[0],m[2]),3))
    M.update(keep)
    for k,mt,q in(('head',4,1),('ear',5,1),('ear',5,-1)):
        m=M[k];m=(m[0]*np.array([1,1,q],f32),m[1]*np.array([1,1,q],f32),m[2]);v,n,tt=p.rigid(m,L-6,p.head);I.append(((press(v,[]),n,tt),m[0],mt,None))
    v,_,tt=p.rigid(CO['head'],L-6,p.head);O.append(((v,tt),4))
    for b in bs:I.append((b.m,b.r,7,None if kind=='B' else np.full(len(b.r),1+b.ht*.16,f32)));O.append(((b.m[0],b.m[2]),7 if kind=='B' else 11))
    if pl:I.append((pl,pl[0],10,None));O.append(((pl[0],pl[2]),10))
    I.append((TAB,TAB[0],6,None));O.append(((TAB[0],TAB[2]),6));return p,I,O,(move(p,t) if kind=='B' else strands_cor(p))
if __name__=='__main__':
    kind=sys.argv[1];X=np.load(f'cloth{kind}.npy',mmap_mode='r');ims=[];Z=float(sys.argv[2])
    for f in map(int,sys.argv[3:]):
        t0=time.time();p,I,O,hr=scene(kind,f/30,np.array(X[f]));t1_=time.time();b=draw(I,Z,'sag' if kind=='B' else 'cor',hair=hr,occ=O);print('build',t1_-t0,'draw',time.time()-t1_);m=dn(b[1])[...,None];ims.append(tone(dn(b[0])+WALL*(1-m)))
    f=tone(b[0]+cv2.resize(WALL,(W*SS,H*SS))*(1-b[1][...,None]));cv2.imwrite('full.png',(f[...,::-1]*255).astype('u1'));cv2.imwrite('k.png',(np.vstack(ims)[...,::-1]*255).astype('u1'))
