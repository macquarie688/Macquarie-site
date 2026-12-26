import cv2,numpy as np
from toon import masks,sp
INK=np.array([28,15,61],np.float32)
B=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
S={'d':dict(el=[(212,662,370,728),(498,652,690,726)],lash=[((225,712),(295,738),(362,712)),((512,716),(590,738),(676,700))],hap=[((222,722),(290,664),(364,720)),((508,722),(590,655),(682,712))],
  br=[(300,612),(590,592)],eyc=[(300,698),(580,695)],mouth=(290,985,595,1125),mc=(445,1050),shutm=((345,1048),(440,1082),(545,1036)),ouchm=[(330,1062),(375,1035),(415,1062),(460,1032),(505,1060),(560,1028)]),
 'y':dict(el=[(140,680,330,788),(432,680,664,790)],lash=[((165,728),(240,756),(312,728)),((456,732),(545,758),(638,722))],hap=[((160,740),(235,676),(314,736)),((450,740),(545,668),(645,732))],
  br=[(225,625),(555,632)],eyc=[(245,715),(530,716)],mouth=(222,985,540,1190),mc=(375,1050),shutm=((285,1050),(375,1085),(480,1038)),ouchm=[(265,1068),(310,1040),(355,1066),(400,1036),(445,1062),(495,1034)])}
LENS=[[(166,690),(205,663),(270,650),(332,657),(374,684),(381,735),(362,790),(320,824),(262,832),(208,812),(176,760)],[(470,686),(502,655),(560,636),(628,638),(678,664),(688,718),(670,775),(620,808),(562,814),(508,790),(478,742)]]
def glasses(im,erase=False):
    h,w=im.shape[:2]; m=np.zeros((h,w),np.uint8); t=20 if erase else 9
    def L(p,c=False,t=t): cv2.polylines(m,[(sp(p,c)*8).astype(np.int32)],c,255,t,cv2.LINE_AA,3)
    for l in LENS: L(l,True)
    L([(376,684),(392,672),(424,667),(456,671),(470,688)]); 
    if erase:
        L([(384,690),(384,740),(398,768)]);L([(462,700),(464,740),(480,768)]);L([(140,694),(155,694),(166,694),(170,694)],t=16)
    L([(682,668),(720,666),(790,663),(850,662)],t=26 if erase else 9)
    return m
def fill(t,m):
    """smooth fill of the masked area from its surroundings"""
    k=4;h,w=m.shape;s=cv2.resize(t,(w//k,h//k),interpolation=cv2.INTER_AREA);mm=cv2.resize(m,(w//k,h//k),interpolation=cv2.INTER_AREA)>2
    a=cv2.inpaint(np.clip(s,0,255).astype(np.uint8),mm.astype(np.uint8)*255,5,cv2.INPAINT_TELEA).astype(np.float32)
    for _ in range(500):
        b=cv2.blur(a,(3,3));a[mm]=b[mm]
    a=cv2.resize(a,(w,h),interpolation=cv2.INTER_CUBIC);f=B(m,3).astype(np.float32)[...,None]/255
    return t*(1-f)+a*f
def ell(sh,b,pad=0):
    m=np.zeros(sh[:2],np.uint8);cv2.ellipse(m,((b[0]+b[2])//2,(b[1]+b[3])//2),((b[2]-b[0])//2+pad,(b[3]-b[1])//2+pad),0,0,360,255,-1);return m
def stroke(t,pts,w,c=INK,taper=True):
    p=sp(pts,n=160) if len(pts)>3 else np.array([(1-u)**2*np.array(pts[0])+2*u*(1-u)*(2*np.array(pts[1])-(np.array(pts[0])+np.array(pts[2]))/2)+u*u*np.array(pts[2]) for u in np.linspace(0,1,160)])
    m=np.zeros(t.shape[:2],np.uint8)
    for i,q in enumerate(p):
        r=w/2*(.45+.55*np.sin(np.pi*i/159)**.6 if taper else 1);cv2.circle(m,tuple((q*16).astype(int).tolist()),int(r*16),255,-1,cv2.LINE_AA,4)
    m=B(m,.8).astype(np.float32)[...,None]/255;return t*(1-m)+np.array(c,np.float32)*m
def warp(t,moves):
    h,w=t.shape[:2];y,x=np.mgrid[0:h,0:w].astype(np.float32);dx=np.zeros((h,w),np.float32);dy=dx.copy()
    for (cx,cy),(rx,ry),(mx,my),z in moves:
        g=np.exp(-(((x-cx)/rx)**2+((y-cy)/ry)**2)**2);dx+=g*(mx+z*(x-cx));dy+=g*(my+z*(y-cy))
    return cv2.remap(t.astype(np.float32),x-dx,y-dy,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def base(n):
    im=cv2.imread(n+'3.png');f,e,hr,a=masks(n,im)
    if n=='d':
        g=glasses(im,True);im=np.clip(fill(im.astype(np.float32),g),0,255).astype(np.uint8)
    # head outline: a touch inside the photo edge so no white background shows
    e=cv2.erode(e,cv2.getStructuringElement(2,(13,13)));a=cv2.erode(a,cv2.getStructuringElement(2,(19,19) if n=='y' else (9,9)))
    full=a|e;full=(B(full,7)>127).astype(np.uint8)*255
    H=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);yy,xx=np.mgrid[0:im.shape[0],0:im.shape[1]];g0=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
    band=(full>0)&(cv2.erode(full,cv2.getStructuringElement(2,(45,45)))==0)&(H[...,1]<62)&(g0>165)&(yy>(690 if n=='d' else 490))
    im0=im;im=np.clip(fill(im.astype(np.float32),cv2.dilate(band.astype(np.uint8)*255,np.ones((9,9),np.uint8))),0,255).astype(np.uint8)
    s=im.copy()
    for _ in range(5): s=cv2.bilateralFilter(s,17,30,14)
    s=cv2.edgePreservingFilter(s,flags=1,sigma_s=40,sigma_r=.25)
    lab=cv2.cvtColor(s,cv2.COLOR_BGR2LAB).astype(np.float32);L=lab[...,0]/255
    skin=np.clip((B(L,3)-.38)/.12,0,1);low=np.maximum(B(L,40),.66);ch=.62+.3*np.clip((610-yy)/60.,0,1)*np.clip((L-.55)/.1,0,1);tgt=.80 if n=='d' else .84
    L=L*(1-skin)+skin*np.clip(L-low*ch+tgt*ch+.02,0,.97)
    k=8;fr=L*k-np.floor(L*k);q=(np.floor(L*k)+1/(1+np.exp(-(fr-.5)*22)))/k
    lab[...,0]=q*255;ab=1.12 if n=='d' else 1.06
    keep=np.clip((lab[...,1]-150)/8,0,1);w=(skin*(1-keep*np.clip((yy-560)/60.,0,1))*(full>0));bx=S[n]['mouth'];mb=np.zeros_like(full);mb[bx[1]:bx[3],bx[0]:bx[2]]=255;w=w*(1-B(mb,8)/255.);inn=w>.8
    for c in(1,2):
        mu=lab[...,c][inn&(L>.7)].mean();ww=w*(.6+.36*np.clip((620-yy)/60.,0,1));lab[...,c]=lab[...,c]*(1-ww)+mu*ww
    lab[...,1]=(lab[...,1]-128)*ab+128;lab[...,2]=(lab[...,2]-128)*1.15+128+(3 if n=='y' else 0)*skin
    t=cv2.cvtColor(np.clip(lab,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR).astype(np.float32)
    # hair: one dark colour with a few soft strands
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32);hm=B(hr,4).astype(np.float32)/255;fh=np.zeros_like(hr);fh[:]=0
    face_in=(B(g,6)>135).astype(np.uint8)*255;lim=np.zeros_like(hr)
    # background peeking through curls = bright & near the head edge
    edge=cv2.erode(full,cv2.getStructuringElement(2,(75,75)));bg=((g>95)&(edge==0)&(yy<(640 if n=='d' else 660))&~((xx<200)&(yy>470))).astype(np.uint8)*255
    if n=='d': bg[430:,700:]=0
    bg=B(cv2.dilate(bg,np.ones((7,7),np.uint8)),3).astype(np.float32)[...,None]/255;HC=np.array([26,24,30],np.float32);t=t*(1-bg)+HC*bg
    dk=np.clip((70-B(g,2))/30,0,1)*hm;st=np.clip((B(g,1.6)-B(g,9))*1.6,0,40)*(B(g,5)<80)*hm;upper=np.clip((760-yy)/200.,0,1)
    dk=(dk*np.clip((B(255-full,6)<40)+upper,0,1)*upper)[...,None];t=t*(1-dk*.75)+(HC+st[...,None]*np.array([1.1,1.05,1.25],np.float32))*dk*.75
    # ink lines on the features only
    gg=cv2.bilateralFilter(im,13,24,9);gg=cv2.cvtColor(gg,cv2.COLOR_BGR2GRAY).astype(np.float32)/255
    d=B(gg,3)-.98*B(gg,5.2);ln=np.where(d>.004,1,1+np.tanh(80*(d-.004)));
    N,lb,stt,cen=cv2.connectedComponentsWithStats((ln<.75).astype(np.uint8));mole=(472,1195) if n=='d' else (580,440)
    for i in range(1,N):
        if stt[i,4]<(260 if cen[i][1]<1000 else 420) and np.hypot(*(cen[i]-mole))>16:
            x0,y0,ww,hh=stt[i,:4];ln[max(0,y0-3):y0+hh+3,max(0,x0-3):x0+ww+3]=1
    ln=B(ln.astype(np.float32),1.2)
    ln=np.maximum(ln,(hm>.4)*upper*1.)[...,None]*1.;t=t*ln+INK*(1-ln)
    x0,y0,x1,y1=S[n]['mouth'];box=np.zeros_like(full);box[y0+18:y0+100,x0:x1]=255
    lb=cv2.cvtColor(im0,cv2.COLOR_BGR2LAB).astype(np.float32);te=((lb[...,1]<(145 if n=='d' else 143))&(lb[...,0]>105)&(box>0)).astype(np.uint8)
    in_=cv2.fillConvexPoly(np.zeros_like(full),cv2.convexHull(np.array({'d':[(318,1018),(440,1010),(568,1012),(520,1046),(440,1064),(370,1048)],'y':[(262,1032),(370,1018),(495,1026),(450,1056),(375,1070),(305,1058)]}[n])),1)
    te=B((te*in_*255).astype(np.uint8),2).astype(np.float32)[...,None]/255;t=t*(1-.7*te)+np.array([238,246,252],np.float32)*.7*te
    lp={'d':[(345,1058),(395,1072),(440,1076),(495,1068),(545,1046),(512,1084),(440,1104),(375,1090)],'y':[(272,1062),(320,1076),(378,1082),(440,1070),(488,1050),(470,1094),(430,1122),(376,1134),(320,1125),(285,1096)]}[n]
    lm=np.zeros_like(full);cv2.fillPoly(lm,[sp(lp,True).astype(np.int32)],255);lm=B(lm,2.5).astype(np.float32)[...,None]/255*(.55 if n=='d' else .9)
    lc=np.zeros_like(t)+np.array((132,130,222) if n=='y' else (128,132,218),np.float32);hx,hy=(400,1100) if n=='y' else (425,1084)
    lc+=B((((xx-hx)/42.)**2+((yy-hy)/9.)**2<1).astype(np.float32),5)[...,None]*34;t=t*(1-lm)+lc*lm
    if n=='d':
        t=fill(t,ell(t.shape,(205,392,690,556)))
        t=fill(t,ell(t.shape,(456,796,508,878)))   # shadow of the glasses' nose pad, not a mole
        for p in([(236,640),(300,606),(376,624)],[(490,626),(588,588),(690,634)]):
            t=t*.3+.7*stroke(t,p,19,(38,46,66))
    return t,full
def look(n,t,kind):
    c=S[n]
    if kind=='smile': return t
    dn=-1
    if kind=='wow':
        return warp(t,[(b,(130,42),(0,-20),0) for b in c['br']]+[(e,(95,48),(0,0),.16) for e in c['eyc']]+[((c['mc'][0],c['mc'][1]+34),(150,48),(0,16),.0)])
    t=t.copy()
    if kind=='ouch': t=warp(t,[((c['br'][0][0]+45,c['br'][0][1]),(80,38),(8,20),0),((c['br'][1][0]-55,c['br'][1][1]),(80,38),(-8,20),0)])
    for b in c['el']: t=fill(t,ell(t.shape,b,9))
    for p in (c['hap'] if kind=='happy' else c['lash']):
        if kind=='ouch':p=[(p[0][0],p[0][1]-4),(p[1][0],p[1][1]-22),(p[2][0],p[2][1]-4)]
        t=stroke(t,p,13)
    if kind in('shut','ouch'):
        t=fill(t,ell(t.shape,c['mouth'],4));lip=(120,125,215) if n=='y' else (118,128,205)
        if kind=='shut':
            a,b,d=c['shutm'];t=stroke(t,[(a[0]+40,a[1]+26),(b[0],b[1]+24),(d[0]-40,d[1]+26)],20,lip);t=stroke(t,c['shutm'],11)
        else: t=stroke(t,c['ouchm'],13)
    return t
def finish(n,t):
    if n=='d':
        m=B(glasses(t),.9).astype(np.float32)[...,None]/255;t=t*(1-m)+np.array([38,105,165],np.float32)*m
    return np.clip(t,0,255)
KIN=['smile','blink','happy','shut','ouch','wow']
if __name__=='__main__':
    rows=[]
    for n in 'dy':
        t,full=base(n);np.save(n+'_t.npy',t);cv2.imwrite(n+'_m.png',full);r=[]
        P=70;F=cv2.copyMakeBorder(full,P,P,P,P,cv2.BORDER_CONSTANT);ol=B(cv2.dilate(F,cv2.getStructuringElement(2,(35,35))),2.5)[...,None]/255.;m=B(F,2)[...,None]/255.
        for k in KIN:
            v=cv2.copyMakeBorder(finish(n,look(n,t,k)),P,P,P,P,cv2.BORDER_REPLICATE);o=np.full(v.shape,(165,225,255),np.float32)
            o=o*(1-ol)+INK*ol;o=o*(1-m)+v*m;r.append(cv2.resize(o.astype(np.uint8),(640,860),interpolation=cv2.INTER_AREA))
        rows.append(np.hstack(r))
    cv2.imwrite('sheet.png',np.vstack(rows));cv2.imwrite('big.png',np.hstack([rows[0][:,:640],rows[1][:,:640]]))
