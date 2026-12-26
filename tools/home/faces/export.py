import cv2,numpy as np,base64,json
from toon2 import *
out={}
for n,chin,k in(('d',(440,1258),.1375),('y',(410,1318),.131)):
    t,full=base(n);P=44;pad=lambda a,m:cv2.copyMakeBorder(a,P,P,P,P,m)
    F=pad(full,cv2.BORDER_CONSTANT);F[-P-(full.shape[0]-1300 if n=='d' else 1):]=0
    al=B(cv2.dilate(F,cv2.getStructuringElement(2,(53,53))),2).astype(np.float32);m=B(F,2)[...,None]/255.
    f=lambda v:pad(v,cv2.BORDER_REPLICATE)*m+INK*(1-m)
    H=560;W=round(al.shape[1]*H/al.shape[0]);b0=f(finish(n,look(n,t,'smile')))
    def enc(v,a,q):
        a=np.repeat(a[...,None],3,2)[...,0] if a.ndim==2 else a
        im=np.dstack([cv2.resize(v,(W,H),interpolation=cv2.INTER_AREA),cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA)]);im=np.clip(im,0,255).astype(np.uint8);im[im[...,3]==0]=0
        return cv2.imencode('.webp',im,[cv2.IMWRITE_WEBP_QUALITY,q])[1].tobytes()
    o={'smile':enc(b0,al,80)}
    for kd in KIN[1:]:
        v=f(finish(n,look(n,t,kd)));df=(np.abs(v-b0).max(2)>5).astype(np.uint8)*255
        df=cv2.morphologyEx(df,cv2.MORPH_OPEN,np.ones((3,3)));df=B(cv2.dilate(df,cv2.getStructuringElement(2,(17,17))),3).astype(np.float32)
        o[kd]=enc(v,np.minimum(df,al),76)
    out[n]=dict(x=round(-(chin[0]+P)*k,2),y=round(-(chin[1]+P)*k,2),w=round(al.shape[1]*k,2),h=round(al.shape[0]*k,2),img={a:base64.b64encode(b).decode() for a,b in o.items()})
    print(n,{a:len(b) for a,b in o.items()},{a:out[n][a] for a in 'xywh'})
json.dump(out,open('faces.json','w'))
