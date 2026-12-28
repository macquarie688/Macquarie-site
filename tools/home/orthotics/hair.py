"""real strands for head, brows, lashes and forearms, in each part's own space"""
import numpy as np
from model import hairdist,vn
f32=np.float32
def pick(m,n,rng,ok):
    v,nr,t=m;t=t[ok(v[t[:,0]])];a,b,c=v[t[:,0]],v[t[:,1]],v[t[:,2]];w=np.linalg.norm(np.cross(b-a,c-a),axis=1);i=rng.choice(len(t),n,p=w/w.sum());r=rng.random((n,2));f=r.sum(1)>1;r[f]=1-r[f]
    mix=lambda q:q[t[i,0]]*(1-r.sum(1))[:,None]+q[t[i,1]]*r[:,:1]+q[t[i,2]]*r[:,1:]
    k=mix(nr);return mix(v),k/np.linalg.norm(k,axis=1,keepdims=True)
nz=lambda a:a/(np.linalg.norm(a,axis=1,keepdims=True)+1e-9)
def grow(p,n,f,L,lift,curl,k=9):
    t=np.linspace(0,1,k)[None,:,None];L=L[:,None,None];lift=np.broadcast_to(np.asarray(lift,float).reshape(-1,1),(len(p),1))[:,None];return (p[:,None]+L*(t*(n[:,None]*lift+f[:,None]*.75)+t*t*(f[:,None]*.35-n[:,None]*lift*.75)+t*t*curl[:,None])).astype(f32)
def build(M):
    g=np.random.default_rng(11);out={}
    p,n=pick(M['head'],62000,g,lambda v:hairdist(v[:,0],v[:,1])>-1);hd=hairdist(p[:,0],p[:,1]);k=g.random(len(p))<np.clip((hd+1)/9,.06,1);p,n,hd=p[k],n[k],hd[k]
    cr=np.array([176,-52,0.]);f=p-cr;f=nz(f-n*(f*n).sum(1,keepdims=True))
    sw=np.stack([vn(*(p.T/34+o)) for o in(0,9,21)],1);cl=np.stack([vn(*(p.T/7+o)) for o in(3,14,27)],1);f=nz(f+.35*sw+.30*cl);f=nz(f-n*(f*n).sum(1,keepdims=True))
    top=np.clip((p[:,0]-90)/80,0,1);L=(6+13*np.clip(hd/45,0,1)+10*top)*g.uniform(.65,1.2,len(p));cu=.16*cl+.10*g.normal(size=p.shape)
    P=grow(p-n*1.5,n,f,L,.34+.16*g.random((len(p),1)),cu);b=g.uniform(.55,1.7,len(p))[:,None]*np.array([.0135,.0098,.0082]);out['head']=[(P,b.astype(f32),g.uniform(.45,.85,len(p)).astype(f32),7.)]
    def brow(v):
        az=np.abs(v[:,2]);z=(az-34)/27;by=88+5*(1-z*z)-3*z;return (np.abs(z)<1.02)&(np.abs(v[:,0]-by)<4.6-2.0*z)&(v[:,1]>95)
    p,n=pick(M['head'],760,g,brow);sg=np.sign(p[:,2:]);z=((np.abs(p[:,2])-34)/27)[:,None];f=np.concatenate([.55-.75*z+.0*z,-.15+0*z,sg*(.55+.4*z)],1)+.22*g.normal(size=p.shape);f=nz(f-n*(f*n).sum(1,keepdims=True))
    out['head'].append((grow(p-n*.6,n,f,g.uniform(4.5,8,len(p)),.10,.08*g.normal(size=p.shape),6),(g.uniform(.7,1.6,len(p))[:,None]*np.array([.020,.013,.010])).astype(f32),g.uniform(.25,.5,len(p)).astype(f32),6.))
    def lid(v): az=np.abs(v[:,2]);return (np.abs(v[:,0]-(48.2+2.2*((az-33)/19)**2))<1.3)&(v[:,1]>112)&(v[:,1]<150)&(az>15)&(az<62)
    p,n=pick(M['head'],420,g,lid);kk=g.random(len(p))<np.clip((152-p[:,1])/22,.12,1);p,n=p[kk],n[kk];f=n*.62+np.array([-.85,.05,0])+.16*g.normal(size=p.shape);out['head'].append((grow(p,n,nz(f),g.uniform(4.,7.5,len(p)),.15,np.tile([.22,.12,0.],(len(p),1)),6),np.tile(np.array([.014,.010,.009],f32),(len(p),1)),g.uniform(.35,.6,len(p)).astype(f32),6.))
    p,n=pick(M['fore'],1500,g,lambda v:v[:,0]>262);f=np.tile([-.8,-.45,0.],(len(p),1))+.35*g.normal(size=p.shape);f=nz(f-n*(f*n).sum(1,keepdims=True));k=g.random(len(p))<np.clip((n[:,2]*.5+.5)*(p[:,0]-255)/60,0,1);p,n,f=p[k],n[k],f[k]
    out['fore']=(grow(p,n,f,g.uniform(5,10,len(p)),.25,.15*g.normal(size=p.shape),6),np.tile(np.array([.05,.030,.020],f32),(len(p),1)),g.uniform(.10,.26,len(p)).astype(f32),4.)
    return out
