// astroox 3D: allgemeiner Planeten-Renderer (aus bg.c des Ringe-Videos erweitert)
// gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC planet.c -o planet.so -lm
#include <math.h>
#include <stdint.h>
typedef struct{float x,y,z;}V;
static inline V v(float a,float b,float c){V r={a,b,c};return r;}
static inline V add(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);} static inline V mul(V a,float s){return v(a.x*s,a.y*s,a.z*s);}
static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;} static inline V nrm(V a){return mul(a,1/sqrtf(dot(a,a)));}
static inline V cross(V a,V b){return v(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static inline float cl(float x,float a,float b){return x<a?a:x>b?b:x;} static inline float ss(float a,float b,float x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);}
static inline float smp(const uint8_t*t,int W,int H,int C,int c,float u,float w){ // bilinear
 u-=floorf(u); float x=u*W-.5f,y=cl(w*H-.5f,0,H-1.001f); int x0=(int)floorf(x),y0=(int)y; float fx=x-x0,fy=y-y0; x0=(x0+W)%W; int x1=(x0+1)%W;
 #define P(X,Y) t[((Y)*W+(X))*C+c]
 return ((P(x0,y0)*(1-fx)+P(x1,y0)*fx)*(1-fy)+(P(x0,y0+1)*(1-fx)+P(x1,y0+1)*fx)*fy)/255.f;}
static float R0=1.24f,R1=2.27f;
typedef struct{V cam,fwd,right,up,sun;float tanv,rot,crot,sweepc,sweep,ringa,stars,lights,fov_st,skymode,expo,atmr,atmg,atmb,atm,flat,emit,clouds,spec,r0,r1;}Pm;
static int RN; 
static float ring(const float*rp,const Pm*p,V q,float*c){float r=sqrtf(q.x*q.x+q.y*q.y); if(r<R0||r>R1||p->ringa<=0)return 0;
 float f=(r-R0)/(R1-R0)*(RN-1);int i=(int)f;if(i>RN-2)i=RN-2;f-=i; const float*a=rp+i*4; for(int k=0;k<3;k++)c[k]=a[k]*(1-f)+a[4+k]*f; float al=(a[3]*(1-f)+a[7]*f)*p->ringa;
 if(p->sweep<3.3f){float d=atan2f(q.y,q.x)-p->sweepc; d=fabsf(d-6.2831853f*roundf(d/6.2831853f)); al*=ss(p->sweep,p->sweep-.35f,d);} return al;}
void render(float*pf,const uint8_t*day,int dw,int dh,const uint8_t*cld,int cw,int ch,const uint8_t*wat,int ww,int wh,const uint8_t*top,int tw,int th,const uint8_t*ngt,const float*sky,int sw,int sh,const float*rp,int rn,int W,int H,uint8_t*out){
 Pm p=*(Pm*)pf; RN=rn; if(p.r1>p.r0){R0=p.r0;R1=p.r1;} if(p.flat<=0)p.flat=1; static const float ox[4]={.125,.625,.375,.875},oy[4]={.375,.125,.875,.625};
 #pragma omp parallel for schedule(dynamic,8)
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){float acc[3]={0,0,0};
  for(int s=0;s<4;s++){float px=(2*(x+ox[s])/W-1)*W/H*p.tanv,py=(1-2*(y+oy[s])/H)*p.tanv; V d;
   if(p.fov_st>0){float r=sqrtf(px*px+py*py)+1e-6f,th_=2*atanf(r/2);float k=sinf(th_)/r;d=add(mul(p.fwd,cosf(th_)),add(mul(p.right,px*k),mul(p.up,py*k)));}
   else d=nrm(add(p.fwd,add(mul(p.right,px),mul(p.up,py))));
   float col[3];
   // sky
   {float u=atan2f(d.y,d.x)/6.2831853f+.5f,w=acosf(cl(d.z,-1,1))/3.14159265f;u-=floorf(u);float X=u*sw,Y=cl(w*sh,0,sh-1.01f);int x0=(int)X%sw,y0=(int)Y,x1=(x0+1)%sw;float fx=X-(int)X,fy=Y-y0;
    for(int k=0;k<3;k++){col[k]=((sky[(y0*sw+x0)*3+k]*(1-fx)+sky[(y0*sw+x1)*3+k]*fx)*(1-fy)+(sky[((y0+1)*sw+x0)*3+k]*(1-fx)+sky[((y0+1)*sw+x1)*3+k]*fx)*fy)*p.stars;}}
   V cs=v(p.cam.x,p.cam.y,p.cam.z/p.flat),ds=v(d.x,d.y,d.z/p.flat);float aa=dot(ds,ds);float b=dot(cs,ds)/aa,c=(dot(cs,cs)-1)/aa,D=b*b-c; float ts=1e9f; int hit=0; if(D>0&&!(p.skymode>0)){float t=-b-sqrtf(D);if(t>0){ts=t;hit=1;}}
   float up=p.skymode>0?dot(d,nrm(p.cam)):0;
   if(p.skymode>0){ // dusk sky: fade stars, gradient
    V z=nrm(p.cam);float sd=dot(d,p.sun);float h=cl(up,0,1);float a=expf(-h*5.5f);float w=ss(-.6f,1.f,sd);
    float g[3]={.012f+.50f*a*(.25f+.95f*w),.030f+.24f*a*(.45f+.65f*w),.105f+.24f*a};float st=ss(.06f,.5f,h);for(int k=0;k<3;k++)col[k]=col[k]*st+g[k];}
   else {float tc=-b;if(!hit&&tc>0){V q=add(cs,mul(ds,tc));float r=sqrtf(dot(q,q));if(r<1.16f){float g=(expf(-(r-1)/.020f)*.85f+expf(-(r-1)/.006f)*.7f)*p.atm;float l=p.emit>0?1.f:ss(-.25f,.55f,dot(q,p.sun)/r);col[0]+=g*l*p.atmr;col[1]+=g*l*p.atmg;col[2]+=g*l*p.atmb;}}}
   if(hit){V q=add(p.cam,mul(d,ts));V n=nrm(v(q.x,q.y,q.z/(p.flat*p.flat)));V qs=nrm(v(q.x,q.y,q.z/p.flat));q=qs;float lat=acosf(cl(q.z,-1,1))/3.14159265f,lon=atan2f(q.y,q.x)/6.2831853f+.5f;float u=lon+p.rot,uc=lon+p.crot;
    float A[3];for(int k=0;k<3;k++){float t=smp(day,dw,dh,3,k,u,lat);A[k]=t*t*(.75f+.25f*t)*1.35f;} float wa=smp(wat,ww,wh,1,0,u,lat);
    float bm=p.clouds>0?1.6f:9.f;float e=1.f/tw,hx=smp(top,tw,th,1,0,u+e,lat)-smp(top,tw,th,1,0,u-e,lat),hy=smp(top,tw,th,1,0,u,lat+e*2)-smp(top,tw,th,1,0,u,lat-e*2);
    V E=nrm(v(-q.y,q.x,1e-5f)),S=cross(E,n);S=mul(S,-1);V nb=nrm(add(n,add(mul(E,-hx*bm),mul(S,hy*bm))));
    float cc=p.clouds>0?cl(smp(cld,cw,ch,1,0,uc,lat)*1.15f,0,1)*p.clouds:0;float csh=p.clouds>0?cl(smp(cld,cw,ch,1,0,uc+.0022f,lat-.001f),0,1)*p.clouds:0;
    float nl=dot(n,p.sun),nlb=dot(nb,p.sun);float sh_=1; if(p.sun.z*q.z<0){float t=-q.z/p.sun.z;V r=add(q,mul(p.sun,t));float cr[3];sh_=1-.93f*ring(rp,&p,r,cr);}
    float lit=ss(-.06f,.12f,nl);float dif=cl(nlb,0,1)*lit*sh_*(1-.35f*csh),dc=cl(nl,0,1)*lit*sh_; V hv=nrm(add(p.sun,mul(d,-1)));float spec=powf(cl(dot(n,hv),0,1),160)*wa*.45f*sh_*lit*p.spec;
    float amb=.012f;for(int k=0;k<3;k++){float su[3]={1.f,.95f,.88f};float g=A[k]*(dif*3.f*su[k]+amb)+spec*su[k];float cw_=.92f*(dc*2.6f*su[k]+amb);col[k]=g*(1-cc)+cw_*cc;}
    if(p.lights>0){float nn=ss(.05f,-.12f,nl)*p.lights*(1-cc*.7f);float L=smp(ngt,dw,dh,3,0,u,lat);L=cl(L-.10f,0,1);col[0]+=nn*L*2.2f;col[1]+=nn*L*1.5f;col[2]+=nn*L*.7f;}
    float fr=powf(1-cl(-dot(n,d),0,1),3.2f),l=ss(-.2f,.6f,nl)*(.35f+.65f*sh_)*p.atm;float ha=.10f*l;col[0]+=fr*l*p.atmr+ha*.12f*p.atmr*2;col[1]+=fr*l*p.atmg+ha*.32f*p.atmg;col[2]+=fr*l*p.atmb+ha*.65f*p.atmb;
    if(p.emit>0){float mu=cl(-dot(n,d),0,1);float ld=.35f+.65f*powf(mu,.55f);for(int k=0;k<3;k++)col[k]=A[k]*p.emit*ld;}}
   if(p.ringa>0&&fabsf(d.z)>1e-5f){float t=-p.cam.z/d.z;if(t>0&&t<ts&&!(p.skymode>0&&up<-.02f)){V q=add(p.cam,mul(d,t));float cr[3],a=ring(rp,&p,q,cr);if(a>0){
     float same=p.sun.z*p.cam.z>0?1.15f:.55f;float bb=dot(q,p.sun);float s_=1;if(bb<0){V e=add(q,mul(p.sun,-bb));s_=ss(.985f,1.02f,sqrtf(dot(e,e)));}
     float L=same*s_*.88f+.012f; if(p.skymode>0){float k=.9f*ss(-.01f,.10f,up);for(int k_=0;k_<3;k_++)col[k_]+=cr[k_]*a*L*k*.95f;}
     else for(int k=0;k<3;k++)col[k]=col[k]*(1-a)+cr[k]*L*a;}}}
   for(int k=0;k<3;k++){float q=col[k]*p.expo;q=(q*(2.51f*q+.03f))/(q*(2.43f*q+.59f)+.14f);acc[k]+=cl(q,0,1);}}
  for(int k=0;k<3;k++)out[(y*W+x)*3+2-k]=(uint8_t)cl(powf(acc[k]*.25f,1/2.2f)*255+.5f,0,255);}
}
