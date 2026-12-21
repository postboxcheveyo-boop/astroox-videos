import wave,numpy as np,json
FPS=24;N=686
ST=dict(h1=.25,o1=8.0,h2=10.65,h3=16.25,o2=23.6)
def rd(f): return np.frombuffer(wave.open(f+'.wav').readframes(10**9),np.int16)/32768
m=np.zeros(N)
for k in ('o1','o2'):
    a=rd(k); s=ST[k]; mm=np.zeros(N)
    for f in range(N):
        i=int((f/FPS-s)*48000)
        if 0<=i<len(a): mm[f]=np.sqrt(np.mean(a[max(0,i-900):i+1100]**2))
    m+=np.clip(mm/np.percentile(mm[mm>.005],85),0,1)**.8
json.dump(dict(ST=ST,mouth=m.tolist(),N=N),open('timing.json','w'))
