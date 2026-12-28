"""python3 words.py KIND LANG [t …]: put brand, captions and labels on the clean film (stills when times are given)"""
import sys,subprocess,os
from film import *
import film,video
LG={'en':None,'zh':None,'ms':None,'ta':None}
def TF(z):
    f=ImageFont.truetype(D+'font/NotoSansTamil.ttf',round(z));f.set_variation_by_axes([600,100] if f.get_variation_axes()[0]['maximum']>200 else [100,600]);return f
def ff_(q):
    r=subprocess.check_output(['fc-match','-f','%{file}|%{index}',q]).decode().split('|');return r[0],int(r[1])
TX={
'zh':{'B':['颈椎和腰椎同时进行','先用双肘支撑，慢慢后仰','再把颈部躺在颈椎矫形枕上','两个弧度同时得到支撑'],'lab':['腰椎矫形枕','颈椎矫形枕'],'T':['胸椎侧弯矫正','侧躺下来','弯曲的一侧朝下'],'L':['腰椎侧弯矫正','侧躺下来','弯曲的一侧朝下'],'n':{'T':'胸椎侧弯矫形垫','L':'腰椎侧弯矫形垫'}},
'ms':{'B':['Leher dan pinggang serentak','Mula-mula, bersandar pada kedua-dua siku','Kemudian baring pada ortotik leher','Kedua-dua lengkung disokong serentak'],'lab':['Ortotik pinggang','Ortotik leher'],'T':['Pembetulan skoliosis torasik','Baring mengiring','Bahagian lengkung di bawah'],'L':['Pembetulan skoliosis lumbar','Baring mengiring','Bahagian lengkung di bawah'],'n':{'T':'Ortotik skoliosis torasik','L':'Ortotik skoliosis lumbar'}},
'ta':{'B':['கழுத்தும் கீழ் முதுகும் ஒன்றாக','முதலில் இரு முழங்கைகளிலும் சாயுங்கள்','பின்னர் கழுத்து ஆதரவில் சாயுங்கள்','இரண்டு வளைவுகளுக்கும் ஆதரவு'],'lab':['கீழ் முதுகு ஆதரவு','கழுத்து ஆதரவு'],'T':['மார்பு முதுகெலும்பு வளைவுத் திருத்தம்','பக்கவாட்டில் படுங்கள்','வளைந்த பக்கம் கீழே'],'L':['கீழ் முதுகெலும்பு வளைவுத் திருத்தம்','பக்கவாட்டில் படுங்கள்','வளைந்த பக்கம் கீழே'],'n':{'T':'மார்பு வளைவு ஆதரவு','L':'கீழ் முதுகு வளைவு ஆதரவு'}}}
kind,lg=sys.argv[1:3]
if lg!='en':
    b_=F('zh'==lg and 10 or 10) if False else None
    if lg in('zh','ta'):
        fam={'zh':'Noto Sans CJK SC:weight=180','ta':'Noto Sans Tamil:weight=180'}[lg];fp,ix=ff_(fam);k_={'zh':.98,'ta':.80}[lg];nf=lambda sz,w=180:TF(sz*k_) if lg=='ta' else ImageFont.truetype(fp,round(sz*k_),index=ix);old=video.F
        video.title.__globals__['F']=nf;br_=video.brand
        def brand2(r):
            video.brand.__globals__['F']=old;q=br_(r);video.brand.__globals__['F']=nf;return q
        film.brand=brand2;film.F=nf
v=Film(kind)
if lg!='en':
    x=TX[lg];G=(14,106,48);K_=(43,10,20)
    if kind=='B':
        s0={'ta':54,'ms':56,'zh':64}[lg];v.ti=[(video.title(c,G if i==3 else K_,False,s0),a,b) for i,(c,(_,a,b)) in enumerate(zip(x['B'],v.ti))];v.lab=[(n,b) for n,(_,b) in zip(x['lab'],v.lab)]
    else:
        R_=v.R;v.ti=[(video.title(x[kind][0],K_,R_,{'zh':60}.get(lg,46 if lg=='ta' else 50),190),.1,99),(video.title(x[kind][1],MR,R_,42,262),2.1,4.5),(video.title(x[kind][2],MR,R_,42,262),4.9,7.3)];v.lab=[(x['n'][kind],b) for _,b in v.lab]
src=D+f'm{kind}.mp4'
def rd(a=None):
    return subprocess.Popen(['ffmpeg','-v','error']+(['-ss',str(a)] if a is not None else [])+['-i',src,'-vf','scale=in_color_matrix=bt709:in_range=tv,format=rgb24','-f','rawvideo','-pix_fmt','rgb24']+(['-frames:v','1'] if a is not None else [])+['-'],stdout=subprocess.PIPE)
def one(raw,t):
    x=np.frombuffer(raw,np.uint8).reshape(H,W,3).astype(f32)/255;return (np.clip(v.words(x,t),0,1)*255+.5).astype('u1')
if len(sys.argv)>3:
    for t in map(float,sys.argv[3:]):
        if os.path.exists(src): raw=rd(t).stdout.read()
        else: raw=np.full((H,W,3),205,np.uint8).tobytes()
        cv2.imwrite(D+f'w{kind}{lg}{t}.jpg',one(raw,t)[...,::-1])
else:
    os.makedirs(D+'out',exist_ok=True);o=D+f'out/{kind}-{lg}.mp4';C_=['-pix_fmt','yuv420p','-preset','medium','-movflags','+faststart','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709']
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-filter_complex','[0]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,split[a][b];[b]scale=1280:720:flags=lanczos[c]','-map','[a]','-c:v','libx264','-crf','17']+C_+[o,'-map','[c]','-c:v','libx264','-crf','23']+C_+[o.replace('.mp4','-web.mp4')],stdin=subprocess.PIPE)
    r=rd()
    for i in range(v.T*30):
        q=r.stdout.read(W*H*3)
        if len(q)<W*H*3:print('short',i);break
        ff.stdin.write(one(q,i/30).tobytes())
    ff.stdin.close();assert ff.wait()==0;print('done',o,i+1)
