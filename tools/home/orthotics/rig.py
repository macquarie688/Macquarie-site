"""poses, arms and collision bodies for the three videos"""
import sys
_a=sys.argv;sys.argv=['x']
from vb import *
import cor
sys.argv=_a
from model import torso,mesh,smin,ell,tab,BACK,FRONT,WID,L as LL
import os,pickle
if not os.path.exists('body.pkl'): pickle.dump(mesh(torso,(-20,-150,-325),(800,215,325),6),open('body.pkl','wb'))
BODY=pickle.load(open('body.pkl','rb'))
def put2(m,g,o0,ax0,rf0,o1,ax1,rf1):
    v,n,t=m;G=np.array([1,1,g],float);R=frame3(ax1,rf1)@frame3(ax0*G,rf0*G).T
    return (((v*G)-o0*G)@R.T+o1).astype(f32),((n*G)@R.T).astype(f32),t
def w2(p,s_,d):
    """direction in body space at arc s_ -> world"""
    a=p.skin((np.array([[s_,0,0]],f32),np.array([d],f32),0))[1][0];return a/np.linalg.norm(a)
ABD=0.
def abd(p,g,u,m=None):
    """arm held out from the side, used only while the shirt is being put on"""
    return u if ABD<=0 else nz(u*(1-ABD)+w2(p,628,(-.60,.03,.80*g))*ABD)
def bend(m,th):
    """hand tipped down at the wrist so it rests on the body"""
    if abs(th)<1e-3:return m
    v,n,t=m;a=nz(np.asarray(Wr-E,float));up=nz(np.asarray(UP,float)-a*(np.asarray(UP,float)@a));s=(v-Wr)@a;k=np.clip((s+34)/62,0,1);an=(th*k*k*(3-2*k))[:,None];o=Wr-a*4;d=v-o;x,y=(d@a)[:,None],(d@up)[:,None];r=d-x*a-y*up
    f=lambda x,y,r:r+a*(x*np.cos(an)+y*np.sin(an))+up*(y*np.cos(an)-x*np.sin(an))
    return (o+f(x,y,r)).astype(f32),f((n@a)[:,None],(n@up)[:,None],n-(n@a)[:,None]*a-(n@up)[:,None]*up).astype(f32),t
def arms2(kind,p,t):
    """list of (part name, side, mesh in world)"""
    out=[]
    if kind=='B':
        S=shp(p);sk=lambda q:p.skin((q[None].astype(f32),UP[None].astype(f32),0));e0=sk(E)[0][0].astype(float);w0,wn,_=sk(Wr);w0=w0[0].astype(float)+wn[0]*7;wn=wn[0].astype(float)
        d=w0-S;D=min(np.linalg.norm(d),LU+LF-1);ax=nz(d);x=(LU**2-LF**2+D*D)/(2*D);h=np.sqrt(max(LU**2-x*x,0));pl=e0-S;pl=nz(pl-ax*(pl@ax));eb=S+ax*x+pl*h;ur,fr=nz(eb-S),nz(w0-eb)
        dy=np.clip((-TY+36-S[1])/LU,-.985,1);hz=np.sqrt(1-dy*dy);q=sm(t,5.8,8.6);ut=np.array([-hz*np.cos(.35*q),dy,hz*np.sin(.35*q)]);ft=nz(np.array([-1,-.055,-.16]))
        k=sm(t,1.3,3.6)*(1-sm(t,8.7,10.1));u=nz(ur*(1-k)+ut*k);f=nz(fr*(1-k)+ft*k+np.array([0,1.1*k*(1-k),.25*k*(1-k)]));up=nz(wn*(1-k)+UP*k);G=np.array([1,1,-1.])
        for g in(1,-1):
            m=np.array([1,1,g],float);So=S*m;uu=abd(p,g,u*m);e=So+uu*LU
            out+=[('upper',g,put2(M['upper'],g,SH,E-SH,ZZ,So,uu,ZZ*m if ABD<=0 else w2(p,628,(.80,0,.60*g)) if ABD>.5 else nz(ZZ*m+UP*.01))),('fore',g,put2(bend(M['fore'],.50*sm(t,9.0,10.1)),g,E,Wr-E,UP,e,f*m,up*m))]
        return out
    for g in(1,-1):
        q=SH*[1,1,g];S=p.skin((q[None].astype(f32),UP[None].astype(f32),0))[0][0].astype(float)
        u,f=((-.30,.95,.03),(-.10,.45,-.88)) if g>0 else ((.10,.97,.12),(.62,.78,.05));u=abd(p,g,w2(p,628,u));f=w2(p,628,f);e=S+u*LU
        out+=[('upper',g,put2(M['upper'],g,SH,E-SH,ZZ,S,u,w2(p,628,(0,0,g)))),('fore',g,put2(M['fore'],g,E,Wr-E,UP,e,f,w2(p,628,(1,0,0))))]
    return out
def pose(kind,t): return poseB(min(max(t,1.3),10.1)) if kind=='B' else cor.mk(kind,float(np.clip((t-1.5)/4.6,0,1)))
_blk={}
def blocks(kind):
    if kind not in _blk:
        if kind=='B': _blk[kind]=([t1.Block('L',614,117,190),t1.Block('C',1196,115,190)],None)
        else: b,pl=cor.setup(kind);_blk[kind]=([b],pl)
    return _blk[kind]
def press(v,bs,soft=5): return t1.press(v,bs,0,soft)
