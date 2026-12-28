from model import *
import pickle
SH,E,Wr=(628,8,250),(398,16,276),(262,138,158)
def shirt2():
    import model
    def fn(p):
        s,o,z=p;f=torso(p)-7;wv=np.exp(-((s-110)/75)**2)+.9*np.exp(-((s-600)/70)**2)*(np.abs(z)>90)+.28
        f=f+folds(p,1.)*4.6*wv;f=smax(f,(s-(752-.36*o)),6);return smax(f,(20+5*vn(o/60,z/60,s*0+3))-s,7)
    return mesh(fn,(4,-165,-335),(800,215,335),5)
def sleeve():
    def fn(p):
        f=cap(p,(634,8,249),(470,14,268),67,58);f=f+folds(p,1.)*3.6
        return smax(f,470-p[0]+.10*(p[2]-276),3)
    return mesh(fn,(455,-75,170),(715,90,345),4)
def upper():
    return mesh(lambda p:smin(path(p,[(640,8,238),(572,11,255),(490,14,267),E],[56,49,43,38],k=14),ell(p,(394,2,280),(26,28,24)),14),(345,-60,170),(710,85,335),3)
FG=[  # each finger: knuckle, middle joint, end joint, tip, radius
 ((224,150,84),(219,157,55),(214,155,35),(210,148,19),9.0),
 ((208,150,82),(200,157,49),(194,155,27),(190,147,10),9.3),
 ((193,148,85),(182,154,54),(175,151,33),(171,143,17),8.8),
 ((180,144,92),(167,148,68),(160,144,52),(156,137,39),7.8)]
TH=((249,147,118),(258,153,98),(256,155,78),(250,152,62),10.6)
def fore():
    def fn(p):
        f=path(p,[E,(350,58,241),(300,104,196),Wr],[38,37,28,20.5],k=18)
        f=smin(f,path(p,[Wr,(240,149,132),(224,151,108)],[20,22,20],(1,.60,1),k=12),9);f=smin(f,path(p,[Wr,(222,148,128),(200,150,103)],[18,21,20],(1,.58,1),k=12),9);f=smin(f,cap(p,(212,150,100),(192,147,98),17,15,(1,.62,1)),9)
        f=smin(f,ell(p,(258,152,166),(9,8,9)),7)                                                  # wrist bone
        for (k,m,e,t,r) in FG:                                                                    # tendons on the back of the hand
            f=smin(f,cap(p,(k[0],k[1]+6.5,k[2]),(.45*k[0]+.55*250,155.5,142),3.4,2.2),6)
        g=None
        for (k,m,e,t,r) in FG+[TH]:
            q=path(p,[k,m,e,t],[r*1.06,r*.96,r*.88,r*.78],k=3);q=smin(q,ell(p,k,(r*1.18,r*1.1,r*1.15)),4);q=smin(q,ell(p,(m[0],m[1]+.5,m[2]),(r*1.07,r*1.04,r*.85)),3)
            kn=nz_(np.array(t,float)-e);up=nz_(np.array([.1,1,.25])-kn*(np.array([.1,1,.25])@kn));c=np.array(t,float)-kn*1.0+up*r*.62
            q=smax(q,-ell(p,tuple(c+up*r*.62),(r*.72,r*.36,r*1.02)),1.6)                          # flat bed for the nail
            for w,dp in((m,1.),(e,.8)):
                for sh in(-1.7,1.7):q=q+.55*dp*np.exp(-((sum((p[i]-w[i])*kn[i] for i in range(3))-sh)/.8)**2)*(p[1]>w[1]+r*.3)      # knuckle lines
            g=q if g is None else smin(g,q,1.0)
        return smin(f,g,6)
    v,n,t=mesh(fn,(138,-45,-2),(450,190,330),2.0)
    return v,n,t
def nz_(a):return a/np.linalg.norm(a)
def nailmask(v):
    m=np.zeros(len(v))
    for (k,mm,e,t,r) in FG+[TH]:
        kn=nz_(np.array(t,float)-e);up=nz_(np.array([.1,1,.25])-kn*(np.array([.1,1,.25])@kn));sd=np.cross(kn,up);d=v-(np.array(t,float)+kn*r*.05);x,y,h=d@sd,d@kn,d@up
        q=((np.abs(x)/(r*.60))**3.2+(np.abs(y)/(r*.92))**3.2);m=np.maximum(m,np.where(h>r*.2,np.clip((1.18-q)/.36,0,1),0))
    return m.astype(np.float32)
if __name__=='__main__':
    M=pickle.load(open('model.pkl','rb'))
    for k,f in dict(shirt2=shirt2,sleeve=sleeve,upper=upper,fore=fore).items():M[k]=f();print(k,len(M[k][0]))
    pickle.dump(M,open('model.pkl','wb'))
