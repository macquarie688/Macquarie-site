import sys,os,subprocess,time
from cor import *
import t1
from PIL import Image,ImageDraw,ImageFont,ImageFilter
D='/home/claude/m/r4/';FP=lambda w:subprocess.check_output(['fc-match','-f','%{file}',f'Fira Sans:weight={w}']).decode();CJ=subprocess.check_output(['fc-match','-f','%{file}|%{index}','Noto Sans CJK SC:weight=100']).decode().split('|')
F=lambda sz,w=180:ImageFont.truetype(FP(w),sz)
def crest(h):
    a=cv2.imread('/home/claude/macquarie-site/p/29fc49cbf922b8d236b2250fff06037f.webp');m=np.zeros((a.shape[0]+2,a.shape[1]+2),'u1');b=a.copy()
    for p in((0,0),(a.shape[1]-1,0),(0,a.shape[0]-1),(a.shape[1]-1,a.shape[0]-1)):cv2.floodFill(b,m,p,(0,0,0),(7,)*3,(7,)*3,4|(255<<8)|cv2.FLOODFILL_MASK_ONLY)
    al=255-m[1:-1,1:-1];im=Image.fromarray(np.dstack([a[...,::-1],al]));return im.resize((round(h*im.width/im.height),h),Image.LANCZOS)
CR=crest(118);MR=(87,16,36)
def layer(fn):
    im=Image.new('RGBA',(W,H),(0,0,0,0));fn(im,ImageDraw.Draw(im));a=np.asarray(im).astype(f32)/255;return a[...,:3],a[...,3:]
def brand(right):
    def f(im,d):
        f1,f2=F(41),ImageFont.truetype(CJ[0],35,index=int(CJ[1]));a,b='Macquarie Chiropractic','迈钶瑞脊椎矫正诊所';w=max(d.textlength(a,f1),d.textlength(b,f2));x=W-70-w-CR.width-22 if right else 70
        im.paste(CR,(int(x),46),CR);d.text((x+CR.width+22,54),a,MR,f1);d.text((x+CR.width+22,104),b,MR,f2)
    return layer(f)
def title(s,col,right,sz=64,y=186):
    def f(im,d):
        ft=F(sz,200);x=W-70-d.textlength(s,ft) if right else 70
        g=Image.new('RGBA',(W,H),(255,255,255,0));ImageDraw.Draw(g).text((x,y),s,(255,255,255,150),ft);im.alpha_composite(g.filter(ImageFilter.GaussianBlur(9)));d.text((x,y),s,col,ft)
    return layer(f)
def pills(P):
    def f(im,d):
        ft=F(36,180)
        for s,x,y in P:
            w=d.textlength(s,ft)+56;d.line([(x,y),(x,982)],MR,3);d.ellipse([x-7,y-7,x+7,y+7],MR);d.rounded_rectangle([x-w/2,980,x+w/2,1042],31,MR);d.text((x,1010),s,'white',ft,anchor='mm')
    return layer(f)
over=lambda o,L_,a:o*(1-L_[1]*a)+L_[0]*L_[1]*a
cap=lambda t,a,b:float(ez((t-a)/.5)*(1-ez((t-b)/.4)))
def st(s): u=s/L;return -(ez((s-20)/170)*.50+ez((u-.30)/.4)*.13)-.10*ez((u-.80)/.2)
class V:
    def __init__(s,kind):
        s.k=kind;s.right=kind=='L'
        if kind=='B':
            s.mode='sag';s.bl=t1.B;s.x=[];n=len(t1.A1);s.s=(np.arange(n)+.5)*DS;s.A0=st(s.s);s.cap=['Neck and low back together','Lean back slowly','Rest on both orthotics','Both curves supported together'];s.lab=[('Lumbar orthotic',s.bl[0].x-20),('Cervical orthotic',s.bl[1].x)]
        else:
            s.mode='cor';b,pl=setup(kind);s.bl=[b];s.x=[(pl,pl[0],10,None)];nm='Thoracic' if kind=='T' else 'Lumbar';s.cap=[nm+' scoliosis','Lie down sideways','Curve side down','Supported while you rest'];s.lab=[(nm+' scoliosis orthotic',b.x)]
        s.br=brand(s.right);s.ti=[title(c,(14,106,48) if i==3 else (43,10,20),s.right) for i,c in enumerate(s.cap)];s.key=None
        if kind!='B':s.ti=[title(nm+' scoliosis correction',(43,10,20),s.right,54,190),title('Lie down sideways',MR,s.right,42,258),title('Curve side down',MR,s.right,42,258)]
    def pose(s,k):
        if s.k!='B':return mk(s.k,k)
        u=s.s/L;kk=ez((k-u*.34)/.66);p=Pose(s.A0*(1-kk)+t1.A1*kk,(400,728),'sag',float(-.02+.04*ez((k-.34)/.66)));p.hot='LC';p.scol=None;return p
    def frame(s,t):
        k=float(np.clip((t-1.5)/4.6,0,1));Z=1+(.2*float(ez((t-3.6)/3)) if s.k=='B' else .0);key=(round(k,5),round(Z,5))
        if key!=s.key:
            p=s.pose(k);I=items(p,s.bl,s.mode)+s.x;b=draw(I,Z,s.mode);bm=dn(b[1])[...,None];s.o=dn(b[0])+WALL*(1-bm);sp=spine(p,p.scol,ribs=s.k!='B')
            r=draw(sp,Z,s.mode,aoR=26,tint=RED,tk=.92);g=draw(sp,Z,s.mode,aoR=26,tint=GRN,tk=.92) if t>6 else r
            a=dn(r[1]);f=cv2.dilate(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)));h=np.clip(cv2.GaussianBlur(f,(0,0),15*Z)*1.35,0,1)**1.15*.66
            hot=dn(np.clip(r[2],0,1));s.hot=np.clip(cv2.GaussianBlur(cv2.dilate(hot,np.ones((9,9),'u1')),(0,0),17*Z)*1.25,0,1)[...,None]
            s.h,s.a,s.r,s.g,s.key=h[...,None],a[...,None],dn(r[0]),dn(g[0]),key
        ok=float(ez((t-6.4)/1.5));pu=.5+.5*np.cos((t-7.9)*2.6) if t>7.9 else ok if t>6.4 else .5-.5*np.cos(t*3.2)*0
        o=s.o*(1-s.h)+np.array([.62,.64,.66],f32)*s.h;gc=np.array([.95,.10,.08],f32)*(1-ok)+np.array([.12,.80,.22],f32)*ok;hh=s.hot*(.30+.26*pu);o=o*(1-hh)+gc*hh
        o=o*(1-s.a)+s.r*(1-ok)+s.g*ok
        if s.right:o=o[:,::-1]
        v=tone(o);fx=lambda x:(lambda q:W-q if s.right else q)((x-780)*Z+780);v=over(v,s.br,1)
        for L_,(a,b) in zip(s.ti,((.2,1.7),(2.1,4.5),(4.9,7.3),(7.8,99)) if s.k=='B' else ((.1,99),(2.1,4.5),(4.9,7.3))):
            c=cap(t,a,b)
            if c>0:v=over(v,L_,c)
        la=float(ez((t-.35)/.5))
        if la>0:v=over(v,pills([(n,fx(x),(TY+(14 if s.k=='B' else 14)-1040)*Z+1040) for n,x in s.lab]),la)
        return (np.clip(v,0,1)*255+.5).astype('u1')
NAME={'B':'Cervical and lumbar orthotics together','L':'Lumbar scoliosis orthotic side lying','T':'Thoracic scoliosis orthotic side lying'}
if __name__=='__main__':
    m,kind=sys.argv[1],sys.argv[2];v=V(kind)
    if m=='s':
        for t in map(float,sys.argv[3:]):s0=time.time();cv2.imwrite(D+f's{kind}{t}.png',v.frame(t)[...,::-1]);print(time.time()-s0)
    else:
        o=D+f'tmp{kind}.mp4';ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','16','-preset','veryfast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',o],stdin=subprocess.PIPE)
        for i in range(360):
            ff.stdin.write(v.frame(i/30).tobytes())
            if i%30==0:print(kind,i,time.strftime('%H:%M:%S'),flush=True)
        ff.stdin.close();assert ff.wait()==0;os.replace(o,D+NAME[kind]+'.mp4');print('done',kind,flush=True)
