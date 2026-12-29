"""python3 force.py s T…  |  python3 force.py v : two lumbar bones, squeezed on the left, slid on the right"""
import sys,os,pickle,time
import model
from scene import *
import scene
P6='/home/claude/m/r6/'
def smooth(m,n=5):
    from scipy.sparse import coo_matrix
    v,_,t=m;e=np.concatenate([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]);A=coo_matrix((np.ones(2*len(e)),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),(len(v),)*2).tocsr();A.data[:]=1;d=np.asarray(A.sum(1));x=v.astype(float)
    for i in range(n):
        for k in(.6,-.62):x=x+k*(A@x/d-x)
    g=np.zeros_like(x);c=np.cross(x[t[:,1]]-x[t[:,0]],x[t[:,2]]-x[t[:,0]])
    for i in range(3):np.add.at(g,t[:,i],c)
    g/=np.linalg.norm(g,axis=1,keepdims=True)+1e-9;s=np.sign((g*_).sum(1).mean());return x.astype(f32),(g*s).astype(f32),t
def fine():
    p=P6+'L.pkl'
    if not os.path.exists(p):
        o=model.mesh;model.mesh=lambda fn,lo,hi,h:o(fn,lo,hi,.62);m=model.bone('L');model.mesh=o;m=smooth(m);pickle.dump(m,open(p,'wb'))
    return pickle.load(open(p,'rb'))
V_,N_,T_=fine();SC=4.35;YAW=np.radians(float(os.environ.get('YAW','24')));HD=11.5;HB=18.
ease=lambda u:(lambda x:x*x*x*(x*(6*x-15)+10))(np.clip(u,0,1))
def world(q,n,cx,cy):
    """body frame (up, front, side) -> room, turned a little so the facet joints face us"""
    c,s=np.cos(YAW),np.sin(YAW);f=lambda a:np.stack([a[:,1]*c+a[:,2]*s,a[:,0],a[:,2]*c-a[:,1]*s],-1)
    w=f(q-np.array([0,-38,0]))*SC;w[:,0]+=cx;w[:,1]+=-cy;return w.astype(f32),f(n).astype(f32)
def hot(up):
    q=np.stack([V_[:,0],V_[:,1],np.abs(V_[:,2])],-1);c=np.array([-20,-51,17.]) if up else np.array([20,-51,21.])
    return np.exp(-(((q-c)/np.array([15,9,11]))**2).sum(1)).astype(f32)
HU,HL=hot(True),hot(False)
def disc(h,bulge,slide):
    ph=np.linspace(0,2*np.pi,181);d,w=27*.965,37*.965;o=np.cos(ph)*d;o=np.where(o<0,o*.86,o);z=np.sin(ph)*w;R=[];Q=[];ts=np.linspace(0,1,25);arc=np.concatenate([[0],np.cumsum(np.hypot(np.diff(o),np.diff(z)))])
    for t in ts:
        k=1+(.035+bulge)*np.sin(np.pi*t)**.8;R.append(np.stack([-h/2+h*t+0*o,o*k+slide*(ease(t)*.4+t*.6),z*k],-1));Q.append(np.stack([arc,t*HD+0*o,0*o],-1))
    P=np.array(R);v,n,t=strip(P,P-P.mean(1,keepdims=True)*np.array([1,1,1]));return v,n,t,np.array(Q).reshape(-1,3).astype(f32)
def pair(cx,cy,comp,sl):
    h=HD-comp*5.4;d=sl*7.5;up=np.array([h/2+HB-.6,d*.55,0]);lo=np.array([-h/2-HB+.6,-d*.45,0]);I=[];O=[]
    for o,H_,k in((up,HU,sl),(lo,HL,sl)):
        w,n=world(V_+o,N_,cx,cy);I.append(((w,n,T_),V_,8,np.clip(H_*1.7,0,1)*k));O.append(((w,T_),3))
    v,n,t,q=disc(h+1.6,comp*.17,d);v=v+np.array([0,-d*.45,0]);w,n=world(v,n,cx,cy);I.append(((w,n,t),q,13,np.full(len(w),max(comp*.62,sl*.45),f32)));O.append(((w,t),3))
    return I,O
CX=(600,1320);CY=628
BG=None
def bg():
    global BG
    if BG is None:
        y,x=np.mgrid[0:H,0:W].astype(f32);g=1.02-.30*((x-960)/1100)**2-.22*((y-520)/800)**2;BG=(np.array([.70,.685,.665],f32)*g[...,None])*.78+cv2.GaussianBlur(WALL,(0,0),30)*.22
    return BG
def body(k):
    I,O=pair(CX[0],CY,k,0);J,Q=pair(CX[1],CY,0,k);b=draw(I+J,1.,'sag',aoR=40,tint=np.array([.86,.05,.045],f32),tk=.92,occ=O+Q);m=dn(b[1])[...,None];o=dn(b[0]);t=dn(np.clip(b[2],0,1))
    gl=cv2.GaussianBlur(t,(0,0),26);sh=cv2.GaussianBlur(np.roll(dn(b[1]),(26,14),(0,1)),(0,0),34)[...,None]*.20
    return o,m,gl[...,None],sh
def comp_(B,pu):
    o,m,gl,sh=B;x=bg()*(1-sh)*(1-m)+o;g=np.clip(gl*1.5,0,1)*(.10+.12*pu);x=x*(1-g)+np.array([1.,.16,.10],f32)*g;return tone(x)
TX={'en':(('Compressive force','Squashes'),('Shearing force','Slides'),('The disc takes the load','The facet joints hold it back')),'zh':(('压缩力','往下压'),('剪切力','往前滑'),('椎间盘承受压力','小关节把它挡住'))}
from video import crest,FP,CJ
from PIL import Image,ImageDraw,ImageFont,ImageFilter
MR=(87,16,36);CW=1440;import subprocess;CB=subprocess.check_output(['fc-match','-f','%{file}|%{index}','Noto Sans CJK SC:weight=200']).decode().split('|')
def words(lg):
    big=lambda z:ImageFont.truetype(FP(200),z) if lg=='en' else ImageFont.truetype(CB[0],z,index=int(CB[1]))
    def lay(fn):
        im=Image.new('RGBA',(CW,H),(0,0,0,0));fn(im,ImageDraw.Draw(im));a=np.asarray(im).astype(f32)/255;return a[...,:3],a[...,3:]
    a,b,c=TX[lg]
    def base(im,d):
        cr=crest(104);f1,f2=ImageFont.truetype(FP(180),42),ImageFont.truetype(CJ[0],35,index=int(CJ[1]));w=max(d.textlength('Macquarie Chiropractic',f1),d.textlength('迈钶瑞脊椎矫正诊所',f2));x=(CW-w-cr.width-22)/2
        im.paste(cr,(int(x),26),cr);d.text((x+cr.width+22,30),'Macquarie Chiropractic',MR,f1);d.text((x+cr.width+22,80),'迈钶瑞脊椎矫正诊所',MR,f2);d.line([(720,180),(720,1040)],(255,255,255,170),4)
        for k,(t,s) in enumerate((a,b)):
            X=360+720*k;d.text((X,205),t,(43,10,20),big(74),anchor='mm');d.text((X,280),s,(168,30,58),big(54),anchor='mm')
    def cap(im,d):
        for k,s in enumerate(c):
            X=360+720*k;f=big(42);w=d.textlength(s,f)+64;d.rounded_rectangle([X-w/2,972,X+w/2,1044],36,MR);d.text((X,1008),s,'white',f,anchor='mm')
    return lay(base),lay(cap)
def arrow(im,x,y,ang,L,a):
    """a fat arrow whose tip is at x,y"""
    import math
    c,s=math.cos(ang),math.sin(ang);P=[(0,0),(-62,-52),(-62,-22),(-L,-22),(-L,22),(-62,22),(-62,52)];Q=[((x+p*c-q*s)*4,(y+p*s+q*c)*4) for p,q in P]
    m=np.zeros((H*2,CW*2),'u1');cv2.fillPoly(m,[np.array(Q,float).round().astype(np.int32)//2],255);m=cv2.resize(m,(CW,H),interpolation=cv2.INTER_AREA).astype(f32)/255;sh=cv2.GaussianBlur(np.roll(m,(8,4),(0,1)),(0,0),9)[...,None]
    im=im*(1-.28*sh*a);return im*(1-m[...,None]*a)+np.array([.78,.11,.20],f32)*m[...,None]*a
def load(t): return float(ease((t-1)/1.5)*(1-ease((t-5.6)/1.3)))
def frame(B,k,t,Wd):
    x=comp_(B,.5+.5*np.cos((t-2.5)*2*np.pi/1.55))[:,240:1680];nud=14*(1-k)
    al=min(1,.35+k)
    pi=np.pi;x=arrow(x,512,410+18*k-nud,pi/2,76,al);x=arrow(x,512,862-22*k+nud,-pi/2,76,al)
    x=arrow(x,1330+40*k-nud,386,0,190,al);x=arrow(x,1140-34*k+nud,874,pi,190,al)
    x=x*(1-Wd[0][1])+Wd[0][0]*Wd[0][1];c=Wd[1];a=np.clip(k*1.6-.6,0,1);x=x*(1-c[1]*a)+c[0]*c[1]*a
    return (np.clip(x,0,1)*255+.5).astype('u1')
if __name__=='__main__':
    if sys.argv[1]=='s':
        for i,t in enumerate(map(float,sys.argv[2:])):
            k=load(t);x=frame(body(k),k,t,words(('en','zh')[i%2]));cv2.imwrite(P6+f's{i}.png',x[...,::-1])
    else:
        import subprocess
        N=240;ks=[round(load(i/30),4) for i in range(N)];C={}
        for lg in('en','zh'):
            Wd=words(lg);o=P6+f'force-{lg}';e=['-pix_fmt','yuv420p','-preset','medium','-movflags','+faststart','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709']
            ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{CW}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','18']+e+[o+'.mp4'],stdin=subprocess.PIPE)
            for i,k in enumerate(ks):
                f=P6+f'c/{k:.4f}.npz'
                if not os.path.exists(f):os.makedirs(P6+'c',exist_ok=True);np.savez(f,*[a.astype(np.float16) for a in body(k)])
                z=np.load(f);B=[z[n].astype(f32) for n in z.files];ff.stdin.write(frame(B,k,i/30,Wd).tobytes())
                if i%20==0:print(lg,i,flush=True)
            ff.stdin.close();assert ff.wait()==0
        print('done')
