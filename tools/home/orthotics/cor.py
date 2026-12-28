from t1 import *
for v in VERT: pass
ARC={}
for k,q,ty,hh,g,sc,i in VERT: ARC[ty+str(i)]=q
SA,SW_=(ARC['T4']+ARC['T3'])/2,118.     # thoracic apex T8-T9
LA,LW=(ARC['L2']+ARC['L3'])/2,84.       # lumbar apex L2-L3
def curve(D,sa,w): s=(np.arange(int(np.ceil(L/DS))+3)+.5)*DS;return np.arctan(-2*D*(s-sa)/w**2*np.exp(-((s-sa)/w)**2))
SL={'T':np.radians(4.7),'L':np.radians(3.0)}      # end pose: one straight line, resting on the block
def poses(kind):
    sa,w,D=(SA,SW_,42) if kind=='T' else (LA,LW,34);n=int(np.ceil(L/DS))+1;A1=np.full(n,-SL[kind]);s=(np.arange(n)+.5)*DS;c=curve(1,sa,w)[:n]
    return A1,np.arctan(np.tan(c)*D),s,sa,w
def mk(kind,k):
    A1,c,s,sa,w=poses(kind);u=s/L;kk=ez((k-u*.22)/.66);ks=float(ez((k-.42)/.58));tilt=-(ez((s-10)/210)*.285)
    ps=Pose(A1*kk+tilt*(1-kk)+c*(1-ks),(400,F0[kind]),'cor',0);ps.hot='T' if kind=='T' else 'L';ps.scol=(sa,w*1.15,.42*(1-ks));return ps
F0={'T':606,'L':604}
def setup(kind):
    ps=mk(kind,1.);sa=SA if kind=='T' else LA;x,y,a=ps.at(sa);v,n,t=ps.skin(M['shirt_cor']);m=np.abs(v[:,0]-x)<25;bot=np.percentile(v[m,1],1)+TY;print(kind,'apex x',float(x),'spine y',float(y),'gap under skin',bot)
    return Block('S'+kind,float(x),80 if kind=='T' else 112,150),pillow(1330,1690,TY-float(ps.at(L+90)[1])-104+24,190,float(ps.at(L+90)[0]),100,TY-float(ps.at(L+90)[1])-104)
if __name__=='__main__':
    for kind in sys.argv[1:]:
        b,pl=setup(kind)
        for k in(0,1):
            ps=mk(kind,k);I=items(ps,[b],'cor')+[(pl,pl[0],10,None)];body=draw(I,1.,'cor');sp=draw(spine(ps,ps.scol,ribs=True),1.,'cor',aoR=26,tint=GRN if k else RED,tk=.9)
            o=comp(body,sp,1.);cv2.imwrite(f'c{kind}{k}.png',(tone(o)[...,::-1]*255).astype('u1'))
