import cv2,numpy as np
from scipy.interpolate import splprep,splev
# outline of face without hair/ears (jaw), ears, hair in 3x crop coordinates
J={'d':[(136,640),(138,740),(146,830),(160,920),(182,1000),(214,1080),(258,1155),(312,1212),(372,1245),(440,1258),(510,1246),(585,1212),(655,1160),(715,1098),(757,1030),(780,960),(790,880),(800,780),(812,680)],
   'y':[(134,560),(128,680),(120,800),(120,900),(130,985),(150,1065),(182,1140),(226,1205),(280,1262),(340,1300),(410,1318),(480,1305),(560,1262),(630,1205),(672,1140),(716,1060),(752,980),(785,900),(796,800)]}
E={'d':[[(140,715),(110,710),(76,718),(54,745),(56,790),(74,835),(96,885),(124,925),(150,939),(164,925)],[(808,690),(838,668),(878,660),(912,672),(931,706),(927,760),(905,815),(876,865),(845,893),(812,897),(794,885)]],
   'y':[[(134,722),(100,708),(72,722),(56,770),(58,810),(80,842),(104,868),(120,884)],[(800,775),(830,730),(872,708),(920,707),(962,728),(988,775),(985,825),(955,875),(925,915),(880,955),(835,982),(795,985),(772,968)]]}
def sp(p,closed=False,n=400):
    p=np.array(p,float)
    if closed: p=np.vstack([p,p[:1]])
    t,_=splprep(p.T,s=0,per=closed,k=min(3,len(p)-1)); return np.array(splev(np.linspace(0,1,n),t)).T
def masks(n,im):
    h,w=im.shape[:2]; g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
    face=np.zeros((h,w),np.uint8); j=sp(J[n]); top=np.array([[w*.80,h*.35],[w*.2,h*.35]]); cv2.fillPoly(face,[np.vstack([j,top]).astype(np.int32)],255)
    ears=np.zeros_like(face)
    for e in E[n]: cv2.fillPoly(ears,[sp(e,True).astype(np.int32)],255)
    lim={'d':700,'y':760}[n]
    hair=(cv2.GaussianBlur(g,(0,0),3)<150).astype(np.uint8)*255; hair[lim:]=0
    hair=cv2.morphologyEx(hair,cv2.MORPH_CLOSE,np.ones((25,25),np.uint8)); hair=cv2.morphologyEx(hair,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(13,13)))
    # skin above the brow that is inside the head
    a=face|hair; a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(41,41)))
    c,_=cv2.findContours(a,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); a=np.zeros_like(a); cv2.drawContours(a,[max(c,key=cv2.contourArea)],-1,255,-1)
    return face,ears,hair,a
if __name__=='__main__':
    out=[]
    for n in 'dy':
        im=cv2.imread(n+'3.png'); f,e,hr,a=masks(n,im); full=a|e
        s=im.copy()
        for _ in range(4): s=cv2.bilateralFilter(s,15,28,12)
        s=cv2.edgePreservingFilter(s,flags=1,sigma_s=30,sigma_r=.22)
        lab=cv2.cvtColor(s,cv2.COLOR_BGR2LAB).astype(np.float32)
        L=lab[...,0]/255
        # soft toon steps
        k=9; q=np.floor(L*k)/k; fr=L*k-np.floor(L*k); q=(np.floor(L*k)+1/(1+np.exp(-(fr-.5)*14)))/k
        lab[...,0]=np.clip(q*255*1.05+6,0,255); lab[...,1]=(lab[...,1]-128)*1.12+128; lab[...,2]=(lab[...,2]-128)*1.1+128
        t=cv2.cvtColor(lab.astype(np.uint8),cv2.COLOR_LAB2BGR)
        g=cv2.cvtColor(cv2.bilateralFilter(im,11,20,8),cv2.COLOR_BGR2GRAY).astype(np.float32)/255
        d=cv2.GaussianBlur(g,(0,0),2.6)-.975*cv2.GaussianBlur(g,(0,0),4.4); ln=np.where(d>0.006,1,1+np.tanh(70*(d-.006))); ln=cv2.GaussianBlur(ln.astype(np.float32),(0,0),1)[...,None]
        ink=np.array([28,15,61],np.float32); t=t*ln+ink*(1-ln)
        m=cv2.GaussianBlur(full,(0,0),2.5)[...,None]/255.
        ol=cv2.GaussianBlur(cv2.dilate(full,cv2.getStructuringElement(2,(29,29))),(0,0),2.5)[...,None]/255.
        bg=np.full(im.shape,(165,225,255),np.float32)
        r=bg*(1-ol)+ink*ol; r=r*(1-m)+t*m; out.append(cv2.resize(r.astype(np.uint8),(975,1305)))
    cv2.imwrite('toon.png',np.hstack(out))
