import sys,json,re,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,'/home/claude/fx/series')
from lines import VIDEOS; from asr import transcribe
T='/home/claude/astroox-videos/factory/takes/erde-blitz/'; SR=44100
subprocess.run(['ffmpeg','-v','error','-y','-i',T+'helmut.mp3','-ac','1','-ar',str(SR),'/tmp/h.wav'],check=True)
x,_=sf.read('/tmp/h.wav'); h=441
e=np.array([np.sqrt(np.mean(x[i:i+h]**2)) for i in range(0,len(x)-h,h)]); s=e<e.max()*.03
seg=[];i=0
while i<len(s):
    if not s[i]:
        j=i
        while j<len(s) and not (s[j:j+16].all()): j+=1
        seg.append([i,j]); i=j
    else: i+=1
seg=[a for a in seg if a[1]-a[0]>5]
L=[l for l in VIDEOS['erde-blitz'] if len(l)<4]
let=lambda t:len(re.sub(r'[^a-zäöüß]','',t.lower()))
W=[(w,k) for k,l in enumerate(L) for w in l[1].split()]
tot=sum(let(w) for w,_ in W); dur=sum(b-a for a,b in seg)
# Wortgrenzen per DP: Segmentlaenge ~ Buchstabenzahl, Schnitt bevorzugt nach Satzzeichen
n,m=len(W),len(seg); C=np.cumsum([0]+[let(w) for w,_ in W]); r=dur/tot
D=np.full((m+1,n+1),1e9);P=np.zeros((m+1,n+1),int);D[0,0]=0
for k in range(m):
    d=seg[k][1]-seg[k][0]
    for a in range(n):
        if D[k,a]>1e8: continue
        for b in range(a+1,min(n,a+22)+1):
            q=(C[b]-C[a])*r; c=((d-q)/(6+.25*q))**2+(0 if W[b-1][0][-1] in ',.:?!' else 4)
            if D[k,a]+c<D[k+1,b]: D[k+1,b]=D[k,a]+c;P[k+1,b]=a
b=n;out=[]
for k in range(m,0,-1):
    a=P[k,b]; A,B=seg[k-1]; z=C[b]-C[a]; out.append((a,b,A,B)); b=a
words=[]
for a,b,A,B in out[::-1]:
    g=x[max(0,A*h-3000):B*h+4000]; print(round(A/100,2),round(B/100,2),' '.join(w for w,_ in W[a:b]),' || ',transcribe(g,SR))
    for i in range(a,b): words.append(dict(text=W[i][0],type='word',start=A/100+(C[i]-C[a])/(C[b]-C[a])*(B-A)/100,end=A/100+(C[i+1]-C[a])/(C[b]-C[a])*(B-A)/100))
json.dump(words,open(T+'helmut.words.json','w'),ensure_ascii=False)
