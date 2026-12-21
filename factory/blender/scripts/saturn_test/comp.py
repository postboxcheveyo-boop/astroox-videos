import cv2,numpy as np,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920; F=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',84)
h=.5; o=6.15; q=lambda x:o+x/1.1
C=[(h,h+1.17,'Saturn ist im Schnitt',0),(h+1.17,h+2.6,'*leichter als Wasser*',0),(h+2.62,h+3.6,'Theoretisch',0),(h+3.6,h+4.5,'würde er also',0),(h+4.5,h+5.45,'*schwimmen!*',0),(q(0),q(1.33),'Dann brauche ich aber',1),(q(1.33),q(2.55),'eine *riesige*',1),(q(2.55),q(3.95),'*Badewanne!*',1)]
def cap(s,ox):
    im=Image.new('RGBA',(W,260)); d=ImageDraw.Draw(im); hi=False; parts=[]
    for p in s.split('*'): parts.append((p,hi)); hi=not hi
    x=(W-sum(d.textlength(p,F) for p,_ in parts))/2
    for p,k in parts:
        d.text((x,60),p,font=F,fill=((79,190,255) if ox else (255,138,61)) if k else (255,255,255),stroke_width=9,stroke_fill=(11,15,38)); x+=d.textlength(p,F)
    a=np.array(im).astype(np.float32); return a[...,2::-1],a[...,3:]/255
caps=[(a,b,*cap(s,ox)) for a,b,s,ox in C]
fr=range(254) if len(sys.argv)<2 else [int(x) for x in sys.argv[1].split(',')]
ff=None
if len(sys.argv)<2: ff=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 24 -i - -i mix.wav -af loudnorm=I=-15:TP=-1.5 -ar 48000 -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest astroox_Oxi_3D_Test.mp4'.split(),stdin=subprocess.PIPE)
for i in fr:
    b=cv2.GaussianBlur(cv2.imread(f'bg/{i:04d}.png'),(0,0),.9); c=cv2.imread(f'ch/{i:04d}.png',-1)
    if c.shape[2]!=4: raise SystemExit('alpha')
    b=cv2.resize(b,(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)
    al=c[...,3:].astype(np.float32)/255; pm=cv2.resize(c[...,:3]*al,(W,H),interpolation=cv2.INTER_CUBIC); al=cv2.resize(al,(W,H),interpolation=cv2.INTER_CUBIC)[...,None]
    im=pm+b*(1-al)
    g=cv2.GaussianBlur(cv2.resize(np.clip(im-185,0,None),(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),9); im+=.55*cv2.resize(g,(W,H))
    t=i/24
    for a,e,rgb,m in caps:
        if a<=t<e:
            s=1+.10*max(0,1-(t-a)/.14); M=cv2.getRotationMatrix2D((W/2,130),0,s); r2,m2=cv2.warpAffine(rgb,M,(W,260)),cv2.warpAffine(m,M,(W,260))[...,None]; y=250; im[y:y+260]=im[y:y+260]*(1-m2)+r2*m2
    im=np.clip(im,0,255).astype(np.uint8)
    if ff: ff.stdin.write(im.tobytes())
    else: cv2.imwrite(f'k{i:04d}.jpg',im)
if ff: ff.stdin.close(); ff.wait()
