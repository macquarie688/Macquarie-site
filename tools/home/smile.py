"""Lifts the corners of Dr Disney's smile (cartoon face). Gives faces dict with 'grin'."""
import json,base64,io,numpy as np,cv2
from PIL import Image
def grin(b64,up=17,wide=9):
    im=np.array(Image.open(io.BytesIO(base64.b64decode(b64))).convert('RGBA'));S=2
    im=cv2.resize(im,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC);h,w=im.shape[:2]
    y,x=np.mgrid[0:h,0:w].astype(np.float32);x/=S;y/=S;dx=np.zeros_like(x);dy=np.zeros_like(x)
    g=lambda cx,cy,sx,sy:np.exp(-((x-cx)/sx)**2-((y-cy)/sy)**2)
    u=(x-196)/53;ex=1/(1+np.exp((np.abs(x-196)-72)/7));ey=np.exp(-(np.abs(y-436)/38)**3)
    dy+=(-up*np.minimum(u*u,1.7)+3)*ex*ey;dx+=wide*np.clip(u,-1.2,1.2)*ex*ey
    for cx in(116,266): dy-=4*g(cx,376,28,24)          # cheeks lift
    mx,my=x-dx,y-dy
    a=im.astype(np.float32);a[...,:3]*=a[...,3:]/255
    o=cv2.remap(a,mx*S,my*S,cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT);al=np.clip(o[...,3:],1e-3,255);o[...,:3]=o[...,:3]*255/al
    o=np.clip(o,0,255).astype(np.uint8)
    # crease at each corner
    f=io.BytesIO();Image.fromarray(o,'RGBA').save(f,'WEBP',quality=92);return base64.b64encode(f.getvalue()).decode(),Image.fromarray(o,'RGBA')
if __name__=='__main__':
    F=json.load(open('/home/claude/macquarie-site/tools/home/faces/faces.json'));b=F['d']['img']['smile']
    o=Image.new('RGB',(1720,760),'#c33')
    a=Image.open(io.BytesIO(base64.b64decode(b))).convert('RGBA').resize((570,748));o.paste(a,(0,5),a)
    for i,(u,wd) in enumerate(((11,7),(15,9))): c=grin(b,u,wd)[1].resize((570,748));o.paste(c,(575*(i+1),5),c)
    o.save('ig/sheet.png')
