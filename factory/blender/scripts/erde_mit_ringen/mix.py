import numpy as np,wave,json
SR=48000;N=int(SR*686/24);t=np.arange(N)/SR;ST=json.load(open('timing.json'))['ST']
def rd(f,c):return np.frombuffer(wave.open(f+'.wav').readframes(10**9),np.int16).reshape(-1,c).T/32768
v=np.zeros(N)
for k,s in ST.items():
    a=rd(k,1)[0];a=a/np.sqrt(np.mean(a[np.abs(a)>.02]**2))*.135;i=int(s*SR);v[i:i+len(a)]+=a[:N-i]
m=rd('mu',2)[:,:N];m=np.pad(m,((0,0),(0,N-m.shape[1])));m=m/np.sqrt((m**2).mean())
e=np.sqrt(np.convolve(v**2,np.ones(4800)/4800,'same'));h=np.clip(e/.05,0,1);w=np.ones(9600)/9600;h=np.convolve(h,w,'same')
x=m*(.050-.030*h)
def add(k,s,g,fo=.3,sk=0):
    global x
    a=rd(k,2)[:,int(sk*SR):];a=a/np.abs(a).max()*g;n=int(fo*SR);a[:,-n:]*=np.linspace(1,0,n);a[:,:240]*=np.linspace(0,1,240);i=int(s*SR);n=min(a.shape[1],N-i);x=x.copy();x[:,i:i+n]+=a[:,:n]
b=rd('s2',2);pw=np.convolve((b**2).mean(0),np.ones(4800)/4800,'same');pk=np.argmax(np.diff(pw[::480]))*480/SR;print('Knall bei',pk,np.round(np.sqrt(pw[::12000]),2))
add('s1',1.7,.22);add('s1',19.9,.10);add('s3',13.9,.17,.8);add('s2',max(0,19.0-pk),.30,1.2,max(0,pk-19.0))
y=x+v;y*=np.minimum(1,t/.02)*np.minimum(1,(t[-1]-t)/.35);y=np.tanh(y*1.4)/1.4
f=wave.open('mix.wav','w');f.setnchannels(2);f.setsampwidth(2);f.setframerate(SR);f.writeframes((y.T*32767).astype(np.int16).tobytes())
