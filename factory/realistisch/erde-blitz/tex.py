import numpy as np,cv2
from scipy.ndimage import map_coordinates,zoom
rng=np.random.default_rng(5)
G=rng.random((64,64,64)).astype(np.float32)
def n3(p):
    return map_coordinates(G,[p[...,0]%64,p[...,1]%64,p[...,2]%64],order=1,mode='grid-wrap')
def fbm(p,o=6,g=.52):
    s=0;a=1;t=0
    for k in range(o): s=s+a*n3(p*2**k+k*7.3); t+=a; a*=g
    return s/t
H,W=1024,2048
la=(.5-(np.arange(H)+.5)/H)*np.pi; lo=(np.arange(W)+.5)/W*2*np.pi; La,Lo=np.meshgrid(la,lo,indexing='ij')
S=np.stack([np.cos(La)*np.cos(Lo),np.sin(La),np.cos(La)*np.sin(Lo)],-1).astype(np.float32)
q=S*3+20; w=np.stack([fbm(q+5.2,4),fbm(q+1.3,4),fbm(q+9.1,4)],-1)-.5
q2=S*np.array([4.2,7.5,4.2])+30+w*7.5; w2=np.stack([fbm(q2*1.7,3),fbm(q2*1.7+4,3),fbm(q2*1.7+8,3)],-1)-.5
c=fbm(q2+w2*2.2,7,.56)
band=.05*np.cos(La*6)+.045*np.exp(-((np.abs(La)-.9)/.3)**2)+.05*np.exp(-(La/.13)**2)-.05*np.exp(-((np.abs(La)-.42)/.16)**2)
c=np.clip((c+band-.515)/.16,0,1)**1.15; d=fbm(S*60+w*20,4,.6); c=np.clip(c*(.62+.75*d),0,1)
cv2.imwrite('clouds.png',cv2.resize((c*255).astype(np.uint8),(4096,2048),interpolation=cv2.INTER_CUBIC))
# Magnetar: Kruste + Risse
g=fbm(S*9+w*2,6,.6); pts=rng.normal(size=(150,3)); pts/=np.linalg.norm(pts,axis=1)[:,None]
from scipy.spatial import cKDTree
SS=S+ (np.stack([fbm(S*14+3,4),fbm(S*14+6,4),fbm(S*14+9,4)],-1)-.5)*.16
dd,_=cKDTree(pts).query(SS.reshape(-1,3),k=2); e=(dd[:,1]-dd[:,0]).reshape(H,W)
cr=np.clip(1-e/.022,0,1)
cv2.imwrite('mag.png',np.dstack([np.zeros_like(g),cr*255,np.clip((g-.25)*2,0,1)*255]).astype(np.uint8))
n=fbm(S*12+40,6,.6); cv2.imwrite('noise.png',(np.clip((n-.2)/.6,0,1)*255).astype(np.uint8))
# Galaxie von oben
N=2048; y,x=np.mgrid[0:N,0:N]; x=(x-N/2)/(N/2); y=(y-N/2)/(N/2); r=np.hypot(x,y)+1e-5; th=np.arctan2(y,x)
p=np.stack([x*9+20,y*9+20,np.zeros_like(x)+3],-1).astype(np.float32); f=fbm(p,7,.58); f2=fbm(p*2.3+11,6,.6)
arm=.5+.5*np.cos(2*(th-3.3*np.log(r+.05))+ (f-.5)*3.0); arm2=.5+.5*np.cos(4*(th-3.3*np.log(r+.05))+1+(f2-.5)*3)
disk=np.exp(-r*2.7)*np.clip((1-r)/.25,0,1); core=np.exp(-(np.hypot(x*.75+y*.3,y*1.1-x*.2)/.13)**1.3)
dust=np.clip((f2-.47)*5,0,1)*np.clip(arm*1.3-.2,0,1)
I=disk*(.22+1.5*arm**2.2+.5*arm2**3)*(.35+1.3*f)*(1-.62*dust)
R=I*np.array([1.0]) + core*1.9; col=np.dstack([I*1.35+core*1.25,I*1.0+core*1.7,I*.88+core*2.1])
hii=np.zeros((N,N),np.float32); wt=(disk*arm**4*np.clip(f-.3,0,1)).ravel(); wt/=wt.sum(); ix=rng.choice(N*N,420,p=wt); hii.ravel()[ix]=rng.random(420)*60; hii=cv2.GaussianBlur(hii,(0,0),2.6)
st=np.zeros((N,N),np.float32); w3=(disk*(.3+arm)).ravel();w3/=w3.sum(); ix=rng.choice(N*N,60000,p=w3); st.ravel()[ix]=rng.random(60000)**4*2.2; st=cv2.GaussianBlur(st,(0,0),.7)*2
col=col*1.5+hii[...,None]*np.array([.55,.28,1.0])+st[...,None]
cv2.imwrite('galaxy.png',(np.clip(1-np.exp(-col*1.25),0,1)**.8*255).astype(np.uint8))
m=cv2.resize(cv2.imread('clouds.png',0),(1024,512)); cv2.imwrite('t1.jpg',m); cv2.imwrite('t2.jpg',cv2.resize(cv2.imread('galaxy.png'),(512,512)))
