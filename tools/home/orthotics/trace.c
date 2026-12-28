/* light: rays from every visible point to the room, the window and the things nearby */
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
#include <stdint.h>
typedef float F;
typedef struct{F d,n[3],r[3],t;int m;} Px;
static inline F mn(F a,F b){return a<b?a:b;} static inline F mx(F a,F b){return a>b?a:b;}
typedef struct{F lo[3];int a;F hi[3];int n;} Nd; /* n>0 leaf: first a, count n ; else children a,a+1 */
static Nd*N;static int nn;static int*ID;static F*V0,*E1,*E2;static uint8_t*MT;static int NT;static F*cen;
static void bounds(Nd*d,int a,int n){for(int k=0;k<3;k++){d->lo[k]=1e30f;d->hi[k]=-1e30f;}for(int i=a;i<a+n;i++){int t=ID[i];for(int k=0;k<3;k++){F p=V0[3*t+k],q=p+E1[3*t+k],r=p+E2[3*t+k];d->lo[k]=mn(d->lo[k],mn(p,mn(q,r)));d->hi[k]=mx(d->hi[k],mx(p,mx(q,r)));}}}
static F area(const F*l,const F*h){F x=h[0]-l[0],y=h[1]-l[1],z=h[2]-l[2];return x<0?0:x*y+y*z+z*x;}
#define B 12
static void split(int id){Nd*d=N+id;int a=d->a,n=d->n;if(n<=4)return;F cl[3]={1e30f,1e30f,1e30f},ch[3]={-1e30f,-1e30f,-1e30f};for(int i=a;i<a+n;i++)for(int k=0;k<3;k++){F c=cen[3*ID[i]+k];cl[k]=mn(cl[k],c);ch[k]=mx(ch[k],c);}
 F best=area(d->lo,d->hi)*n*1.f;int bk=-1,bb=0;for(int k=0;k<3;k++){F w=ch[k]-cl[k];if(w<1e-4f)continue;F s=B/w*.9999f;F l[B][3],h[B][3];int c[B]={0};for(int b=0;b<B;b++)for(int j=0;j<3;j++){l[b][j]=1e30f;h[b][j]=-1e30f;}
  for(int i=a;i<a+n;i++){int t=ID[i],b=(int)((cen[3*t+k]-cl[k])*s);c[b]++;for(int j=0;j<3;j++){F p=V0[3*t+j],q=p+E1[3*t+j],r=p+E2[3*t+j];l[b][j]=mn(l[b][j],mn(p,mn(q,r)));h[b][j]=mx(h[b][j],mx(p,mx(q,r)));}}
  F ra[B];int rc[B];F L[3]={1e30f,1e30f,1e30f},H[3]={-1e30f,-1e30f,-1e30f};int q=0;for(int b=B-1;b>0;b--){for(int j=0;j<3;j++){L[j]=mn(L[j],l[b][j]);H[j]=mx(H[j],h[b][j]);}q+=c[b];ra[b]=area(L,H);rc[b]=q;}
  for(int j=0;j<3;j++){L[j]=1e30f;H[j]=-1e30f;}q=0;for(int b=0;b<B-1;b++){for(int j=0;j<3;j++){L[j]=mn(L[j],l[b][j]);H[j]=mx(H[j],h[b][j]);}q+=c[b];if(!q||!rc[b+1])continue;F co=area(L,H)*q+ra[b+1]*rc[b+1];if(co<best||bk<0){best=co;bk=k;bb=b;}}}
 if(bk<0)return;F s=B/(ch[bk]-cl[bk])*.9999f;int i=a,j=a+n-1;while(i<=j){if((int)((cen[3*ID[i]+bk]-cl[bk])*s)<=bb)i++;else{int t=ID[i];ID[i]=ID[j];ID[j]=t;j--;}}int m=i-a;if(m==0||m==n)return;
 int c=nn;nn+=2;N[c].a=a;N[c].n=m;N[c+1].a=i;N[c+1].n=n-m;bounds(N+c,a,m);bounds(N+c+1,i,n-m);d->a=c;d->n=0;split(c);split(c+1);}
void build(int nt,const F*tv,const uint8_t*mt){NT=nt;free(N);free(ID);free(V0);free(E1);free(E2);free(MT);N=malloc(sizeof(Nd)*(2*nt+4));ID=malloc(4*nt);V0=malloc(12*nt);E1=malloc(12*nt);E2=malloc(12*nt);MT=malloc(nt);cen=malloc(12*nt);
 for(int i=0;i<nt;i++){ID[i]=i;MT[i]=mt[i];for(int k=0;k<3;k++){F a=tv[9*i+k],b=tv[9*i+3+k],c=tv[9*i+6+k];V0[3*i+k]=a;E1[3*i+k]=b-a;E2[3*i+k]=c-a;cen[3*i+k]=(a+b+c)/3;}}
 nn=1;N[0].a=0;N[0].n=nt;bounds(N,0,nt);split(0);free(cen);
 F*a=malloc(12*nt),*b=malloc(12*nt),*c=malloc(12*nt);uint8_t*m=malloc(nt);for(int i=0;i<nt;i++){int t=ID[i];memcpy(a+3*i,V0+3*t,12);memcpy(b+3*i,E1+3*t,12);memcpy(c+3*i,E2+3*t,12);m[i]=MT[t];}free(V0);free(E1);free(E2);free(MT);V0=a;E1=b;E2=c;MT=m;}
static int hit(const F*o,const F*d,F tm,int any,F*tb,int*ti){F id[3]={1/d[0],1/d[1],1/d[2]};int st[64],sp=0;st[sp++]=0;int fd=-1;F best=tm;
 while(sp){const Nd*q=N+st[--sp];if(q->n){for(int i=q->a;i<q->a+q->n;i++){const F*e1=E1+3*i,*e2=E2+3*i,*v=V0+3*i;F p0=d[1]*e2[2]-d[2]*e2[1],p1=d[2]*e2[0]-d[0]*e2[2],p2=d[0]*e2[1]-d[1]*e2[0],dt=e1[0]*p0+e1[1]*p1+e1[2]*p2;if(fabsf(dt)<1e-9f)continue;F iv=1/dt,s0=o[0]-v[0],s1=o[1]-v[1],s2=o[2]-v[2],u=(s0*p0+s1*p1+s2*p2)*iv;if(u<0||u>1)continue;F q0=s1*e1[2]-s2*e1[1],q1=s2*e1[0]-s0*e1[2],q2=s0*e1[1]-s1*e1[0],w=(d[0]*q0+d[1]*q1+d[2]*q2)*iv;if(w<0||u+w>1)continue;F t=(e2[0]*q0+e2[1]*q1+e2[2]*q2)*iv;if(t<.6f||t>=best)continue;
    if(t<14.f){F n0=e1[1]*e2[2]-e1[2]*e2[1],n1=e1[2]*e2[0]-e1[0]*e2[2],n2=e1[0]*e2[1]-e1[1]*e2[0];(void)n0;(void)n1;(void)n2;if(t<3.f)continue;}
    best=t;fd=i;if(any)return 1;}continue;}
  const Nd*c=N+q->a;F tn[2];for(int k=0;k<2;k++){F a=(c[k].lo[0]-o[0])*id[0],b=(c[k].hi[0]-o[0])*id[0],l=mn(a,b),h=mx(a,b);a=(c[k].lo[1]-o[1])*id[1];b=(c[k].hi[1]-o[1])*id[1];l=mx(l,mn(a,b));h=mn(h,mx(a,b));a=(c[k].lo[2]-o[2])*id[2];b=(c[k].hi[2]-o[2])*id[2];l=mx(l,mn(a,b));h=mn(h,mx(a,b));tn[k]=(h>=mx(l,0)&&l<best)?l:1e30f;}
  if(tn[0]<tn[1]){if(tn[1]<1e29f)st[sp++]=q->a+1;if(tn[0]<1e29f)st[sp++]=q->a;}else{if(tn[0]<1e29f)st[sp++]=q->a;if(tn[1]<1e29f)st[sp++]=q->a+1;}}
 *tb=best;*ti=fd;return fd>=0;}
/* the room: pale ceiling, a big window on the left, darker floor and back */
void envc(const F*d,F*c){F y=d[1],u=.5f+.5f*y;u=u*u*(3-2*u);F w=-.70f*d[0]+.34f*d[1]+.63f*d[2];w=expf(5.f*(w-1));F r=.80f*d[0]+.25f*d[1]+.55f*d[2];r=expf(6.f*(r-1));
 c[0]=.085f+.33f*u+1.45f*w+.16f*r;c[1]=.078f+.335f*u+1.40f*w+.15f*r;c[2]=.070f+.36f*u+1.34f*w+.13f*r;}
static const F ALB[16][3]={{.3,.3,.3},{.070,.080,.10},{.045,.085,.17},{.50,.28,.19},{.35,.20,.14},{.50,.28,.19},{.115,.092,.082},{.38,.39,.40},{0},{0},{.50,.48,.44},{.05,.15,.5}};
static inline uint32_t hs(uint32_t x){x^=x>>16;x*=0x7feb352du;x^=x>>15;x*=0x846ca68bu;x^=x>>16;return x;}
/* out per half-size pixel: rgb of soft light, key light visibility */
void gi(const Px*g,int W,int H,F SSv,F Z,F fo,F CX,F CY,F px,F py,const F*Lk,const F*Kc,F cone,int NR,int NS,F*out){int w=W/2,h=H/2;F*tmp=malloc(16l*w*h),*t2=malloc(16l*w*h),*P=malloc(12l*w*h);
 F a1[3]={0,1,0},s0[3],s1[3];s0[0]=a1[1]*Lk[2]-a1[2]*Lk[1];s0[1]=a1[2]*Lk[0]-a1[0]*Lk[2];s0[2]=a1[0]*Lk[1]-a1[1]*Lk[0];F l=1/sqrtf(s0[0]*s0[0]+s0[1]*s0[1]+s0[2]*s0[2]);for(int k=0;k<3;k++)s0[k]*=l;s1[0]=Lk[1]*s0[2]-Lk[2]*s0[1];s1[1]=Lk[2]*s0[0]-Lk[0]*s0[2];s1[2]=Lk[0]*s0[1]-Lk[1]*s0[0];
#pragma omp parallel for schedule(dynamic,4)
 for(int y=0;y<h;y++)for(int x=0;x<w;x++){long i=(long)y*w+x;const Px*p=g+(long)(2*y)*W+2*x;F*o=tmp+4*i;if(!p->m){o[0]=o[1]=o[2]=o[3]=0;continue;}F ps=fo/(fo-p->d);F*pp=P+3*i;pp[0]=CX+(((2*x+.5f)/SSv-px)/Z+px-CX)/ps;pp[1]=-(CY+(((2*y+.5f)/SSv-py)/Z+py-CY)/ps);pp[2]=p->d;
  F n[3]={p->n[0],p->n[1],p->n[2]},q=1/sqrtf(n[0]*n[0]+n[1]*n[1]+n[2]*n[2]+1e-12f);for(int k=0;k<3;k++)n[k]*=q;if(p->m==1&&n[2]<-.15f)for(int k=0;k<3;k++)n[k]=-n[k];
  F of=2.2f;F O[3]={pp[0]+n[0]*of,pp[1]+n[1]*of,pp[2]+n[2]*of};F t[3],b[3];if(fabsf(n[2])<.9f){t[0]=n[1];t[1]=-n[0];t[2]=0;}else{t[0]=0;t[1]=n[2];t[2]=-n[1];}q=1/sqrtf(t[0]*t[0]+t[1]*t[1]+t[2]*t[2]);for(int k=0;k<3;k++)t[k]*=q;b[0]=n[1]*t[2]-n[2]*t[1];b[1]=n[2]*t[0]-n[0]*t[2];b[2]=n[0]*t[1]-n[1]*t[0];
  uint32_t sd=hs((x&15)+16*(y&15)*1u+77);F u0=(sd&0xffff)/65536.f,v0=(sd>>16)/65536.f;F E[3]={0,0,0};
  for(int r=0;r<NR;r++){F a=(r+u0)/NR,c=v0+r*.61803399f;c-=floorf(c);F sr=sqrtf(a),cz=sqrtf(1-a),an=6.2831853f*c,ca=cosf(an)*sr,sa=sinf(an)*sr;F d[3];for(int k=0;k<3;k++)d[k]=t[k]*ca+b[k]*sa+n[k]*cz+1e-7f;F th;int ti;
   if(!hit(O,d,1600.f,0,&th,&ti)){F c3[3];envc(d,c3);for(int k=0;k<3;k++)E[k]+=c3[k];}
   else{const F*e1=E1+3*ti,*e2=E2+3*ti;F m[3]={e1[1]*e2[2]-e1[2]*e2[1],e1[2]*e2[0]-e1[0]*e2[2],e1[0]*e2[1]-e1[1]*e2[0]};q=1/sqrtf(m[0]*m[0]+m[1]*m[1]+m[2]*m[2]+1e-20f);F dt=m[0]*d[0]+m[1]*d[1]+m[2]*d[2];if(dt>0)q=-q;for(int k=0;k<3;k++)m[k]*=q;const F*al=ALB[MT[ti]];F nl=m[0]*Lk[0]+m[1]*Lk[1]+m[2]*Lk[2],ky=0;if(nl>0&&al[0]+al[2]>.08f){F Q[3];for(int k=0;k<3;k++)Q[k]=O[k]+d[k]*th+m[k]*3;F t3;int i3;ky=hit(Q,Lk,1600.f,1,&t3,&i3)?0:nl;}F c3[3];envc(m,c3);F ds=mn(1,th/60);for(int k=0;k<3;k++)E[k]+=al[k]*(ky*Kc[k]+c3[k]*.45f*(.35f+.65f*ds));}}
  F ndl=n[0]*Lk[0]+n[1]*Lk[1]+n[2]*Lk[2],vs=0;if(ndl>-.25f){for(int r=0;r<NS;r++){F a=(r+v0)/NS,c=u0+r*.61803399f;F sr=sqrtf(a)*cone,an=6.2831853f*c,ca=cosf(an)*sr,sa=sinf(an)*sr;F d[3];for(int k=0;k<3;k++)d[k]=Lk[k]+s0[k]*ca+s1[k]*sa+1e-7f;F th;int ti;vs+=!hit(O,d,1600.f,1,&th,&ti);}vs/=NS;}
  for(int k=0;k<3;k++)o[k]=E[k]/NR;o[3]=vs;}
 F*S=tmp,*D=t2;for(int it=0;it<4;it++){int st=1<<it;const F K[3]={.375f,.25f,.0625f};
#pragma omp parallel for schedule(dynamic,8)
  for(int y=0;y<h;y++)for(int x=0;x<w;x++){long i=(long)y*w+x;const Px*p=g+(long)(2*y)*W+2*x;F*o=D+4*i;if(!p->m){o[0]=o[1]=o[2]=o[3]=0;continue;}F a[4]={0,0,0,0},ka=0,kb=0;const F*pp=P+3*i;
   for(int v=-2;v<=2;v++)for(int u=-2;u<=2;u++){int X=x+u*st,Y=y+v*st;if(X<0||Y<0||X>=w||Y>=h)continue;const Px*q=g+(long)(2*Y)*W+2*X;if(!q->m)continue;long j=(long)Y*w+X;const F*qp=P+3*j,*c=S+4*j;F dn=p->n[0]*q->n[0]+p->n[1]*q->n[1]+p->n[2]*q->n[2];dn=mx(dn,0);dn=dn*dn;dn=dn*dn;dn*=dn;F pd=fabsf((qp[0]-pp[0])*p->n[0]+(qp[1]-pp[1])*p->n[1]+(qp[2]-pp[2])*p->n[2]);F wt=K[abs(u)]*K[abs(v)]*(dn+.002f)*expf(-pd/(1.6f+.8f*st));F dv=fabsf(c[3]-S[4*i+3]);F wv=wt*(it<2?1:expf(-dv*4));for(int k=0;k<3;k++)a[k]+=c[k]*wt;a[3]+=c[3]*wv;ka+=wt;kb+=wv;}
   for(int k=0;k<3;k++)o[k]=a[k]/ka;o[3]=a[3]/kb;}
  F*t=S;S=D;D=t;}
 memcpy(out,S,16l*w*h);free(tmp);free(t2);free(P);}
