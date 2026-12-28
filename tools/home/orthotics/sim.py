import sys,ctypes as ct,time
from rig import *
from scipy.spatial import cKDTree
C=ct.CDLL('/home/claude/m/r4/cloth.so')
SHT=pickle.load(open('/home/claude/m/r4/shirt.pkl','rb'))
import rig
def ground(bs,pl):
    gx,gz=np.arange(0,1920,4.),np.arange(-420,424,4.);h=np.zeros((len(gz),len(gx)))
    for b in bs: h=np.maximum(h,b.top(gx)[None]*(np.abs(gz)<b.D)[:,None])
    return (h-TY).astype(f32)
keep=lambda m,k:(m[0][k],m[1][k],None)
COL=[keep(BODY,BODY[0][:,0]>24),keep(M['jeans'],M['jeans'][0][:,0]<30),M['neck']]
CAP=(COL[0][0][:,0]>585)&(np.abs(COL[0][0][:,2])>185)
def bodyset(kind,t,bs):
    p=pose(kind,t);A=[]
    for m in COL: v,n,_=p.skin(m);A.append((press(v,bs),n))
    ar=arms2(kind,p,t);up=[(m[0],m[1]) for k,g,m in ar if k=='upper']+[(A[0][0][CAP],A[0][1][CAP])];fo=[(m[0],m[1]) for k,g,m in ar if k=='fore'];cat_=lambda q:(np.vstack([a for a,_ in q]).astype(f32),np.vstack([b for _,b in q]).astype(f32))
    return p,cat_(A),cat_(up),cat_(fo),ar
def run(kind,T,out,settle=150,fps=30,sub=22):
    R,c,l,co,arm=[SHT[k] for k in('v','c','l','k','arm')];n=len(R);bs,pl=blocks(kind);gy=ground(bs,pl);rig.ABD=float(kind=='B');Q=R.copy()
    if kind!='B':                                  # arms forward: turn each sleeve with its arm
        settle=70
        for g,u in((1,(-.30,.95,.03)),(-1,(.10,.97,.12))):
            a=nz(np.array([-.60,.03,.80*g]));u=nz(np.array(u,float));kx=np.cross(a,u);th=np.arctan2(np.linalg.norm(kx),a@u);kx=nz(kx);m=(arm>0)&(np.sign(R[:,2])==g);d=R[m]-SH*[1,1,g];q=(ez(arm[m])*th)[:,None];Q[m]=SH*[1,1,g]+d*np.cos(q)+np.cross(kx,d)*np.sin(q)+kx*(d@kx)[:,None]*(1-np.cos(q))
    p,A,U,Fo,ar=bodyset(kind,0,bs);X=np.ascontiguousarray(p.skin((Q.astype(f32),R.astype(f32),0))[0].copy());P=X.copy();w=np.ones(n,f32);slv=arm>.30
    hA=np.where(arm>.45,0,3.).astype(f32);hB=np.where(slv,3.2,0).astype(f32)
    F=int(T*fps)+1;save=np.lib.format.open_memmap(out,mode='w+',dtype=np.float32,shape=(F,n,3));t0=time.time();pf=lambda a:a.ctypes.data_as(ct.c_void_p);cur=(A,U,Fo);iS,iT=np.where(slv)[0],np.where(~slv)[0]
    for f in range(-settle,F):
        rig.ABD=float(1-ez(np.clip((f+settle-8)/100,0,1))) if kind=='B' else 0.;nx=bodyset(kind,max(f,0)/fps,bs)[1:4] if f>0 or rig.ABD>0 or f==-settle+109 else cur
        ta,tu,tf=[cKDTree(q[0]) for q in cur];ia=ta.query(X)[1];ib=np.empty(n,int);ib[iS]=tu.query(X[iS])[1];ib[iT]=tf.query(X[iT])[1]
        def two(j,q):
            r=np.empty((n,3),f32);r[iT]=q[2][j][ib[iT]];r[iS]=q[1][j][ib[iS]];return r
        a=[np.ascontiguousarray(q[0][j][ia].astype(f32)) for j in(0,1) for q in(cur,nx)];b=[two(j,q) for j in(0,1) for q in(cur,nx)]
        gk=float(ez(np.clip((f+settle-5)/45,0,1)));gyy=np.ascontiguousarray((-TY+(gy+TY)*gk).astype(f32))
        if rig.ABD>.02:hb=np.where(slv,3.2,0).astype(f32)
        else:hb=hB
        C.step(n,pf(X),pf(P),pf(w),len(c),pf(c),pf(l),pf(co),sub,ct.c_float(1/fps),ct.c_float(9000.),ct.c_float(.985 if f>=-20 else .95),pf(a[0]),pf(a[1]),pf(a[2]),pf(a[3]),pf(hA),pf(b[0]),pf(b[1]),pf(b[2]),pf(b[3]),pf(hb),ct.c_float(.75),pf(gyy),gy.shape[1],gy.shape[0],ct.c_float(0),ct.c_float(-420),ct.c_float(4))
        cur=nx
        if f>=0: save[f]=X
        if f%30==0: q=np.abs(X-P).max(1);print(kind,f,round(time.time()-t0,1),'speed',q.max().round(1),np.quantile(q,.999).round(1),'at',np.round(R[q.argmax()]).tolist(),flush=True)
    save.flush()
if __name__=='__main__': run(sys.argv[1],float(sys.argv[2]),f'cloth{sys.argv[1]}.npy')
