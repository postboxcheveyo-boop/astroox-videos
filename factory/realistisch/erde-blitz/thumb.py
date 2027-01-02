import cv2,comp,numpy as np
from PIL import Image,ImageDraw
I=cv2.imread('fr/00017.jpg').astype('f4');s=cv2.GaussianBlur(np.maximum(0,I-165),(0,0),40);I=np.clip(I+s*.5,0,255);I[:520]*=np.linspace(.45,1,520)[:,None,None]
im=Image.fromarray(I.astype('u1')[...,::-1]);d=ImageDraw.Draw(im);y=250
for w,c in(('WER WAR',(255,255,255)),('DAS?',(255,196,40))):d.text((540,y),w,font=comp.f(comp.FX,182),fill=c,anchor='ma',stroke_width=14,stroke_fill=(5,8,18));y+=190
im.save('erde-blitz.png')
