#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <omp.h>
#define F float
static inline F mn(F a,F b){return a<b?a:b;} static inline F mx(F a,F b){return a>b?a:b;}
static inline F cl(F x){return x<0?0:x>1?1:x;} static inline F mixf(F a,F b,F t){return a+(b-a)*t;}
static inline F ss(F a,F b,F x){x=cl((x-a)/(b-a));return x*x*(3-2*x);}
static inline uint32_t hs(int x,int y,int z){uint32_t h=(uint32_t)x*374761393u+(uint32_t)y*668265263u+(uint32_t)z*2147483647u*3u+(uint32_t)z*1274126177u;h=(h^(h>>13))*1274126177u;return h^(h>>16);}
static inline F h1(int x,int y,int z){return (hs(x,y,z)&0xffffff)*(1.f/16777215.f);}
static F vn(F x,F y,F z){int X=(int)floorf(x),Y=(int)floorf(y),Z=(int)floorf(z);x-=X;y-=Y;z-=Z;x=x*x*(3-2*x);y=y*y*(3-2*y);z=z*z*(3-2*z);
 F a=mixf(mixf(h1(X,Y,Z),h1(X+1,Y,Z),x),mixf(h1(X,Y+1,Z),h1(X+1,Y+1,Z),x),y),b=mixf(mixf(h1(X,Y,Z+1),h1(X+1,Y,Z+1),x),mixf(h1(X,Y+1,Z+1),h1(X+1,Y+1,Z+1),x),y);return mixf(a,b,z)*2-1;}
static F fbm(F x,F y,F z,int o){F s=0,a=.5;for(int i=0;i<o;i++){s+=a*vn(x,y,z);x=x*2.03f+11.3f;y=y*2.03f+5.1f;z=z*2.03f+7.7f;a*=.5f;}return s;}
typedef struct{F d,n[3],r[3],t;int m;} Px; // depth, normal, rest, tint, material
void clearg(Px*g,long n){
#pragma omp parallel for
 for(long i=0;i<n;i++){g[i].d=-1e9f;g[i].m=0;}}
void raster(Px*g,int W,int H,const F*v,const F*nr,const F*rs,const F*tn,const int*t,long nt,int mat){
 int B=16;
#pragma omp parallel for schedule(dynamic)
 for(int b=0;b<B;b++){int y0=H*b/B,y1=H*(b+1)/B;
  for(long k=0;k<nt;k++){const F*a=v+3*t[3*k],*c=v+3*t[3*k+1],*e=v+3*t[3*k+2];
   F lo=mn(a[1],mn(c[1],e[1])),hi=mx(a[1],mx(c[1],e[1]));if(hi<y0||lo>=y1)continue;
   F ar=(c[0]-a[0])*(e[1]-a[1])-(e[0]-a[0])*(c[1]-a[1]);if(fabsf(ar)<1e-6f)continue;F ia=1/ar;
   int ya=(int)mx(y0,ceilf(lo-.5f)),yb=(int)mn(y1-1,floorf(hi-.5f)),xa=(int)mx(0,ceilf(mn(a[0],mn(c[0],e[0]))-.5f)),xb=(int)mn(W-1,floorf(mx(a[0],mx(c[0],e[0]))-.5f));
   for(int y=ya;y<=yb;y++){F py=y+.5f;for(int x=xa;x<=xb;x++){F px=x+.5f;
     F w1=((px-a[0])*(e[1]-a[1])-(e[0]-a[0])*(py-a[1]))*ia,w2=((c[0]-a[0])*(py-a[1])-(px-a[0])*(c[1]-a[1]))*ia,w0=1-w1-w2;if(w0<-1e-5f||w1<-1e-5f||w2<-1e-5f)continue;
     F z=w0*a[2]+w1*c[2]+w2*e[2];Px*p=g+(long)y*W+x;if(z<=p->d)continue;p->d=z;p->m=mat;
     if(nr){const F*n0=nr+3*t[3*k],*n1=nr+3*t[3*k+1],*n2=nr+3*t[3*k+2],*r0=rs+3*t[3*k],*r1=rs+3*t[3*k+1],*r2=rs+3*t[3*k+2];
      for(int i=0;i<3;i++){p->n[i]=w0*n0[i]+w1*n1[i]+w2*n2[i];p->r[i]=w0*r0[i]+w1*r1[i]+w2*r2[i];}
      p->t=tn?w0*tn[t[3*k]]+w1*tn[t[3*k+1]]+w2*tn[t[3*k+2]]:0;}
   }}}}}
void rasterz(F*g,int W,int H,const F*v,const int*t,long nt){
 int B=8;
#pragma omp parallel for schedule(dynamic)
 for(int b=0;b<B;b++){int y0=H*b/B,y1=H*(b+1)/B;
  for(long k=0;k<nt;k++){const F*a=v+3*t[3*k],*c=v+3*t[3*k+1],*e=v+3*t[3*k+2];
   F lo=mn(a[1],mn(c[1],e[1])),hi=mx(a[1],mx(c[1],e[1]));if(hi<y0||lo>=y1)continue;
   F ar=(c[0]-a[0])*(e[1]-a[1])-(e[0]-a[0])*(c[1]-a[1]);if(fabsf(ar)<1e-6f)continue;F ia=1/ar;
   int ya=(int)mx(y0,ceilf(lo-.5f)),yb=(int)mn(y1-1,floorf(hi-.5f)),xa=(int)mx(0,ceilf(mn(a[0],mn(c[0],e[0]))-.5f)),xb=(int)mn(W-1,floorf(mx(a[0],mx(c[0],e[0]))-.5f));
   for(int y=ya;y<=yb;y++){F py=y+.5f;for(int x=xa;x<=xb;x++){F px=x+.5f;
     F w1=((px-a[0])*(e[1]-a[1])-(e[0]-a[0])*(py-a[1]))*ia,w2=((c[0]-a[0])*(py-a[1])-(px-a[0])*(c[1]-a[1]))*ia,w0=1-w1-w2;if(w0<-1e-4f||w1<-1e-4f||w2<-1e-4f)continue;
     F z=w0*a[2]+w1*c[2]+w2*e[2];if(z>g[(long)y*W+x])g[(long)y*W+x]=z;}}}}}
/* occlusion + soft shadow at half size. g is W x H; out w=W/2,h=H/2, 2 channels. u = scene units per full-size pixel */
void occl(const Px*g,int W,int H,F u,const F*sm,int SW,int SH,const F*Lm,F softn,F aoR,F*out){
 int w=W/2,h=H/2;F*tmp=malloc(sizeof(F)*2*w*h);
#pragma omp parallel for schedule(dynamic,8)
 for(int y=0;y<h;y++)for(int x=0;x<w;x++){const Px*p=g+(long)(2*y)*W+2*x;F*o=tmp+2*((long)y*w+x);if(!p->m){o[0]=o[1]=1;continue;}
  F nl=1/sqrtf(p->n[0]*p->n[0]+p->n[1]*p->n[1]+p->n[2]*p->n[2]+1e-12f),nx=p->n[0]*nl,ny=p->n[1]*nl,nz=p->n[2]*nl;
  F rot=((x&3)+4*(y&3))*(6.2831853f/16)*7.f;F s=0,ws=0;int N=30;
  for(int i=0;i<N;i++){F f=(i+.5f)/N,r=aoR*f*f*.97f+3*u+aoR*.03f*f,an=i*2.399963f+rot;F dx=cosf(an)*r,dy=sinf(an)*r;int X=2*x+(int)lrintf(dx/u),Y=2*y-(int)lrintf(dy/u);if(X<0||Y<0||X>=W||Y>=H)continue;const Px*q=g+(long)Y*W+X;ws+=1;if(!q->m)continue;
   F dz=q->d-p->d,D=sqrtf(dx*dx+dy*dy+dz*dz)+1e-4f,c=(nx*dx+ny*dy+nz*dz)/D-.06f;if(c>0)s+=c/(1+(D/(aoR*.6f))*(D/(aoR*.6f)))*(dz>r*4?mx(0,1-(dz-r*4)/(r*4)):1);}
  o[0]=cl(1-1.9f*s/mx(ws,1));
  F sh=1;if(sm){F vx=(2*x+.5f)*u,vy=-(2*y+.5f)*u,vz=p->d;vx+=nx*2.5f;vy+=ny*2.5f;vz+=nz*2.5f;
   F lx=Lm[0]*vx+Lm[1]*vy+Lm[2]*vz+Lm[3],ly=Lm[4]*vx+Lm[5]*vy+Lm[6]*vz+Lm[7],lz=Lm[8]*vx+Lm[9]*vy+Lm[10]*vz+Lm[11],sc=Lm[12];
   F bs=0,bn=0;for(int i=0;i<16;i++){F r=sqrtf((i+.5f)/16)*softn*70*sc,an=i*2.399963f+rot;int X=(int)(lx+cosf(an)*r),Y=(int)(ly+sinf(an)*r);if(X<0||Y<0||X>=SW||Y>=SH)continue;F d=sm[(long)Y*SW+X]-lz;if(d>2.5f+r/sc*.3f){bs+=d;bn+=1;}}
   if(bn>0){F pen=mx(2.f,mn(90,bs/bn*softn));F a=0;int M=28;for(int i=0;i<M;i++){F r=sqrtf((i+.5f)/M)*pen*sc,an=i*2.399963f+rot;int X=(int)(lx+cosf(an)*r),Y=(int)(ly+sinf(an)*r);if(X<0||Y<0||X>=SW||Y>=SH){a+=1;continue;}a+=1-ss(1.5f+r/sc*.25f,4.5f+r/sc*.5f,sm[(long)Y*SW+X]-lz);}sh=a/M;}}
  o[1]=sh;}
 F*t2=malloc(sizeof(F)*2*w*h);
 for(int ps=0;ps<2;ps++){const F*S=ps?t2:tmp;F*D=ps?out:t2;
#pragma omp parallel for schedule(dynamic,8)
 for(int y=0;y<h;y++)for(int x=0;x<w;x++){const Px*p=g+(long)(2*y)*W+2*x;F*o=D+2*((long)y*w+x);if(!p->m){o[0]=o[1]=1;continue;}F a=0,b=0,k=0;
  for(int i=-4;i<=4;i++){int X=ps?x:x+i,Y=ps?y+i:y;if(X<0||Y<0||X>=w||Y>=h)continue;const Px*q=g+(long)(2*Y)*W+2*X;if(!q->m)continue;F dd=fabsf(q->d-p->d),nd=p->n[0]*q->n[0]+p->n[1]*q->n[1]+p->n[2]*q->n[2];F wt=expf(-dd/(8*u*(1+abs(i))))*mx(nd,.02f)*(1-.12f*abs(i));const F*c=S+2*((long)Y*w+X);a+=c[0]*wt;b+=c[1]*wt;k+=wt;}
  if(k>0){o[0]=a/k;o[1]=b/k;}else{const F*c=S+2*((long)y*w+x);o[0]=c[0];o[1]=c[1];}}}
 free(tmp);free(t2);}
static F segd(F x,F y,F ax,F ay,F bx,F by,F*t){F dx=bx-ax,dy=by-ay,h=cl(((x-ax)*dx+(y-ay)*dy)/(dx*dx+dy*dy));F ex=x-ax-h*dx,ey=y-ay-h*dy;if(t)*t=h*sqrtf(dx*dx+dy*dy);return sqrtf(ex*ex+ey*ey);}
static void lin(F r,F g,F b,F*c){c[0]=powf(r/255,2.2f);c[1]=powf(g/255,2.2f);c[2]=powf(b/255,2.2f);}
static void mix3(F*c,F r,F g,F b,F t){F q[3];lin(r,g,b,q);for(int i=0;i<3;i++)c[i]=mixf(c[i],q[i],cl(t));}
#define NH 19
static const F HL[NH][2]={{-60,-140},{-42,-90},{-24,-76},{-14,-48},{6,-34},{30,-27},{62,-25},{72,-6},{56,12},{28,22},{14,28},{12,38},{34,44},{62,56},{88,70},{108,92},{120,118},{142,136},{158,150}};
static F hairin(F u,F v){F d=1e9f;for(int i=0;i<NH-1;i++)d=mn(d,segd(u,v,HL[i][0],HL[i][1],HL[i+1][0],HL[i+1][1],0));
 int in=0;F X[NH+3],Y[NH+3];for(int i=0;i<NH;i++){X[i]=HL[i][0];Y[i]=HL[i][1];}X[NH]=260;Y[NH]=190;X[NH+1]=260;Y[NH+1]=-200;X[NH+2]=-60;Y[NH+2]=-200;
 for(int i=0,j=NH+2;i<NH+3;j=i++)if(((Y[i]>v)!=(Y[j]>v))&&(u<(X[j]-X[i])*(v-Y[i])/(Y[j]-Y[i])+X[i]))in=!in;return in?d:-d;}
static F stitch(F d,F t,F w){return (1-ss(w*.5f,w,d))*(ss(-.2f,.25f,sinf(t*.62f)));}
static F rdg(F n,F e){return powf(cl(1.12f-sqrtf(n*n+.0225f)),e);}
static F fold(F a,F b,F z,F*cav){F w=fbm(a*.007f,b*.007f,z*.007f,2),w2=fbm(a*.009f+9,b*.009f,z*.009f,2);
 F n1=vn((b*.80f-a*.46f+z*.30f)/44+w*1.1f,(a*.87f+b*.5f)/420,z/520),n2=vn((a*.97f+b*.20f)/33+w2*1.2f,(b*.9f+z*.4f)/330+5,z/520+2),n3=vn((b*.45f+a*.80f-z*.2f)/78+w*1.0f,(b-a)/460+11,z/520);
 F m1=ss(-.45f,.35f,vn(a*.005f+3,b*.006f,z*.004f))*(.30f+.70f*ss(360,610,a)),m2=ss(180,50,a)*.9f+.20f*ss(0,.6f,vn(a*.007f,b*.005f+7,z*.004f));
 F h=6.5f*rdg(n1,2.6f)*m1+4.6f*rdg(n2,2.6f)*m2+4.2f*rdg(n3,2.0f);*cav=cl(h/9);return h;}
/* colour, bump height, roughness, specular strength, sheen */
static void mat(const Px*p,F*c,F*bh,F*ro,F*sp,F*skin,F*hair){F a=p->r[0],b=p->r[1],z=p->r[2],h=0;*ro=.7f;*sp=.03f;*skin=0;*hair=0;
 switch(p->m){
 case 1:{F st=vn(a*.045f,b*.55f,z*.55f)*.6f+vn(a*.12f,b*1.1f,z*1.1f)*.5f,wv=vn(a*1.1f,b*1.1f,z*1.1f);lin(70,76,86,c);F cv;F fh=fold(a,b,z,&cv);F kn=vn(a*1.9f,b*1.9f,z*1.9f);F k=(1+.07f*st+.10f*wv+.12f*kn+.06f*fbm(a*.012f,b*.012f,z*.012f,3))*(.80f+.32f*cv);for(int i=0;i<3;i++)c[i]*=k;h=fh+.10f*st+.22f*wv+.16f*kn;
   F col=752-.36f*b-a;if(col<13&&a>600){F e=ss(13,11.5f,col);for(int i=0;i<3;i++)c[i]*=1-.16f*e;h+=e*1.5f+.35f*e*sinf((b+z*1.3f)*1.6f);h-=1.6f*(1-ss(0,1.4f,fabsf(col-13.6f)));}
   if(z>222&&a<505&&(b-20)*(b-20)+(z-277)*(z-277)<66*66){F e=a-470-.10f*(z-276)*-1;h-=1.3f*(1-ss(0,1.5f,fabsf(a-482+.10f*(z-276))));}
   F hem=a-20;if(hem<20){h-=1.1f*(1-ss(0,1.3f,fabsf(hem-15)));}
   *ro=.85f;*sp=.02f;break;}
 case 2:{F tw=sinf((a*.9f+(b+z)*1.25f)*1.15f),wt=vn(a*.42f,b*1.5f,z*1.5f),w2=vn(a*1.6f,b*.55f,z*.55f);lin(52,72,102,c);F fade=ss(.0f,.9f,fbm(a*.006f+3,b*.01f,z*.01f,3)+.35f);F k=.82f+.30f*fade+.30f*wt+.20f*w2+.05f*tw;for(int i=0;i<3;i++)c[i]*=mx(k,.15f);mix3(c,150,168,190,.20f*ss(.35f,1.f,wt+.4f*w2));h=.35f*tw+.55f*wt+.3f*w2;
   F t=0,az=fabsf(z);
   F os=fabsf(b-(6+a*.01f));if(az>90){F g=1-ss(1.f,3.5f,os);h-=2.2f*g;for(int i=0;i<3;i++)c[i]*=1-.45f*g;F q=stitch(fabsf(os-7),a,1.7f)*(b>6);mix3(c,196,160,104,q*.85f);h+=q;}
   if(a>10){F e=1-ss(0,2,fabsf(a-10));h-=1.6f*e;for(int i=0;i<3;i++)c[i]*=1-.35f*e;}
   F q=stitch(fabsf(a-5),b*.8f+z*.8f,1.7f);mix3(c,196,160,104,q*.8f);
   if(b<-15){ /* back pocket */ const F P[6][2]={{-22,48},{-22,168},{-118,162},{-140,108},{-118,54},{-22,48}};F d=1e9f,tt=0;for(int i=0;i<5;i++){F u2;F e=segd(a,az,P[i][0],P[i][1],P[i+1][0],P[i+1][1],&u2);if(e<d){d=e;tt=u2+i*37;}}
     F ed=1-ss(.6f,2.6f,d);h-=1.8f*ed;for(int i=0;i<3;i++)c[i]*=1-.35f*ed;int in=a<-22&&a>-118-22*(1-fabsf(az-108)/54)&&az>50&&az<166;if(in){h+=1.4f;F s1=stitch(fabsf(d-6),tt,1.7f);mix3(c,196,160,104,s1*.85f);}
     F cs=1-ss(1.f,3.2f,az);h-=2*cs;for(int i=0;i<3;i++)c[i]*=1-.4f*cs;}
   if(b>10&&az>80){F u2;F e=segd(a,b,6,78,-66,8,&u2);F g=1-ss(.8f,3,e);h-=1.8f*g;for(int i=0;i<3;i++)c[i]*=1-.4f*g;F s1=stitch(fabsf(e-6),u2,1.7f);mix3(c,196,160,104,s1*.8f);}
   *ro=.8f;*sp=.025f;break;}
 case 3:case 4:case 5:{F f=fbm(a*.03f,b*.03f,z*.03f,4),pr=vn(a*.75f,b*.75f,z*.75f);lin(183,126,99,c);F f2=vn(a*.16f,b*.16f,z*.16f),po=vn(a*1.45f,b*1.45f,z*1.45f);c[0]*=1+.13f*f+.03f*f2;c[1]*=1+.25f*f+.06f*f2;c[2]*=1+.28f*f+.06f*f2;for(int i=0;i<3;i++)c[i]*=1+.045f*po+.03f*pr;h=.05f*pr+.085f*po+.12f*vn(a*.3f,b*.3f,z*.3f);*ro=.50f+.08f*f2;*sp=.036f;*skin=1;
   if(p->m==5){mix3(c,206,128,104,.38f);*ro=.5f;}
   if(p->m==3&&a<400){if(p->t>.02f){F nl=ss(.35f,.75f,p->t),eg=ss(.05f,.4f,p->t)*(1-nl);mix3(c,214,158,140,.75f*nl);mix3(c,150,92,74,.35f*eg);*ro=mixf(*ro,.30f,nl);*sp=mixf(*sp,.05f,nl);h=h*(1-nl)-.5f*eg;*skin=1-.45f*nl;}F kn=vn(a*.08f,b*.08f,z*.08f);mix3(c,196,130,104,.22f+.2f*kn);}
   if(p->m==4){F az=fabsf(z);
    F nose=expf(-((a-12)*(a-12)/300+(b-190)*(b-190)/420+z*z/420));mix3(c,205,122,98,.45f*nose);
    F ck=expf(-((a-14)*(a-14)/900+(b-120)*(b-120)/900+(az-66)*(az-66)/700));mix3(c,212,132,106,.42f*ck);
    /* beard shadow */ F bd=ss(6,-26,a+.10f*(b-60)-(-10*ss(100,140,b)))*ss(8,46,b+.3f*(-a))*(1-expf(-((a+28)*(a+28)/150+(b-164)*(b-164)/260+z*z/700)));bd*=.75f+.5f*vn(a*.06f,b*.06f,z*.06f);F dt=ss(.15f,.75f,vn(a*1.25f,b*1.25f,z*1.25f));bd*=1-.8f*ss(110,40,b)*ss(-40,-78,a);mix3(c,112,88,80,bd*(.20f+.36f*dt));
    /* lips */ {const F U[4][2]={{-19.5f,158},{-21,154},{-24.5f,146},{-28.5f,136}},Lw[4][2]={{-36.5f,156},{-36,152},{-33,144},{-29,135}},Mt[4][2]={{-28.2f,170},{-27.6f,160},{-28.4f,149},{-30.5f,136}};
     const F ru[4]={6.6f,6.4f,4.9f,1.f},rl[4]={7.9f,7.6f,5.6f,1.f};F lp=0,tt;for(int q=0;q<3;q++){F d=segd(a,b,U[q][0],U[q][1],U[q+1][0],U[q+1][1],&tt),L=hypotf(U[q+1][0]-U[q][0],U[q+1][1]-U[q][1]),r=mixf(ru[q],ru[q+1],tt/L);lp=mx(lp,1-ss(r-1.8f,r+.9f,d));d=segd(a,b,Lw[q][0],Lw[q][1],Lw[q+1][0],Lw[q+1][1],&tt);L=hypotf(Lw[q+1][0]-Lw[q][0],Lw[q+1][1]-Lw[q][1]);r=mixf(rl[q],rl[q+1],tt/L);lp=mx(lp,1-ss(r-1.8f,r+.9f,d));}
     lp*=az<44&&b>128;F ln=vn(a*.16f,z*.85f,3)*.5f+vn(a*.3f,z*1.6f,5)*.35f;mix3(c,168+10*ln,98+8*ln,86+8*ln,.50f*lp);if(lp>.3f){*ro=.38f;h+=.55f*ln*lp;}
     F md=1e9f;for(int q=0;q<3;q++)md=mn(md,segd(a,b,Mt[q][0],Mt[q][1],Mt[q+1][0],Mt[q+1][1],0));F ml=(1-ss(.5f,2.3f,md))*(az<42);mix3(c,84,38,34,.72f*ml);}
    /* closed lids: lash line */ if(b>106&&b<152&&az>8&&az<80&&a>34&&a<84){F q=(az-33)/19,ly=48.5f+2.2f*q*q,fd=ss(106,115,b)*ss(9,14,az);F e=1-ss(.7f,2.2f,fabsf(a-ly));mix3(c,46,29,25,.90f*e*fd);mix3(c,176,112,92,.30f*(1-ss(2,7,fabsf(a-ly)))*fd);F cr=1-ss(.6f,3.f,fabsf(a-(ly+18.5f-.018f*(az-33)*(az-33))));mix3(c,142,88,70,.30f*cr*fd);F ub=expf(-(a-ly+12)*(a-ly+12)/40);mix3(c,158,104,92,.22f*ub*fd);}
    /* brow */ F bz=(az-34)/27;F by=88+5*(1-bz*bz)-3*bz;F be=ss(1.02f,.80f,fabsf(bz))*ss(7.5f-2.5f*bz,4.f-1.5f*bz,fabsf(a-by));be*=.80f+.20f*vn((a-.4f*az)*.85f,az*.22f+a*.3f,1.5f);if(b>95)mix3(c,70,50,42,.60f*be);
    F hd=hairin(a,b);if(hd>-7){ /* strands sweep back from the forehead, round the crown */
      F cu=182,cv=-34,du=a-cu,dv=b-cv,R=sqrtf(du*du+dv*dv+.5f*z*z)+1,th=atan2f(dv,du)+R*.0022f;
      F s1=vn(th*58,R*.030f,z*.06f),s2=vn(th*130,R*.05f+4,z*.11f),s3=vn(z*.42f+th*20,R*.022f,8);
      F mk=ss(-5.5f,5.5f,hd+5.5f*s2+3.5f*s1);F q[3];lin(30,24,22,q);F k=.70f+.25f*(s1*.5f+s2*.5f)+.15f*s3;for(int i=0;i<3;i++)c[i]=mixf(c[i],q[i]*mx(k,.12f),mk);h=mixf(h,(s1*1.5f+s2*1.1f+s3*1.2f)*.35f,mk);*skin=1-mk;*hair=mk;*ro=mixf(*ro,.42f,mk);*sp=mixf(*sp,.05f,mk);}}
   break;}
 case 6:{F f=fbm(a*.05f,b*.05f,z*.05f,3);F l=fabsf(vn(a*.30f,b*.30f,z*.30f))+.5f*fabsf(vn(a*.7f,b*.7f,z*.7f));lin(92,82,77,c);for(int i=0;i<3;i++)c[i]*=1+.10f*f+.06f*l;h=.20f*ss(0,.4f,l);*ro=.44f;*sp=.045f;
   break;}
 case 7:{F n=vn(a*.9f,b*.9f,z*.9f),n2=vn(a*.06f,b*.06f,z*.06f);lin(158,160,163,c);for(int i=0;i<3;i++)c[i]*=1+.05f*n+.05f*n2;if(p->t>.5f){F bs=p->t-1;F w=1-ss(bs-1.f,bs+1.f,b);lin(62,108,196,c);for(int i=0;i<3;i++)c[i]*=1+.07f*n+.05f*n2;mix3(c,232,234,236,w);h=.22f*n-1.2f*(1-ss(0,1.6f,fabsf(b-bs)));*ro=.55f;*sp=.04f;break;}h=.22f*n;*ro=.55f;*sp=.04f;break;}
 case 8:case 12:{F f=fbm(a*.07f,b*.07f,z*.07f,4),n=vn(a*.45f,b*.45f,z*.45f);lin(222,208,180,c);for(int i=0;i<3;i++)c[i]*=1+.22f*f+.07f*n;c[2]*=1+.12f*f;h=.45f*f+.10f*n;*ro=.40f;*sp=.05f;break;}
 case 9:{lin(98,176,220,c);F f=vn(a*.2f,b*.2f,z*.2f);for(int i=0;i<3;i++)c[i]*=1+.08f*f;*ro=.35f;*sp=.05f;break;}
 case 13:{F f=vn(a*.12f,b*.12f,z*.12f),q=1.15f;F s1=sinf((a+b*1.05f)*q),s2=sinf((a-b*1.05f)*q);F ln=ss(.72f,1.f,s1)+.75f*ss(.78f,1.f,s2);F fine=vn(a*2.2f,b*.5f,z);lin(168,196,204,c);for(int i=0;i<3;i++)c[i]*=1+.10f*f+.06f*fine;mix3(c,238,240,234,.55f*mn(ln,1.f));h=.35f*ln+.08f*fine;*ro=.33f;*sp=.05f;break;}
 case 10:{F n=vn(a*1.6f,b*1.6f,z*1.6f);lin(214,209,200,c);for(int i=0;i<3;i++)c[i]*=1+.035f*n;F rx=ss(110,185,fabsf(a-1510));h=.05f*n+rx*7.f*fbm(a*.006f,b*.035f,z*.035f,2)+2.2f*fbm(a*.010f+5,b*.012f,z*.010f,2);*ro=.85f;break;}
 default:lin(128,128,128,c);}
 *bh=h;}
/* out: E (diffuse light) 3, A (albedo) 3, S (specular) 3, skin 1 ; tone0/1 tint for bones */
void shade(const Px*g,int W,int H,F u,const F*oc,const F*Ld,const F*Lc,const F*amb,const F*tint,F tk,const F*GI,F*E,F*A,F*S,F*K){
 F*hb=malloc(sizeof(F)*(long)W*H);F*rb=malloc(sizeof(F)*4*(long)W*H);int w=W/2,h=H/2;
#pragma omp parallel for schedule(dynamic,16)
 for(long i=0;i<(long)W*H;i++){if(!g[i].m){hb[i]=0;K[i]=0;for(int k=0;k<3;k++)E[3*i+k]=A[3*i+k]=S[3*i+k]=0;continue;}mat(g+i,A+3*i,hb+i,rb+4*i,rb+4*i+1,K+i,rb+4*i+2);}
#pragma omp parallel for schedule(dynamic,16)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){long i=(long)y*W+x;const Px*p=g+i;if(!p->m)continue;
  F n[3]={p->n[0],p->n[1],p->n[2]};F l=1/sqrtf(n[0]*n[0]+n[1]*n[1]+n[2]*n[2]+1e-12f);n[0]*=l;n[1]*=l;n[2]*=l;if(p->m==1&&n[2]<-.15f){n[0]=-n[0];n[1]=-n[1];n[2]=-n[2];}F gn[3]={n[0],n[1],n[2]};if(n[2]<.02f){n[2]=.02f;}
  #define HH(X,Y) ((X)<0||(Y)<0||(X)>=W||(Y)>=H||g[(long)(Y)*W+(X)].m!=p->m||fabsf(g[(long)(Y)*W+(X)].d-p->d)>14*u?hb[i]:hb[(long)(Y)*W+(X)])
  F gx=(HH(x+1,y)-HH(x-1,y))/(2*u),gy=-(HH(x,y+1)-HH(x,y-1))/(2*u);F att=mx(n[2],.25f);gx*=att;gy*=att;F gl=sqrtf(gx*gx+gy*gy);if(gl>1.3f){gx*=1.3f/gl;gy*=1.3f/gl;}
  F gd=gx*n[0]+gy*n[1];n[0]-=gx-n[0]*gd;n[1]-=gy-n[1]*gd;n[2]+=n[2]*gd;l=1/sqrtf(n[0]*n[0]+n[1]*n[1]+n[2]*n[2]);n[0]*=l;n[1]*=l;n[2]*=l;
  /* join half-size occlusion */ F ao=1,sh=1;{F bw=0,sa=0,sb=0;for(int j=0;j<2;j++)for(int k=0;k<2;k++){int X=(x+k)/2,Y=(y+j)/2;if(X>=w)X=w-1;if(Y>=h)Y=h-1;const Px*q=g+(long)(2*Y)*W+2*X;if(!q->m)continue;F wt=1/(.2f+fabsf(q->d-p->d)/u);sa+=wt*oc[2*((long)Y*w+X)];sb+=wt*oc[2*((long)Y*w+X)+1];bw+=wt;}if(bw>0){ao=sa/bw;sh=sb/bw;}}
  F gi4[4]={0,0,0,0};if(GI){F bw=0;for(int j=0;j<2;j++)for(int k=0;k<2;k++){int X=(x+k)/2,Y=(y+j)/2;if(X>=w)X=w-1;if(Y>=h)Y=h-1;const Px*q=g+(long)(2*Y)*W+2*X;if(!q->m)continue;F nd=mx(.02f,p->n[0]*q->n[0]+p->n[1]*q->n[1]+p->n[2]*q->n[2]);F wt=nd*nd/(.2f+fabsf(q->d-p->d)/u);const F*c=GI+4*((long)Y*w+X);for(int r=0;r<4;r++)gi4[r]+=wt*c[r];bw+=wt;}if(bw>0)for(int r=0;r<4;r++)gi4[r]/=bw;}
  F ro=rb[4*i],sp=rb[4*i+1],hr=rb[4*i+2],sk=K[i];F V[3]={0,0,1};
  F e[3]={0,0,0},s[3]={0,0,0};
  if(GI){const F*L=Ld,*C=Lc;F dy=n[1]-gn[1],dw=-.70f*(n[0]-gn[0])+.34f*dy+.63f*(n[2]-gn[2]);F md=mx(.25f,1+.55f*dy+.75f*dw);F lm=(gi4[0]+gi4[1]+gi4[2])/3;for(int k=0;k<3;k++)e[k]=gi4[k]*md;
   F nd=n[0]*L[0]+n[1]*L[1]+n[2]*L[2],wr=sk*.10f+(p->m==1||p->m==2?.05f:0),df=mx(0,(nd+wr)/(1+wr));F hx=L[0],hy=L[1],hz=L[2]+1,hl=1/sqrtf(hx*hx+hy*hy+hz*hz),nh=mx(0,(n[0]*hx+n[1]*hy+n[2]*hz)*hl),vh=mx(0,hz*hl),a2=ro*ro;a2*=a2;a2=mx(a2,.004f);F d=nh*nh*(a2-1)+1,D=a2/(3.1416f*d*d),Fr=sp+(1-sp)*powf(1-vh,5),nv=mx(n[2],.05f),k2=(ro+1)*(ro+1)/8,G=1/((mx(nd,0)*(1-k2)+k2)*(nv*(1-k2)+k2)),spc=D*Fr*G*.25f*mx(nd,0)*(1-.55f*hr);
   F R[3]={2*n[2]*n[0],2*n[2]*n[1],2*n[2]*n[2]-1};F yy=.5f+.5f*R[1];yy=yy*yy*(3-2*yy);F ww=-.70f*R[0]+.34f*R[1]+.63f*R[2],kk=mixf(16,3,ro);ww=expf(kk*(ww-1));F fr=sp+(mx(1-ro,sp)-sp)*powf(1-mx(n[2],0),5);F occ=cl(lm/.55f);F sh2=(p->m==1||p->m==2)?.035f*powf(1-mx(n[2],0),2.5f):0;
   for(int k=0;k<3;k++){F en=(k==0?.085f:k==1?.078f:.07f)+.35f*yy+(k==0?1.9f:k==1?1.85f:1.75f)*ww;e[k]+=C[k]*df*gi4[3];s[k]+=C[k]*spc*gi4[3]+en*(fr*(1-.5f*hr)+sh2)*occ;}
   goto done;}
  F up=.5f+.5f*n[1];F ao2=ao*ao;for(int k=0;k<3;k++){F am=mixf(amb[3+k],amb[k],up);e[k]+=am*mixf(ao2,ao,.35f)*(1+.25f*sk*(k==0)*(1-ao));}
  for(int q=0;q<3;q++){const F*L=Ld+3*q,*C=Lc+3*q;F nd=n[0]*L[0]+n[1]*L[1]+n[2]*L[2];F s0=q==0?sh:mixf(ao,1,.3f);F wr=sk*.12f+(p->m==1||p->m==2?.08f:0);F df=mx(0,(nd+wr)/(1+wr));
   F hx=L[0]+V[0],hy=L[1]+V[1],hz=L[2]+V[2],hl=1/sqrtf(hx*hx+hy*hy+hz*hz);F nh=mx(0,(n[0]*hx+n[1]*hy+n[2]*hz)*hl),vh=mx(0,hz*hl),a2=ro*ro;a2*=a2;F d=nh*nh*(a2-1)+1;F D=a2/(3.1416f*d*d),Fr=sp+(1-sp)*powf(1-vh,5),nv=mx(n[2],.05f),k2=(ro+1)*(ro+1)/8,G=1/((mx(nd,0)*(1-k2)+k2)*(nv*(1-k2)+k2));F spc=D*Fr*G*.25f*mx(nd,0)*(1-.55f*hr);
   for(int k=0;k<3;k++){e[k]+=C[k]*df*s0;s[k]+=C[k]*spc*s0*mixf(ao,1,.4f);}}
  /* edge light for cloth and skin */ F fr=powf(1-mx(n[2],0),3.2f)*ao*(.35f+.65f*up);F fs=(p->m==1?.055f:p->m==2?.05f:sk>.5f?.10f:hr>.5f?.03f:.05f);for(int k=0;k<3;k++)s[k]+=fr*fs*amb[k]*1.6f;
  done:;
  if((p->m==8||p->m==9||p->m==13)&&tint&&p->t>.001f){F lum=.35f+.95f*cl(A[3*i+1]*1.3f);F b=p->t*tk;for(int k=0;k<3;k++){F wt=p->m==9?.30f:0;A[3*i+k]=mixf(A[3*i+k],mixf(tint[k]*.80f,1,wt*.55f)*lum,b);s[k]+=tint[k]*.03f*b;}}
  for(int k=0;k<3;k++){E[3*i+k]=e[k];S[3*i+k]=s[k];}}
 free(hb);free(rb);}

/* real hair: thin curved strands, drawn far to near. P: n*k points (x px, y px, depth) */
void strands(const Px*g,int W,int H,F u,const F*P,const F*col,const F*wd,const int*ord,long n,int k,const F*oc,const F*Ld,const F*Lc,const F*amb,F bias,F*img,F*al){
 int w=W/2,h=H/2;for(long q=0;q<n;q++){long s=ord[q];const F*p=P+(long)s*k*3,*c0=col+3*s;
  for(int j=0;j<k-1;j++){const F*a=p+3*j,*b=a+3;F dx=b[0]-a[0],dy=b[1]-a[1],dz=(b[2]-a[2])/u,L=sqrtf(dx*dx+dy*dy);F tl=1/sqrtf(dx*dx+dy*dy+dz*dz+1e-9f),T[3]={dx*tl,-dy*tl,dz*tl};
   F D=0,S1=0,S2=0,cd[3],cs[3];int X0=(int)a[0],Y0=(int)a[1];F ao=1,sh=1;if(X0>=0&&Y0>=0&&X0<W&&Y0<H&&g[(long)Y0*W+X0].m){const F*o=oc+2*((long)mn(Y0/2,h-1)*w+(long)mn(X0/2,w-1));ao=o[0];sh=o[1];}
   F t=(F)j/(k-1),occ=mixf(.38f,1.f,t)*mixf(ao,1,.35f);for(int i=0;i<3;i++){cd[i]=(amb[i]*.8f+amb[3+i]*.2f)*occ;cs[i]=0;}
   for(int m=0;m<3;m++){const F*l=Ld+3*m;F tl2=T[0]*l[0]+T[1]*l[1]+T[2]*l[2],sn=sqrtf(mx(0,1-tl2*tl2));F hx=l[0],hy=l[1],hz=l[2]+1,hl=1/sqrtf(hx*hx+hy*hy+hz*hz),th=(T[0]*hx+T[1]*hy+T[2]*hz)*hl;F sp=sqrtf(mx(0,1-th*th));F e1=powf(sp,90),e2=powf(sqrtf(mx(0,1-(th+.12f)*(th+.12f))),22);F s0=(m==0?mixf(sh,1,.12f):1)*occ;for(int i=0;i<3;i++){cd[i]+=Lc[3*m+i]*sn*.55f*s0;cs[i]+=Lc[3*m+i]*s0*(.030f*e1+(.010f+c0[i]*.9f)*.5f*e2);}}
   F C[3];for(int i=0;i<3;i++)C[i]=c0[i]*cd[i]+cs[i];
   int N=(int)(L*1.6f)+1;F ww=wd[s]*mixf(1,.35f,t*t);for(int i=0;i<N;i++){F f=(i+.5f)/N,X=a[0]+dx*f-.5f,Y=a[1]+dy*f-.5f,Z=a[2]+(b[2]-a[2])*f;int xi=(int)floorf(X),yi=(int)floorf(Y);X-=xi;Y-=yi;
     for(int v=0;v<2;v++)for(int z=0;z<2;z++){int x=xi+z,y=yi+v;if(x<0||y<0||x>=W||y>=H)continue;long id=(long)y*W+x;if(g[id].m&&g[id].d>Z+bias)continue;F A=ww*(z?X:1-X)*(v?Y:1-Y)*(L/N)*1.25f;if(A>1)A=1;for(int r=0;r<3;r++)img[3*id+r]+=(C[r]-img[3*id+r])*A;al[id]+=(1-al[id])*A;}}}}}
