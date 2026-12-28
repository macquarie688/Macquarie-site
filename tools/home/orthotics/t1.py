import sys,time
from scene import *
FIN=[[400,728],[460,718],[515,684],[570,652],[625,638],[685,643],[745,661],[810,688],[880,713],[955,730],[1025,729],[1085,708],[1138,678],[1188,658],[1236,653],[1284,662],[1330,680]]
A1=angles(FIN);ps=Pose(A1,(400,728),'sag',.02)
B=[Block('L',614,117,190),Block('C',1196,115,190)]
def press(v,bs,dep,soft=5):
    fl=np.zeros(len(v))
    for b in bs: fl=np.maximum(fl,b.top(v[:,0])*np.clip((b.D+20-np.abs(v[:,2]))/30,0,1))
    d=v[:,1]+TY-fl;v=v.copy();v[:,1]=-TY+fl+.5*(d+np.sqrt(d*d+soft*soft));return v
def items(ps,Bs,mode):
    I=[]
    def body(k,mat):
        m=M[k];v,n,t=ps.skin(m);I.append(((press(v,Bs,0),n,t),m[0],mat,None))
    body('shirt_'+mode,1);body('jeans',2);body('neck',3)
    if mode=='sag':body('arm',3)
    for k,mat,q in(('head',4,1),('ear',5,1))+((('ear',5,-1),) if mode=='cor' else ()):
        m=M[k];m=(m[0]*np.array([1,1,q],f32),m[1]*np.array([1,1,q],f32),m[2]);v,n,t=ps.rigid(m,L-6,ps.head);I.append(((press(v,[],0),n,t),m[0],mat,None))
    for b in Bs:I.append((b.m,b.r,7,None if mode=='sag' else np.full(len(b.r),1+b.ht*.16,f32)))
    I.append((TAB,TAB[0],6,None));return I
def spine(ps,scol=None,ribs=False):
    """scol: (peak arc, width, max turn in radians) of the vertebral rotation"""
    rot={e[1]:0. if scol is None else scol[2]*np.exp(-((e[1]-scol[0])/scol[1])**2) for e in VERT};I=[]
    v,n,t=ps.rigid(M['S'],S0+3,rot=0);I.append(((v,n,t),M['S'][0],8,np.zeros(len(v),f32)))
    for k,q,ty,hh,g,sc,i in VERT:
        m=M[k];v,n,t=ps.rigid(m,q,rot=rot[q],sc=sc);I.append(((v,n,t),m[0]+np.array([q*3.1,0,0],f32),8,np.full(len(v),1. if ty in ps.hot else 0.,f32)))
        if ribs and ty=='T':
            m=M[f'rib{i}'];c,k=np.cos(rot[q]),np.sin(rot[q]);tw=lambda x:np.stack([x[:,0],x[:,1]*c+x[:,2]*k,x[:,2]*c-x[:,1]*k],-1).astype(f32)
            r=tw(m[0])+np.array([q,0,0],f32);v,n,t=ps.skin((r,tw(m[1]),m[2]));I.append(((v,n,t),r,12,np.zeros(len(v),f32)))
    for (d,ty) in discs(ps,rot):I.append((d,d[0],9,np.full(len(d[0]),1. if ty in ps.hot else 0.,f32)))
    return I
def comp(body,sp,Z):
    """x-ray look: soft white light round the bones, bones on top"""
    c,m,_=body;m=dn(m)[...,None];o=dn(c)+WALL*(1-m);b,a,_=sp;a1=dn(a);b1=dn(b)
    f=cv2.dilate(a1,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)));h=np.clip(cv2.GaussianBlur(f,(0,0),15*Z)*1.35,0,1)**1.15
    h=h[...,None]*.66;o=o*(1-h)+np.array([.62,.64,.66],f32)*h;a1=a1[...,None]
    return o*(1-a1)+b1
if __name__=='__main__':
    z=float(sys.argv[1]) if len(sys.argv)>1 else 1.2;ps.hot='LC'
    body=draw(items(ps,B,'sag'),z,'sag');t=time.time();sp=draw(spine(ps),z,'sag',aoR=26,tint=GRN,tk=.9);print(time.time()-t)
    cv2.imwrite('t.png',(tone(comp(body,sp,z))[...,::-1]*255).astype('u1'));f=body[0][700:1700,2660:3460];cv2.imwrite('f.png',(tone(f)[...,::-1]*255).astype('u1'))
