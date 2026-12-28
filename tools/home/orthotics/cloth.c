#include <math.h>
#include <stdlib.h>
typedef float F;
static inline F mn(F a,F b){return a<b?a:b;} static inline F mx(F a,F b){return a>b?a:b;}
/* small-step cloth. X now, P before, w inverse mass. Pairs with rest length and softness. Two moving contact planes per point. */
void step(int n,F*X,F*P,const F*w,int nc,const int*c,const F*L,const F*co,int sub,F dt,F g,F damp,
 const F*A0,const F*A1,const F*AN0,const F*AN1,const F*hA,const F*B0,const F*B1,const F*BN0,const F*BN1,const F*hB,F mu,
 const F*gy,int gw,int gh,F gx0,F gz0,F gs){
 F h=dt/sub,h2=h*h,lim=4.f;
 for(int s=0;s<sub;s++){F a=(F)(s+1)/sub,ia=1.f/sub;
  for(int i=0;i<n;i++){if(w[i]<=0)continue;F*x=X+3*i,*p=P+3*i;F v[3];F m=0;for(int k=0;k<3;k++){v[k]=(x[k]-p[k])*damp;m+=v[k]*v[k];}m=sqrtf(m);F q=m>lim?lim/m:1;for(int k=0;k<3;k++){p[k]=x[k];x[k]+=v[k]*q;}x[1]-=g*h2;}
  for(int j0=0;j0<nc;j0++){int j=(s&1)?nc-1-j0:j0;int ia_=c[2*j],ib=c[2*j+1];F wa=w[ia_],wb=w[ib],ws=wa+wb;if(ws<=0)continue;F*pa=X+3*ia_,*pb=X+3*ib;F d0=pb[0]-pa[0],d1=pb[1]-pa[1],d2=pb[2]-pa[2],l=sqrtf(d0*d0+d1*d1+d2*d2)+1e-9f,C=l-L[j];if(co[j]<0){/* cord: only pulls */if(C<0)continue;}F al=fabsf(co[j])/h2;F q=C/((ws+al)*l);d0*=q;d1*=q;d2*=q;pa[0]+=wa*d0;pa[1]+=wa*d1;pa[2]+=wa*d2;pb[0]-=wb*d0;pb[1]-=wb*d1;pb[2]-=wb*d2;}
  for(int i=0;i<n;i++){if(w[i]<=0)continue;F*x=X+3*i,*p=P+3*i;
   for(int t=0;t<2;t++){const F*Q0=t?B0:A0,*Q1=t?B1:A1,*N0=t?BN0:AN0,*N1=t?BN1:AN1;F hh=(t?hB:hA)[i];if(hh<=0)continue;F q[3],nn[3],dq[3],d=0,nl=0;for(int k=0;k<3;k++){F e=Q1[3*i+k]-Q0[3*i+k];q[k]=Q0[3*i+k]+e*a;dq[k]=e*ia;nn[k]=N0[3*i+k]*(1-a)+N1[3*i+k]*a;nl+=nn[k]*nn[k];}nl=1/sqrtf(nl+1e-9f);F r2=0;for(int k=0;k<3;k++){nn[k]*=nl;F e=x[k]-q[k];d+=e*nn[k];r2+=e*e;}
    if(r2-d*d>(t&&hh<3.1f?225.f:1600.f))continue;F pen=hh-d;if(pen<=0||pen>(t&&hh<3.1f?16.f:45.f))continue;pen=mn(pen,6.f);for(int k=0;k<3;k++)x[k]+=nn[k]*pen;
    F m[3],md=0,ml=0;for(int k=0;k<3;k++){m[k]=x[k]-p[k]-dq[k];md+=m[k]*nn[k];}for(int k=0;k<3;k++){m[k]-=md*nn[k];ml+=m[k]*m[k];}ml=sqrtf(ml)+1e-9f;F f=mn(1.f,(mu*pen+.012f)/ml);for(int k=0;k<3;k++)x[k]-=m[k]*f;}
   int u=(int)((x[0]-gx0)/gs+.5f),v=(int)((x[2]-gz0)/gs+.5f);if(u>=0&&v>=0&&u<gw&&v<gh){F y=gy[v*gw+u]+2.f;F pen=y-x[1];if(pen>0&&pen<40){x[1]=y;x[0]-=(x[0]-p[0])*.5f;x[2]-=(x[2]-p[2])*.5f;}}}
 }}
