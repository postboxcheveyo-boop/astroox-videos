import sys,os,time
from seite import S
a,n=int(sys.argv[1]),int(sys.argv[2]); os.makedirs('fr',exist_ok=True); N=round(69.6*30); s=S(); t0=time.time()
for i in range(a,N,n):
    p=f'fr/{i:05d}.jpg'
    if os.path.exists(p): continue
    b=s.bild((i+.0)/30); open(p+'.t','wb').write(b); os.replace(p+'.t',p)
print('fertig',time.time()-t0)
