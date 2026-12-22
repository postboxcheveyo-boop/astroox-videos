// schnelle Bild-Helfer fuer stage3d.py:  gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC fx.c -o fx.so -lm
#include <math.h>
#include <stdint.h>
#include <string.h>
static inline float cl(float x,float a,float b){return x<a?a:x>b?b:x;}
// Sprite (premultiplizierte BGRA) affin auf BGR-Bild; M = Ziel->Quelle (2x3); a = Deckkraft; tint = Farbe (0..2) ; add>0 = Licht addieren
void blit(uint8_t*dst,int W,int H,const uint8_t*s,int sw,int sh,const float*M,int x0,int y0,int x1,int y1,float a,const float*tint,float add){
 if(x0<0)x0=0;if(y0<0)y0=0;if(x1>W)x1=W;if(y1>H)y1=H;
 #pragma omp parallel for schedule(static) if((x1-x0)*(y1-y0)>40000)
 for(int y=y0;y<y1;y++){uint8_t*d=dst+(y*W+x0)*3;
  for(int x=x0;x<x1;x++,d+=3){float u=M[0]*x+M[1]*y+M[2],v=M[3]*x+M[4]*y+M[5];
   if(u<-1||v<-1||u>=sw||v>=sh)continue; int ix=(int)floorf(u),iy=(int)floorf(v);float fx=u-ix,fy=v-iy;float c[4]={0,0,0,0};
   for(int j=0;j<2;j++)for(int i=0;i<2;i++){int X=ix+i,Y=iy+j;if(X<0||Y<0||X>=sw||Y>=sh)continue;float w=(i?fx:1-fx)*(j?fy:1-fy);const uint8_t*p=s+(Y*sw+X)*4;for(int k=0;k<4;k++)c[k]+=w*p[k];}
   if(c[3]<.5f&&add<=0)continue; float ia=1-c[3]/255.f*a*(add>0?0:1);
   for(int k=0;k<3;k++)d[k]=(uint8_t)cl(d[k]*ia+c[k]*a*tint[k]+.5f,0,255);}}
}
// Hintergrund: Verlauf + 2 Nebelschichten + Licht + Rauschen gegen Farbstufen. col: 5 Farben (oben,unten,nebel1,nebel2,licht) BGR 0..255
void backdrop(uint8_t*dst,int W,int H,const float*col,const float*n1,const float*n2,int nw,int nh,const float*off,const uint8_t*noise,int nz,int seed){
 const float*A=col,*B=col+3,*C=col+6,*D=col+9,*L=col+12;
 #pragma omp parallel for schedule(static)
 for(int y=0;y<H;y++){float g=(float)y/H;g=g*g*(3-2*g);uint8_t*d=dst+y*W*3;
  for(int x=0;x<W;x++){float v[2];for(int q=0;q<2;q++){const float*n=q?n2:n1;float u=(x+off[q*2])*.25f,w=(y+off[q*2+1])*.25f;int ix=(int)floorf(u),iy=(int)floorf(w);float fx=u-ix,fy=w-iy;ix=((ix%nw)+nw)%nw;iy=((iy%nh)+nh)%nh;int jx=(ix+1)%nw,jy=(iy+1)%nh;
    v[q]=(n[iy*nw+ix]*(1-fx)+n[iy*nw+jx]*fx)*(1-fy)+(n[jy*nw+ix]*(1-fx)+n[jy*nw+jx]*fx)*fy;}
   float dx=(x-off[4])/off[6],dy=(y-off[5])/off[6];float l=1/(1+3.2f*(dx*dx+dy*dy));l*=l;float vx=(x-W*.5f)/W,vy=(y-H*.5f)/H;float vig=1-.55f*(vx*vx+vy*vy)*1.4f;
   int nn=noise[((y+seed*37)%nz)*nz+((x+seed*91)%nz)]; for(int k=0;k<3;k++){float c=A[k]*(1-g)+B[k]*g+C[k]*v[0]+D[k]*v[1]+L[k]*l;d[x*3+k]=(uint8_t)cl(c*vig+(nn/255.f-.5f)*2.4f+.5f,0,255);}}}
}
// Bild aufhellen durch weichgezeichnete Lichter (bloom in Viertelgroesse, bilinear)
void addscaled(uint8_t*dst,int W,int H,const uint8_t*b,int bw,int bh,float a){
 #pragma omp parallel for schedule(static)
 for(int y=0;y<H;y++){float v=(y+.5f)*bh/H-.5f;int iy=(int)floorf(v);float fy=v-iy;int y0=iy<0?0:iy,y1=iy+1>=bh?bh-1:iy+1;
  for(int x=0;x<W;x++){float u=(x+.5f)*bw/W-.5f;int ix=(int)floorf(u);float fx=u-ix;int x0=ix<0?0:ix,x1=ix+1>=bw?bw-1:ix+1;
   for(int k=0;k<3;k++){float c=(b[(y0*bw+x0)*3+k]*(1-fx)+b[(y0*bw+x1)*3+k]*fx)*(1-fy)+(b[(y1*bw+x0)*3+k]*(1-fx)+b[(y1*bw+x1)*3+k]*fx)*fy;int q=dst[(y*W+x)*3+k];float r=c*a;dst[(y*W+x)*3+k]=(uint8_t)(255-(255-q)*(255-cl(r,0,255))/255.f+.5f);}}}
}
