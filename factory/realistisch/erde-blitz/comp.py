import json,sys,os,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
from seite import t as TT
Z=json.load(open('zeit.json'));L=Z['lines'];W,H,FPS=1080,1920,30;N=round(Z['ende']*FPS)
FB='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf';FX='/usr/share/fonts/truetype/google-fonts/Poppins-ExtraBold.ttf'
FX=FX if os.path.exists(FX) else FB
f=lambda p,s:ImageFont.truetype(p,s)
def wt(i,k,e=0): return L[i]['w'][k][1+e]
E=lambda i:L[i]['b']+.12
TI=[(0,E(0),'NIEMAND MERKT ES','Strahlung sichtbar gemacht'),(L[1]['a'],TT['luft1'],'SATELLITEN GEBLENDET','Messung am Anschlag'),(TT['luft1'],E(1),'LUFT GESTÖRT','Ionosphäre'),
(L[3]['a'],E(3),'DEZEMBER 2004','27.12.2004'),(L[4]['a'],wt(4,4),'WAR ES DIE SONNE?',''),(wt(4,4)+.02,E(4),'NUR 5° DANEBEN','aus Sicht der Erde'),(L[5]['a'],wt(5,1)-.05,'NICHT DIE SONNE',''),(wt(5,1),E(5),'ZEHNTAUSENDE LICHTJAHRE','quer durch die Milchstrasse'),
(wt(6,2),wt(6,9),'0,2 SEKUNDEN',''),(wt(6,9)+.05,E(6),"= 100'000 JAHRE SONNE","Schätzungen: ca. 80'000 bis 250'000"),(L[8]['a'],E(8),'ECHO VOM MOND','Abstand verkürzt dargestellt'),
(L[9]['a'],wt(9,5)-.05,'DER TÄTER',''),(wt(9,5),E(9),'NUR 24 KM GROSS','Neutronenstern'),(L[10]['a'],wt(10,9)+.9,'MAGNETAR','stärkste Magnete im All'),(wt(10,9)+.95,E(10),"190'000 KM ENTFERNT",'halber Weg zum Mond'),
(L[11]['a'],E(11),'KRUSTE REISST','vermutlich'),(L[12]['a'],E(12),'UNSERE LUFT SCHÜTZT','Strahlung sichtbar gemacht'),(L[13]['a'],TT['ozon'],'10 LICHTJAHRE NAH?','Gedankenspiel'),(TT['ozon']+.05,E(13),'OZONSCHICHT ZERFRESSEN','Gedankenspiel, grosser Teil weg'),
(L[15]['a'],E(15),'KEINER SO NAH',''),(L[16]['a'],TT['naechst']-.05,'MAMMUTZEIT','Erde in der Eiszeit'),(TT['naechst'],E(16),'SCHON UNTERWEGS?',''),(L[17]['a'],Z['ende']-.55,'SATELLITEN WACHEN',''),(Z['ende']-.5,99,'NIEMAND MERKT ES','Strahlung sichtbar gemacht')]
from functools import lru_cache
@lru_cache(64)
def titel(t,s):
    im=Image.new('RGBA',(W,360));d=ImageDraw.Draw(im);w=t.split();z=[t]
    def br(x,q): return d.textlength(x,font=f(FX,q))
    if br(t,92)>930 and len(w)>1:
        k=min(range(1,len(w)),key=lambda k:max(br(' '.join(w[:k]),92),br(' '.join(w[k:]),92)));z=[' '.join(w[:k]),' '.join(w[k:])]
    q=104
    while max(br(x,q) for x in z)>930:q-=2
    y=10
    for x in z:
        d.text((W/2,y),x,font=f(FX,q),fill=(255,243,220),anchor='ma',stroke_width=7,stroke_fill=(5,8,18));y+=int(q*1.08)
    if s:
        g=f(FB,36);b=d.textlength(s,font=g);y+=22;d.rounded_rectangle((W/2-b/2-26,y,W/2+b/2+26,y+58),29,fill=(255,138,40));d.text((W/2,y+29),s,font=g,fill=(20,14,8),anchor='mm')
    return np.array(im)
def gruppen():
    G=[]
    for l in L:
        c=[]
        for w in l['w']:
            c.append(w)
            if len(c)>=4 or sum(len(x[0])+1 for x in c)>17 or w[0][-1] in '.?!:,': G.append((l,c));c=[]
        if c:G.append((l,c))
    o=[]
    for i,(l,c) in enumerate(G):
        a=c[0][1];nx=G[i+1][1][0][1] if i+1<len(G) else 99;o.append((a if i else 0,min(nx,c[-1][2]+.35),l['ox'],[x[0] for x in c],[x[1] for x in c]))
    return o
GR=gruppen()
@lru_cache(128)
def unter(g,k):
    _,_,ox,w,_=GR[g];im=Image.new('RGBA',(W,240));d=ImageDraw.Draw(im);q=88
    while d.textlength(' '.join(w),font=f(FB,q))>900 and q>72:q-=2
    F=f(FB,q);z=[list(range(len(w)))]
    if d.textlength(' '.join(w),font=F)>940:
        m=min(range(1,len(w)),key=lambda m:abs(len(' '.join(w[:m]))-len(' '.join(w[m:]))));z=[z[0][:m],z[0][m:]]
    y=120-(len(z)-1)*50
    for r in z:
        x=W/2-d.textlength(' '.join(w[i] for i in r),font=F)/2
        for i in r:
            d.text((x,y),w[i],font=F,fill=((90,235,225) if ox else (255,196,40)) if i==k else (255,255,255),anchor='lm',stroke_width=9,stroke_fill=(5,8,18));x+=d.textlength(w[i]+' ',font=F)
        y+=100
    return np.array(im)
def lay(I,A,y,x=0,a=1.):
    h,w=A.shape[:2];y0,x0=max(0,y),max(0,x);y1,x1=min(H,y+h),min(W,x+w)
    if y1<=y0 or x1<=x0:return
    S=A[y0-y:y1-y,x0-x:x1-x];al=S[...,3:4].astype(np.float32)/255*a;B=I[y0:y1,x0:x1];B[:]=B*(1-al)+S[...,2::-1].astype(np.float32)*al
_ox={}
def oxi(n):
    if n not in _ox:
        r=subprocess.run(['ffmpeg','-v','error','-c:v','libvpx-vp9','-i',n+'.webm','-f','rawvideo','-pix_fmt','rgba','-'],capture_output=True).stdout
        _ox[n]=np.frombuffer(r,np.uint8).reshape(-1,1280,720,4)
    return _ox[n]
import face,soundfile as sf
MU={}
for l in L:
    if l['ox']:
        x,sr=sf.read(l['file']);x=x.mean(1) if x.ndim>1 else x;e=np.array([np.sqrt((x[int(k/FPS*sr):int(k/FPS*sr)+int(.045*sr)]**2).mean()+1e-9) if int(k/FPS*sr)<len(x) else 0 for k in range(int(len(x)/sr*FPS)+1)]);e=np.clip(e/np.percentile(e,92),0,1)
        for k,v in enumerate(np.convolve(e,[.2,.6,.2],'same')):MU[round(l['a']*FPS)+k]=float(v)
GS={n:json.load(open(n+'.json'))['frames_data'] for n in('shock','talk','point_r')}
def mit_gesicht(n,j,i,ex):
    F=oxi(n)[j];b=np.ascontiguousarray(F[...,2::-1]);d=GS[n][str(j)];mo=MU.get(i,0)
    face.draw_face(b,d['grid'],ex if mo<.12 or ex=='wow' else 'talk',mo,face.blink_at(i/FPS,3),facing=d.get('facing',1.),glow=1.2)
    return np.dstack([b[...,::-1],F[...,3]])
OX=[(L[2]['a']-.05,TT.get('x',L[3]['a']-.1),'shock','talk',560,520),(L[7]['a']-.05,TT['mond'],'shock','talk',420,520),(L[14]['a']-.05,TT['nein2'],'point_r','talk',60,520)]
def bild(i):
    t=i/FPS;I=cv2.imread(f'fr/{i:05d}.jpg').astype(np.float32)
    s=cv2.resize(I,(W//4,H//4),interpolation=3);s=np.maximum(0,s-165)*1.5;b=cv2.GaussianBlur(s,(0,0),5)*.30+cv2.GaussianBlur(s,(0,0),16)*.24
    I=255-(255-I)*(1-np.clip(cv2.resize(b,(W,H)),0,255)/255*.7)
    g=np.ones((H,1,1),np.float32);y=np.arange(H);g[:,0,0]-=.34*np.clip(1-np.abs(y-300)/330,0,1)+.38*np.clip(1-np.abs(y-1385)/200,0,1);I*=g
    for a,e,n1,n2,x,y in OX:
        if a<=t<e:
            k=t-a;nn=n1 if k<.95 or n1!='shock' else n2;F=mit_gesicht(nn,int(k*24)%min(len(oxi(nn)),len(GS[nn])),i,'wow');p=1-(1-min(1,k/.28))**3;sc=.72;F=cv2.resize(F,None,fx=sc,fy=sc,interpolation=3);dx=int((1-p)*700*(1 if x>300 else -1));yy=int(y-150+10*np.sin(t*3))
            S=F.copy();S[...,:3]=(60,120,220);S=cv2.GaussianBlur(S,(0,0),14);lay(I,S,yy,x+dx,.5);lay(I,F,yy,x+dx)
    for a,e,q,z in TI:
        if a<=t<e:
            k=(t-a) if a>0 and a<Z['ende']-.6 else 9;p=min(1,k/.13);A=titel(q,z);v=.86+.14*p+.05*np.sin(min(1,k/.25)*np.pi)
            if abs(v-1)>.004:M=cv2.getRotationMatrix2D((W/2,110),0,v);A=cv2.warpAffine(A,M,(W,360))
            lay(I,A,235,0,p)
    for j,(a,e,ox,w,ts) in enumerate(GR):
        if a<=t<e:k=max([m for m in range(len(ts)) if ts[m]<=t+.02] or [0]);lay(I,unter(j,k),1265)
    return np.clip(I,0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='p':
        r=[cv2.resize(bild(round(float(x)*30)),(360,640),interpolation=3) for x in sys.argv[2].split(',')];r=[np.hstack(r[i:i+6]) for i in range(0,len(r),6)];m=max(q.shape[1] for q in r);cv2.imwrite(sys.argv[3],np.vstack([np.pad(q,((0,0),(0,m-q.shape[1]),(0,0))) for q in r]))
    else:
        a,b=int(sys.argv[1]),min(N,int(sys.argv[2]));p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-threads','1','-colorspace','bt709','-vf','scale=out_color_matrix=bt709',sys.argv[3]],stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(bild(i).tobytes())
        p.stdin.close();assert p.wait()==0
