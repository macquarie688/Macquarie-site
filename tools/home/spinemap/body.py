"""plain figure, front and back, palms forward. python3 body.py"""
import sys;sys.argv=['x'];sys.path.insert(0,'/home/claude/m/r8')
from spine import *
from model import torso,headbase,loft
def fig(p):
    s,o,z=p;az=np.abs(z);q=[s,o,az];sn=np.where(s>705,705+(s-705)/.76,s)
    t=loft([sn,o,z/(1-.11*np.clip((130-s)/130,0,1))])*1.;t=smin(t,ell(q,(628,8,218),(80,68,60)),80);t=smin(t,ell(q,(575,-92,112),(84,30,60)),32);t=smax(t,-cap(p,(120,-128,0),(640,-140,0),14),30)
    t=smin(t,ell(q,(560,118,92),(62,34,88)),30)                                                     # chest
    t=smax(t,-ell(p,(190,136,0),(13,14,10)),10);t=smax(t,(-70-s),40);t=smax(t,s-968,20);f=t
    f=smin(f,ell(q,(-40,-62,84),(96,66,84)),36)
    lz=lambda K:tab(K,s)
    cz=lz([[-1200,130],[-1080,129],[-760,124],[-560,120],[-300,116],[0,108],[60,106]]);rz=lz([[-1200,35],[-1085,34],[-1000,37],[-900,46],[-800,59],[-715,65],[-640,60],[-560,62],[-480,73],[-330,95],[-170,112],[-40,114],[60,100]])
    co=lz([[-1200,-4],[-1080,-4],[-900,-14],[-720,-22],[-600,-8],[-540,2],[-330,2],[0,-6],[60,-6]]);ro=lz([[-1200,40],[-1085,38],[-1000,43],[-880,56],[-740,70],[-640,62],[-555,64],[-470,76],[-330,96],[-170,108],[-40,112],[60,100]])
    L_=(np.sqrt(((az-cz)/rz)**2+((o-co)/ro)**2+1e-9)-1)*np.minimum(rz,ro);L_=smax(L_,s-60,40);L_=smax(L_,-1150-s,20);f=smin(f,L_,34)
    ft=smin(ell(q,(-1160,60,142),(36,130,50)),ell(q,(-1140,-28,128),(48,48,38)),30);f=smin(f,smax(ft,-1186-s,8),24)
    d=np.array([-.927,0,.375]);S=np.array([632,4,212.]);E_=S+d*330;W_=E_+d*295
    l=(s-S[0])*d[0]+(az-S[2])*d[2];r=np.sqrt((s-S[0]-l*d[0])**2+(az-S[2]-l*d[2])**2+((o-S[1]-.03*np.maximum(l,0))/.96)**2+1e-9);R_=tab([[-60,50],[0,58],[110,51],[200,46],[290,37],[335,36],[400,41],[470,37],[560,27],[625,22],[660,22]],l);a=smax(r-R_,l-650,8);a=smax(a,-40-l,20);f=smin(f,a,46)
    n=np.array([-d[2],0,d[0]]);n=-n;out=np.array([.375,0,.927])                                       # out = thumb side
    P=lambda l,w,h=0:tuple(W_+d*l+out*w+np.array([0,1.,0])*h)
    h=smin(path(q,[P(-6,0),P(40,10),P(118,30)],[23,25,19],(1,.62,1),k=14),path(q,[P(30,-8),P(112,-26)],[24,18],(1,.62,1),k=14),16);h=smin(h,cap(q,P(70,6),P(112,2),30,28,(1,.6,1)),12)
    g=None
    for w,l,r in((36,205,11.5),(13,220,12),(-10,210,11.5),(-32,182,10)):
        k_=path(q,[P(112,w*.9),P((112+l)/2,w*1.12,3),P(l,w*1.2,8)],[r*1.1,r,r*.82],k=5);g=k_ if g is None else smin(g,k_,2)
    h=smin(h,g,8);h=smin(h,path(q,[P(24,16,4),P(74,56,10),P(118,76,12)],[19,14.5,10.5],k=8),12);f=smin(f,h,14)
    u=s-915.;H_=headbase([u,o,z]);H_=smin(np.where(u>-90,H_,50),ell(p,(915+98,20,0),(110,140,99)),8);H_=smin(H_,ell(q,(915+24,-2,99),(30,15,8)),4)
    H_=smin(H_,ell(p,(915+38,84,0),(112,80,80)),26);return smin(f,H_,26)
if __name__=='__main__':
    os.chdir(P8);m=smooth(model.mesh(fig,(-1200,-175,-700),(1140,215,700),6.),4);print(len(m[0]));v,n,t=m;ims=[];Z=.62
    for sg in(1,-1):
        f=lambda a:np.stack([a[:,2]*-sg,a[:,0],a[:,1]*sg],-1).astype(f32);b=show(Z,1360*Z,0,0,0,[]) if 0 else show(Z,int(1360*Z),int(2380*Z),0,-32,[((f(v),f(n),t),v,22,None)],mode='cor',ao=70);r=lambda x:cv2.resize(x,None,fx=.5,fy=.5,interpolation=3);ims.append(np.dstack([tn(r(b[0])/np.maximum(r(b[1]),1e-3)[...,None]),r(b[1])]))
    np.save('fig.npy',np.array(ims).astype(np.float16));A=np.hstack(ims);a=A[...,3:];cv2.imwrite('f.png',((A[...,:3]*a+np.array([.34,.063,.14])*(1-a))[...,::-1]*255).astype('u1'))
