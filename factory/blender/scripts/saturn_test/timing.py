import wave,numpy as np,json
a=np.frombuffer(wave.open('oxi.wav').readframes(10**9),np.int16)/32768
OS=6.15; dur=len(a)/48000; N=254; m=np.zeros(N)
for f in range(N):
    i=int((f/24-OS)*48000)
    if 0<=i<len(a): m[f]=np.sqrt(np.mean(a[max(0,i-900):i+1100]**2))
m=np.clip(m/np.percentile(m[m>0],88),0,1)**.8
json.dump(dict(oxi_start=OS,oxi_end=OS+dur,riesig=OS+1.741/1.1,swim=5.04,mouth=[float(x) for x in m]),open('timing.json','w')); print(dur,np.round(m[146:236:4],2))
