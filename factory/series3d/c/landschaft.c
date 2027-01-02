// Kamerafluege im Raum: wolken() = echtes Wolkenmeer (Volumen, Licht mit Schatten), duenen() = Duenenland mit See (Hoehenfeld). Benutzt von landschaft.py
#include <math.h>
#include <string.h>
typedef unsigned char u8;
static inline float cl(float x){return x<0?0:x>1?1:x;}
static inline float ss(float a,float b,float x){x=cl((x-a)/(b-a));return x*x*(3-2*x);}
static inline float t3(const u8*T,int n,float x,float y,float z){ // n Zweierpotenz, Periode 1
  x=x*n;y=y*n;z=z*n;int i=(int)floorf(x),j=(int)floorf(y),k=(int)floorf(z);float a=x-i,b=y-j,c=z-k;int m=n-1;i&=m;j&=m;k&=m;int i1=(i+1)&m,j1=(j+1)&m,k1=(k+1)&m;
#define V(K,J,I) (float)T[((K)*n+(J))*n+(I)]
  float p=(V(k,j,i)*(1-a)+V(k,j,i1)*a)*(1-b)+(V(k,j1,i)*(1-a)+V(k,j1,i1)*a)*b,q=(V(k1,j,i)*(1-a)+V(k1,j,i1)*a)*(1-b)+(V(k1,j1,i)*(1-a)+V(k1,j1,i1)*a)*b;return (p*(1-c)+q*c)*(1/255.f);}
static inline float t2(const float*T,int n,float x,float y){x*=n;y*=n;int i=(int)floorf(x),j=(int)floorf(y);float a=x-i,b=y-j;int m=n-1;i&=m;j&=m;int i1=(i+1)&m,j1=(j+1)&m;return (T[j*n+i]*(1-a)+T[j*n+i1]*a)*(1-b)+(T[j1*n+i]*(1-a)+T[j1*n+i1]*a)*b;}
// c: 0-2 Kamera, 3-5 vorn, 6-8 rechts, 9-11 oben, 12 tan(fov/2) senkrecht, 13-15 Sonne, 16 Zeit, 17 Nebelweite, 18 Turmhoehe, 19 groesste Entfernung (nur was davor liegt, fuer Dinge mitten in den Wolken)
// f: Farben BGR (0..255): Licht, Schatten, Dunst; out BGRA
static inline float top(const float*H,int nh,float x,float y,float hh){return hh*t2(H,nh,x*.022f,y*.022f);}
static inline float dens(const u8*N,int n,float h,float x,float y,float z,float tm,int fein){
  float e=h-z; if(e<-.42f) return 0; if(e>1.5f) return 1;
  float w=t3(N,n,x*.16f,y*.16f,z*.20f+tm*.004f); float d=e*1.25f+(w-.55f)*1.25f; if(d<-.20f) return 0;
  if(fein&&d<1.3f) d+=(t3(N,n,x*.62f+.3f,y*.62f,z*.70f-tm*.008f)-.55f)*.42f; 
  return cl(d*2.2f);}
void wolken(u8*out,int W,int H,const float*c,const float*f,const u8*N,int n,const float*HT,int nh){
  float hh=c[18],zt=hh*1.0f+.45f; float s0=c[13],s1=c[14],s2=c[15];
  #pragma omp parallel for schedule(dynamic,4)
  for(int j=0;j<H;j++) for(int i=0;i<W;i++){
    float u=((i+.5f)/W*2-1)*c[12]*W/H,v=(1-(j+.5f)/H*2)*c[12]; float d0=c[3]+u*c[6]+v*c[9],d1=c[4]+u*c[7]+v*c[10],d2=c[5]+u*c[8]+v*c[11],L=1/sqrtf(d0*d0+d1*d1+d2*d2); d0*=L;d1*=L;d2*=L;
    float t=.05f; if(c[2]>zt){ if(d2>=-.0004f){out[4*(j*W+i)+3]=0;out[4*(j*W+i)]=out[4*(j*W+i)+1]=out[4*(j*W+i)+2]=0;continue;} t=(zt-c[2])/d2; }
    unsigned r=(i*73856093u)^(j*19349663u);r^=r>>13;r*=1274126177u;float jit=((r>>8)&1023)/1023.f; float tb=c[19]>0?c[19]:95; float T=1,A[3]={0,0,0}; float mu=d0*s0+d1*s1+d2*s2; float ph=.75f+.9f*powf(cl(mu),6);
    t+=jit*(.03f+.016f*t);
    for(int k=0;k<210&&T>.02f&&t<tb;k++){ float dt=.030f+.0125f*t; float x=c[0]+d0*t,y=c[1]+d1*t,z=c[2]+d2*t; if(d2>0&&z>zt) break;
      float h=top(HT,nh,x,y,hh); float e=h-z; if(e<-.45f){ float sk=(-e-.40f)*.8f; t+=dt>sk?dt:sk; continue; }
      float a=dens(N,n,h,x,y,z,c[16],t<22);
      if(a>.004f){ float o=0,sd=.10f; float q=sd; for(int l=0;l<4;l++){ float X=x+s0*q,Y=y+s1*q,Z=z+s2*q; o+=dens(N,n,top(HT,nh,X,Y,hh),X,Y,Z,c[16],0)*sd*1.7f; sd*=1.9f;q+=sd; }
        float li=expf(-o*2.0f)*.80f+expf(-o*.45f)*.28f; float am=.62f+.38f*cl(1-e*.75f); float fo=1-expf(-powf(t/c[17],1.5f)); float al=1-expf(-a*dt*7.5f); 
        for(int b=0;b<3;b++){ float co=f[3+b]*am+f[b]*li*ph; co=co*(1-fo)+f[6+b]*fo; A[b]+=T*al*co; } T*=1-al; }
      t+=dt; }
    float al=1-T; if(al>.97f) al=1; for(int b=0;b<3;b++){ float q=T<1?A[b]:0; out[4*(j*W+i)+b]=(u8)(q>255?255:q);} out[4*(j*W+i)+3]=(u8)(al*255+.5f);
  }}
// Duenen: HT Hoehen (Periode 1/.02), c wie oben, 18 = Seehoehe; f: Sonnenseite, Schattenseite, Dunst, See, Himmelsspiegel
void duenen(u8*out,int W,int H,const float*c,const float*f,const float*HT,int nh,const float*K,int nk){
  const float P=.028f; float lev=c[18];
  #pragma omp parallel for schedule(dynamic,4)
  for(int j=0;j<H;j++) for(int i=0;i<W;i++){ u8*o=out+4*(j*W+i);
    float u=((i+.5f)/W*2-1)*c[12]*W/H,v=(1-(j+.5f)/H*2)*c[12]; float d0=c[3]+u*c[6]+v*c[9],d1=c[4]+u*c[7]+v*c[10],d2=c[5]+u*c[8]+v*c[11],L=1/sqrtf(d0*d0+d1*d1+d2*d2); d0*=L;d1*=L;d2*=L;
    float t=.05f,pt=0,pe=1; int hit=0; 
    for(int k=0;k<260&&t<120;k++){ float x=c[0]+d0*t,y=c[1]+d1*t,z=c[2]+d2*t; float h=t2(HT,nh,x*P,y*P); if(h<lev)h=lev; float e=z-h; if(e<.0008f*t){ float q=pe/(pe-e+1e-6f); t=pt+(t-pt)*cl(q); hit=1; break; } if(d2>0&&z>2.2f) break; pt=t;pe=e; float s=e*.55f; float mi=.012f+.006f*t; t+=s>mi?s:mi; }
    if(!hit){o[0]=o[1]=o[2]=o[3]=0;continue;}
    float x=c[0]+d0*t,y=c[1]+d1*t; float h=t2(HT,nh,x*P,y*P); float fo=1-expf(-powf(t/c[17],1.35f)); float col[3];
    if(h<=lev+.0005f){ float w=sinf(x*9+c[16]*1.3f+2*sinf(y*3.1f))*sinf(y*14-c[16]*1.7f)*.5f+.5f; float fr=powf(1-cl(-d2),5); float sp=powf(cl(d0*c[13]+d1*c[14]-d2*c[15]+.04f*w),60)*.9f; float ufer=ss(.05f,0,lev-h); for(int b=0;b<3;b++) col[b]=f[9+b]*(1-.75f*fr-.1f*w)+f[12+b]*(.75f*fr+.10f*w)+f[12+b]*sp+f[6+b]*.25f*ufer; }
    else { float e=.012f+.004f*t; float hx=t2(HT,nh,(x+e)*P,y*P)-t2(HT,nh,(x-e)*P,y*P),hy=t2(HT,nh,x*P,(y+e)*P)-t2(HT,nh,x*P,(y-e)*P); float kx=0,g=0; if(t<16){ float q=.25f,fd=1-t/16; kx=(t2(K,nk,(x+.006f)*q,y*q)-t2(K,nk,(x-.006f)*q,y*q))*fd; float ky=(t2(K,nk,x*q,(y+.006f)*q)-t2(K,nk,x*q,(y-.006f)*q))*fd; g=t2(K,nk,x*q,y*q)*fd; kx*=4.5f; hy+=ky*4.5f*(e/.012f)*.5f; hx+=kx*(e/.012f)*.5f; }
      float n0=-hx/(2*e),n1=-hy/(2*e),l=1/sqrtf(1+n0*n0+n1*n1); float df=cl((n0*c[13]+n1*c[14]+c[15])*l); float s=.18f+.95f*df; float nass=ss(.10f,.0f,h-lev); for(int b=0;b<3;b++){ col[b]=(f[3+b]*(1-cl(s))+f[b]*s)*(1-.45f*nass)*(1+.35f*g); } }
    for(int b=0;b<3;b++){ float q=col[b]*(1-fo)+f[6+b]*fo; o[b]=(u8)(q>255?255:q<0?0:q);} o[3]=255;
  }}
