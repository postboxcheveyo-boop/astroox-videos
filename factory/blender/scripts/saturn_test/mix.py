import numpy as np, wave
SR=48000; N=int(SR*254/24); t=np.arange(N)/SR; rng=np.random.default_rng(3)
def rd(f): return np.frombuffer(wave.open(f).readframes(10**9),np.int16)/32768
def bp(x,lo,hi):
    F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(F*np.exp(-(f/hi)**4)*(1-np.exp(-(f/lo)**4)),len(x))
v=np.zeros(N)
for f,s,g in (('helmut.wav',.5,1),('oxi.wav',6.15,1)):
    a=rd(f); a=a/np.sqrt(np.mean(a[np.abs(a)>.02]**2))*.13*g; i=int(s*SR); a=a[:N-i]; v[i:i+len(a)]+=a
env=lambda c,a,d:np.where(t<c,np.exp(-((t-c)/a)**2),np.exp(-((t-c)/d)**2))
bed=np.zeros((2,N))
for k,fr in enumerate((55,82.4,110,164.8,220,277.2,329.6)):
    for c in (0,1): bed[c]+=np.sin(2*np.pi*fr*(1+(c-.5)*.003)*t+k)*(.6+.4*np.sin(2*np.pi*(.07+.03*k)*t+k+c))/(1+k*.8)
bed*=.022
for i,(s,fr) in enumerate(((1.6,1318),(1.75,1760),(2.0,1976),(7.75,1318),(7.87,1661),(8.0,1976),(8.15,2637))):
    e=np.where(t>s,np.exp(-(t-s)*5),0)*np.minimum(1,np.maximum(0,(t-s)*300)); bed[i%2]+=.028*e*np.sin(2*np.pi*fr*t); bed[1-i%2]+=.014*e*np.sin(2*np.pi*fr*t)
nz=rng.standard_normal(N)
wh=bp(nz,250,1800)*env(.45,.25,.45)*.10+bp(nz,60,260)*env(.5,.3,.7)*.25
sw=sum(bp(nz,500,2600)*env(c,.07,.13)*.05 for c in (5.1,5.5,5.9))
pan=np.clip(t/1.2,0,1); mix=np.stack([bed[0]+wh*(1-pan*.5)+sw+v,bed[1]+wh*(.5+pan*.5)+sw+v])
mix*=np.minimum(1,t/.05)*np.minimum(1,(t[-1]-t)/.5); mix=np.tanh(mix*1.5)/1.5
w=wave.open('mix.wav','w'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix.T*32767).clip(-32767,32767).astype(np.int16).tobytes())
