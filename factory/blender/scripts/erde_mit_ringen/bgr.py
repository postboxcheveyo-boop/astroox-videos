import os; os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
import ctypes,numpy as np,cv2,math
from PIL import Image; Image.MAX_IMAGE_PIXELS=None
D='/home/claude/dl/package/example/'; W,H=1080,1920
L=ctypes.CDLL('/home/claude/v2/bg.so')
def c(a): a=np.ascontiguousarray(a); return a
day=c(np.array(Image.open(D+'img/earth-blue-marble.jpg').convert('RGB'))); ngt=c(np.array(Image.open(D+'img/earth-night.jpg').convert('RGB')))
im=Image.open(D+'clouds/clouds.png').convert('RGBA'); a=np.array(im); cld=c(a[...,3] if a[...,3].min()<250 else a[...,0])
wat=c(np.array(Image.open(D+'img/earth-water.png').convert('L'))); top=c(np.array(Image.open(D+'img/earth-topology.png').convert('L')))
if not os.path.exists('sky.npy'):
    s=cv2.imread('/home/claude/sky.exr',cv2.IMREAD_UNCHANGED)[...,2::-1].astype(np.float32); np.save('sky.npy',s)
sky=np.load('sky.npy'); sky=c((sky*.30+np.clip(sky-.22,0,None)*1.1).astype(np.float32))
# ancient earth (Ordovizium): karge braune Kontinente, v. a. im Süden
def ancient():
    f='anc.npz'
    if os.path.exists(f): z=np.load(f); return z['d'],z['w'],z['t']
    rng=np.random.default_rng(12); h,w=1024,2048
    la=np.linspace(np.pi/2,-np.pi/2,h)[:,None]; lo=np.linspace(-np.pi,np.pi,w,endpoint=False)[None]
    P=np.stack([np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)*np.ones_like(lo)],-1)
    n=np.zeros((h,w))
    for o in range(9):
        fr=1.5*2**o; 
        for _ in range(7):
            k=rng.normal(size=3); k/=np.linalg.norm(k); warp=.35*n if o else 0
            n+=np.sin(P@k*fr*(2+rng.random())+rng.random()*6.28+warp*3)/2**(o*.95)/2.2
    e=n-.55*np.sin(la)-.62; land=np.clip(e*7,0,1); hh=np.clip(e,0,1.5)/1.5
    lc=np.array([118,86,58])*(1-hh[...,None])+np.array([168,140,106])*hh[...,None]; lc*=(.85+.25*(n[...,None]%1))
    dp=np.clip(-e*1.3,0,1)[...,None]; oc=np.array([22,66,96])*(1-dp)+np.array([9,26,62])*dp
    ice=np.clip((-np.sin(la)-.93)*25+n*.8,0,1)[...,None]
    d=oc*(1-land[...,None])+lc*land[...,None]; d=d*(1-ice)+240*ice
    d=np.clip(d,0,255).astype(np.uint8); wt=((1-land)*255).astype(np.uint8); t=(np.clip(hh*1.5,0,1)*255).astype(np.uint8); d=np.ascontiguousarray(d)
    np.savez(f,d=d,w=wt,t=t); return d,wt,t
# ring profile
N=1400; x=np.linspace(0,1,N); rng=np.random.default_rng(5); nz=np.zeros(N)
for o in range(4,10): nz+=np.interp(x,np.linspace(0,1,2**o),rng.normal(size=2**o))/(1+.55*(o-4))
nz=(nz-nz.min())/np.ptp(nz)
A=[(0,0),(.02,.2),(.24,.32),(.27,.85),(.64,.97),(.685,.95),(.692,.04),(.735,.04),(.742,.82),(.925,.74),(.93,.1),(.94,.7),(.985,.6),(1,0)]
al=np.interp(x,*zip(*A))*(.45+.55*np.clip((nz-.25)*2.2,0,1)); m=np.clip((nz-.3)*2.2,0,1)[:,None]
rc=np.array([.36,.27,.19])*(1-m)+np.array([.95,.84,.68])*m; rp=c(np.concatenate([rc,al[:,None]],1).astype(np.float32))
def nm(a): a=np.asarray(a,float); return a/np.linalg.norm(a)
def cam(pos,tgt,roll=0,up=(0,0,1)):
    f=nm(np.subtract(tgt,pos)); r=nm(np.cross(f,up)); u=np.cross(r,f); q=math.radians(roll); return f,r*math.cos(q)+u*math.sin(q),u*math.cos(q)-r*math.sin(q)
def sph(lon,lat,r=1): lon,lat=map(math.radians,(lon,lat)); return np.array([math.cos(lat)*math.cos(lon),math.cos(lat)*math.sin(lon),math.sin(lat)])*r
def render(pos,basis,sun,fov,rot=0,crot=0,sweepc=0,sweep=9,ringa=1,stars=.8,lights=1,st=0,skymode=0,expo=1,anc=False,w=W,h=H):
    pf=np.array([*pos,*basis[0],*basis[1],*basis[2],*nm(sun),math.tan(math.radians(fov/2)) if not st else 2*math.tan(math.radians(fov/4)),rot,crot,sweepc,sweep,ringa,stars,lights,st,skymode,expo],np.float32)
    d,wt,t=ancient() if anc else (day,wat,top); out=np.empty((h,w,3),np.uint8); g=lambda a:a.ctypes.data_as(ctypes.c_void_p)
    nt=ngt if not anc else np.zeros_like(d)
    L.render(g(pf),g(d),d.shape[1],d.shape[0],g(cld),cld.shape[1],cld.shape[0],g(wt),wt.shape[1],wt.shape[0],g(t),t.shape[1],t.shape[0],g(nt),g(sky),sky.shape[1],sky.shape[0],g(rp),N,w,h,g(out)); return out
def proj(P,pos,basis,fov,w=W,h=H):
    q=np.asarray(P)-pos; z=q@basis[0]; k=1/np.maximum(z,1e-4)/math.tan(math.radians(fov/2)); return (q@basis[1])*k*h/2+w/2,h/2-(q@basis[2])*k*h/2,z
