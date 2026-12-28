import sys,subprocess,time,os
from look import *
from video import title,brand,over,cap,F,layer,MR
D='/home/claude/m/r4/'
def pillz(P):
    def f(im,d):
        ft=F(36,180)
        for s,x,y in P:
            w=d.textlength(s,ft)+56;d.line([(x,y),(x,1000)],MR,3);d.ellipse([x-7,y-7,x+7,y+7],MR);d.rounded_rectangle([x-w/2,996,x+w/2,1058],31,MR);d.text((x,1026),s,'white',ft,anchor='mm')
    return layer(f)
NM={'B':'Cervical and lumbar orthotics realistic','L':'Lumbar scoliosis orthotic realistic','T':'Thoracic scoliosis orthotic realistic'}
class Film:
    def __init__(s,k):
        s.k=k;s.R=k=='L';s.X=np.load(D+f'cloth{k}.npy',mmap_mode='r');s.end=(len(s.X)-1)/30-.05;s.bs,_=blocks(k);s.key=None;s.br=brand(s.R);n={'T':'Thoracic','L':'Lumbar'}.get(k)
        G=(14,106,48);K_=(43,10,20)
        if k=='B':
            s.T=15;s.ti=[(title(c,G if i==3 else K_,False),a,b) for i,(c,a,b) in enumerate((('Neck and low back together',.2,1.3),('First, lean back onto both elbows',1.7,5.4),('Then lean back onto the neck orthotic',5.8,10.2),('Both curves supported together',10.7,99)))];s.lab=[('Lumbar orthotic',s.bs[0]),('Cervical orthotic',s.bs[1])]
        else:
            s.T=12;s.ti=[(title(n+' scoliosis correction',K_,s.R,54,190),.1,99),(title('Lie down sideways',MR,s.R,42,258),2.1,4.5),(title('Curve side down',MR,s.R,42,258),4.9,7.3)];s.lab=[(n+' scoliosis orthotic',s.bs[0])]
    def zoom(s,t): return 1+.17*sm(t,6.6,9.9) if s.k=='B' else 1.
    def body(s,t):
        """picture of the patient and the see-through spine, before captions"""
        tt=min(t,s.end);Z=s.zoom(t);f=tt*30;i=int(f+.05);X=np.array(s.X[i]);md='sag' if s.k=='B' else 'cor';p,I,O,hr=scene(s.k,tt,X);b=draw(I,Z,md,hair=hr,occ=O);m=dn(b[1])[...,None];o=dn(b[0])+WALL*(1-m);sp=spine(p,p.scol,ribs=s.k!='B')
        r=draw(sp,Z,md,aoR=26,tint=RED,tk=.92);late=t>(10 if s.k=='B' else 6);g=draw(sp,Z,md,aoR=26,tint=GRN,tk=.92) if late else r
        a=dn(r[1]);q=cv2.dilate(a,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)));h=np.clip(cv2.GaussianBlur(q,(0,0),15*Z)*1.35,0,1)**1.15*.60;hot=dn(np.clip(r[2],0,1));hot=np.clip(cv2.GaussianBlur(cv2.dilate(hot,np.ones((9,9),'u1')),(0,0),17*Z)*1.25,0,1)
        return o,h[...,None],a[...,None],dn(r[0]),dn(g[0]),hot[...,None]
    def frame(s,t,clean=False):
        k=round(max(min(t,s.end),1.26 if s.k=='B' else 1.44),4)
        if k!=s.key:s.key=k;s.c=s.body(k)
        o,h,a,r,g,hot=s.c;t0,t1_=((10.3,11.7) if s.k=='B' else (6.4,7.9));ok=sm(t,t0,t1_);pu=.5+.5*np.cos((t-t1_)*2.6) if t>t1_ else ok
        o=o*(1-h)+np.array([.62,.64,.66],f32)*h;gc=np.array([.95,.10,.08],f32)*(1-ok)+np.array([.12,.80,.22],f32)*ok;hh=hot*(.26+.24*pu);o=o*(1-hh)+gc*hh;o=o*(1-a)+r*(1-ok)+g*ok
        if s.R:o=o[:,::-1]
        x=tone(o);gr=np.random.default_rng(round(t*30)).normal(0,.0075,(H//2,W//2)).astype(f32);x=x+cv2.resize(gr,(W,H),interpolation=cv2.INTER_LINEAR)[...,None]*(1-.6*x)
        if clean:return (np.clip(x,0,1)*255+.5).astype('u1')
        return (np.clip(s.words(x,t),0,1)*255+.5).astype('u1')
    def words(s,x,t):
        x=over(x,s.br,1)
        for L_,a_,b_ in s.ti:
            c=cap(t,a_,b_)
            if c>0:x=over(x,L_,c)
        la=sm(t,.35,.85)
        if la>0:
            Z=s.zoom(t);P=[]
            for n,b in s.lab:
                X_,Y_=spot(b.x-(16 if s.k=='B' and b is s.bs[0] else 0),-TY+12,b.D,Z);P.append((n,W-X_ if s.R else X_,Y_))
            x=over(x,pillz(P),la)
        return x
if __name__=='__main__':
    v=Film(sys.argv[2])
    if sys.argv[1]=='s':
        for t in map(float,sys.argv[3:]):t0=time.time();cv2.imwrite(D+f'v{v.k}{t}.png',v.frame(t)[...,::-1]);print(time.time()-t0,flush=True)
    else:
        a,b=int(sys.argv[3]),min(int(sys.argv[4]),v.T*30);o=D+f'p{v.k}{a:03d}.mp4'
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','9','-preset','veryfast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',o+'.tmp.mp4'],stdin=subprocess.PIPE)
        for i in range(a,b):
            ff.stdin.write(v.frame(i/30,True).tobytes())
            if i%10==0:print(v.k,i,time.strftime('%H:%M:%S'),flush=True)
        ff.stdin.close();assert ff.wait()==0;os.replace(o+'.tmp.mp4',o);print('done',o,flush=True)
