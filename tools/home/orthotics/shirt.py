"""one-piece T-shirt, cut with the arms out like the real thing, plus everything the simulation and renderer need"""
import numpy as np,pickle
import scipy.sparse as sps, scipy.sparse.csgraph
from skimage.measure import marching_cubes
from model import *
nz=lambda a:a/np.linalg.norm(a)
H0=5.;HEM=-52
AX=lambda g:nz(np.array([-.60,.03,.80*g]));S0=lambda g:np.array([674,8,188.*g]);SL_=196
def side(p,g):
    a,s=AX(g),S0(g);q=[p[i]-s[i] for i in range(3)];l=q[0]*a[0]+q[1]*a[1]+q[2]*a[2];r=np.sqrt(np.maximum(sum((q[i]-l*a[i])**2 for i in range(3)),1e-6));return l,r
def fn(p):
    s,o,z=p;f=torso(p)-8.5
    f=np.where(s<-30,np.maximum(loft([np.maximum(s,-30.),o,z])-12,-1e3),f)
    for g in(1,-1):
        l,r=side(p,g);R_=68-10*np.clip(l/SL_,0,1.2);f=smin(f,np.maximum(r-R_,-l-20),30)
    return f
def cut(v,t,d,keep,snap=.3):
    """trim a mesh along d=0, keeping d<0"""
    x=d(v);
    for _ in range(3):
        m=np.abs(x)<snap*H0*(keep(v));e=1e-2;g=np.stack([(d(v+np.eye(3)[i]*e)-x)/e for i in range(3)],1);v=v-(g/(g*g).sum(1,keepdims=True)*x[:,None])*m[:,None];x=d(v)
    x=np.where(np.abs(x)<.2,0,x);s=x>0;kp=keep(v);k=kp[t].any(1);n=s[t].sum(1);z=(x[t]>=0).sum(1);out=list(t[(~k)|(n==0)]);V=list(v);new={}
    def mid(a,b):
        key=(min(a,b),max(a,b))
        if key not in new:q=x[a]/(x[a]-x[b]);V.append(v[a]*(1-q)+v[b]*q);new[key]=len(V)-1
        return new[key]
    for tr in t[k&(n>0)&(n<3)]:
        inn=[i for i in range(3) if x[tr[i]]<0];zr=[i for i in range(3) if x[tr[i]]==0]
        if not inn:continue
        P=[]
        for i in range(3):
            a,b=tr[i],tr[(i+1)%3]
            if x[a]<=0:P.append(a)
            if x[a]*x[b]<0:P.append(mid(a,b))
        for i in range(1,len(P)-1):out.append(np.array([P[0],P[i],P[i+1]]))
    t=np.array(out);u,i=np.unique(t,return_inverse=True);return np.array(V)[u],i.reshape(-1,3)
def edges(t):
    e=np.sort(np.vstack([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]),1);u,i,c=np.unique(e,axis=0,return_inverse=True,return_counts=True);return u,i.ravel(),c
def build():
    lo,hi=(-90,-190,-420),(860,235,420);ax=[np.arange(l,h+H0,H0,dtype=f32) for l,h in zip(lo,hi)];p=np.meshgrid(*ax,indexing='ij');v,t,_,_=marching_cubes(fn(p),0,spacing=(H0,)*3);v=v+np.array(lo)
    for step in range(12):
        e,_,_=edges(t);A=sps.csr_matrix((np.ones(2*len(e)),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),shape=(len(v),)*2);dg=np.asarray(A.sum(1)).ravel();v=v+.6*((A@v)/dg[:,None]-v)
        for _ in range(2):
            q=[v[:,i].astype(f32) for i in range(3)];f=fn(q);g=np.stack([fn([q[j]+(1. if i==j else 0) for j in range(3)])-f for i in range(3)],1);v=v-g*(f/np.maximum((g*g).sum(1),.2))[:,None]
    v,t=cut(v,t,lambda q:q[:,0]-(764-.36*q[:,1]),lambda q:q[:,0]>640);v,t=cut(v,t,lambda q:HEM-q[:,0],lambda q:q[:,0]<100)
    for g in(1,-1):v,t=cut(v,t,lambda q:side(q.T,g)[0]-SL_,lambda q:(side(q.T,g)[0]>120)&(side(q.T,g)[1]<110))
    # largest piece only
    e,_,_=edges(t);n_,lab=sps.csgraph.connected_components(sps.csr_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(len(v),)*2));b=np.bincount(lab).argmax();t=t[lab[t[:,0]]==b];u,i=np.unique(t,return_inverse=True);v=v[u];t=i.reshape(-1,3)
    e,ei,c=edges(t);nf=len(t);bd=e[c==1];isb=np.zeros(len(v),bool);isb[bd]=1
    print('verts',len(v),'edge length',np.percentile(np.linalg.norm(v[e[:,0]]-v[e[:,1]],axis=1),[0,5,50,95,100]).round(1),'border',isb.sum())
    # merge very short edges
    for _ in range(6):
        l=np.linalg.norm(v[e[:,0]]-v[e[:,1]],axis=1);sh=np.where(l<2.2)[0]
        if not len(sh):break
        mp=np.arange(len(v));used=np.zeros(len(v),bool)
        for k in sh[np.argsort(l[sh])]:
            a,b_=e[k]
            if used[a] or used[b_]:continue
            if isb[a]!=isb[b_]: a,b_=(a,b_) if isb[a] else (b_,a)
            elif not isb[a]:v[a]=(v[a]+v[b_])/2
            mp[b_]=a;used[a]=used[b_]=1
        t=mp[t];t=t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,2]!=t[:,0])];u,i=np.unique(t,return_inverse=True);v=v[u];t=i.reshape(-1,3);e,ei,c=edges(t);isb=np.zeros(len(v),bool);isb[e[c==1]]=1
    arm=np.zeros(len(v));sd=np.sign(v[:,2])
    for g in(1,-1):
        l,r=side(v.T,g);m=(sd==g)&(r<95);arm=np.where(m,np.clip((l-20)/95,0,1),arm)
    print('verts',len(v),'tris',len(t),'edge length',np.percentile(np.linalg.norm(v[e[:,0]]-v[e[:,1]],axis=1),[0,5,50,95,100]).round(1))
    # looseness: a straight tube round the body, a little ease in the sleeves
    ring=[]
    S_=np.arange(-40,760,10.)
    th=np.linspace(0,2*np.pi,400)
    for s in S_:
        w,F_,B_=[tab(T,np.array([max(s,-30.)]))[0]+9 for T in(WID,FRONT,BACK)];cc,ss=np.cos(th),np.sin(th);q=np.stack([np.sign(cc)*np.abs(cc)**(2/2.35)*np.where(cc>0,F_,B_),np.sign(ss)*np.abs(ss)**(2/2.35)*w],1);ring.append(np.linalg.norm(np.diff(q,axis=0),axis=1).sum())
    ring=np.array(ring);tube=ring[(S_>420)&(S_<540)].max();kk=np.clip((S_-520)/90,0,1);fc=np.clip(tube/ring,1.0,1.17)*(1-kk)+1.02*kk;fac=lambda s:np.interp(s,S_,fc)
    def rl(a,b):
        d=v[b]-v[a];m=(v[a]+v[b])/2;sf=(arm[a]+arm[b])/2;fs=fac(m[:,0]);ld=np.sqrt((d[:,0]*1.012)**2+(np.hypot(d[:,1],d[:,2])*fs)**2);return ld*(1-sf)+np.linalg.norm(d,axis=1)*1.03*sf
    C=[e];Ls=[rl(e[:,0],e[:,1])];K=[np.full(len(e),4e-8)]
    rib=v[:,0]>764-.36*v[:,1]-13;m=rib[e].all(1);Ls[0][m]*=.80
    # bending along each triangle pair, then along straight runs of 2, 3 and 4 edges
    f2=np.repeat(np.arange(nf:=len(t)),1);e,ei,c=edges(t);fid=np.tile(np.arange(nf),3);opp=np.r_[t[:,2],t[:,0],t[:,1]];o=np.argsort(ei,kind='stable');es=ei[o];ps_=np.where(es[1:]==es[:-1])[0];a=opp[o[ps_]];b=opp[o[ps_+1]];C.append(np.stack([a,b],1));Ls.append(rl(a,b));K.append(np.full(len(a),2e-6))
    N=len(v);D=int(np.bincount(e.ravel()).max());nb=np.full((N,D),-1);cnt=np.zeros(N,int)
    for x,y in np.vstack([e,e[:,::-1]]):nb[x,cnt[x]]=y;cnt[x]+=1
    x0=np.vstack([e,e[:,::-1]]);cur=x0[:,1];st_=x0[:,0];prev=x0[:,0];dr=v[cur]-v[st_];dr/=np.linalg.norm(dr,axis=1,keepdims=True)+1e-9;ok=np.ones(len(cur),bool);tot=rl(st_,cur)
    for step,k_ in((2,1.2e-5),(3,3e-5),(4,5e-5),(6,None)):
        for _ in range(1 if step!=6 else 2):
            q=nb[cur];w=v[np.maximum(q,0)]-v[cur][:,None];w/=np.linalg.norm(w,axis=2,keepdims=True)+1e-9;cs=np.where(q>=0,(w*dr[:,None]).sum(2),-2);j=cs.argmax(1);ok&=cs[np.arange(len(j)),j]>.86;nx=q[np.arange(len(j)),j];tot=tot+rl(cur,np.maximum(nx,0));prev=cur;cur=np.where(ok,nx,cur);w2=w[np.arange(len(j)),j];dr=np.where(ok[:,None],nzr(.5*dr+.5*w2),dr)
        m=ok&(st_<cur) if k_ else ok&False
        C.append(np.stack([st_[m],cur[m]],1));Ls.append(tot[m]);K.append(np.full(m.sum(),k_ or 1.))
    l=side(v.T,1)[0]*(v[:,2]>0)+side(v.T,-1)[0]*(v[:,2]<=0);hem=(v[:,0]<HEM+13)|((arm>.9)&(l>SL_-13));cc=np.vstack(C);kk=np.concatenate(K);m=hem[cc].all(1);kk[m]*=.12
    # one round of Loop subdivision, as a matrix
    ne=len(e);ab=e;i1=np.full((ne,2),-1);
    for k,(q,op) in enumerate(zip(ei,opp)):i1[q,0 if i1[q,0]<0 else 1]=op
    inn=i1[:,1]>=0;r=[];cl=[];vl=[]
    ne_=np.arange(ne)+N
    r+= [ne_,ne_];cl+=[ab[:,0],ab[:,1]];vl+=[np.where(inn,.375,.5)]*2;r+=[ne_[inn]]*2;cl+=[i1[inn,0],i1[inn,1]];vl+=[np.full(inn.sum(),.125)]*2
    isb=np.zeros(N,bool);bd=e[c==1];isb[bd]=1;deg=np.bincount(e.ravel(),minlength=N);be=np.where(deg>3,3/(8*np.maximum(deg,1)),3/16);I=np.where(~isb)[0];r.append(I);cl.append(I);vl.append(1-deg[I]*be[I]);ee=np.vstack([e,e[:,::-1]]);m=~isb[ee[:,0]];r.append(ee[m,0]);cl.append(ee[m,1]);vl.append(be[ee[m,0]])
    B=np.where(isb)[0];r.append(B);cl.append(B);vl.append(np.full(len(B),.75));bb=np.vstack([bd,bd[:,::-1]]);r.append(bb[:,0]);cl.append(bb[:,1]);vl.append(.25/np.bincount(bb[:,0],minlength=N)[bb[:,0]])
    S=sps.csr_matrix((np.concatenate(vl),(np.concatenate(r),np.concatenate(cl))),shape=(N+ne,N));E=ei.reshape(3,-1).T+N;T2=np.vstack([np.stack([t[:,0],E[:,0],E[:,2]],1),np.stack([t[:,1],E[:,1],E[:,0]],1),np.stack([t[:,2],E[:,2],E[:,1]],1),E])
    pickle.dump(dict(v=v,t=t,c=cc.astype(np.int32),l=np.concatenate(Ls).astype(f32),k=kk.astype(f32),arm=arm,S=S,T2=T2),open('shirt.pkl','wb'));print('links',len(cc))
def nzr(a):return a/(np.linalg.norm(a,axis=1,keepdims=True)+1e-9)
if __name__=='__main__':build()
