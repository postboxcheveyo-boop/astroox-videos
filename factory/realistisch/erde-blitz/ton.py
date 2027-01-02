import sys,json,numpy as np,soundfile as sf,subprocess
sys.path.insert(0,'/home/claude/astroox-videos/factory/assets');import soundlib as SL
from seite import t as T
from scipy.signal import resample_poly
SL.seed(7);SR=44100;Z=json.load(open('zeit.json'));L=Z['lines'];D=Z['ende'];N=int(D*SR);V=np.zeros((N,2),np.float32);M=V.copy();F=V.copy()
for l in L:
    x,sr=sf.read(l['file'],dtype='float32')
    if x.ndim>1:x=x.mean(1)
    if sr!=SR:x=resample_poly(x,SR,sr).astype('float32')
    SL.add(V,x,l['a'],.125/SL.rms(x)*(.92 if l['ox'] else 1))
MUS=sys.argv[1] if len(sys.argv)>1 else 'epic';OUT=sys.argv[2] if len(sys.argv)>2 else 'ton.wav';m=SL.music_bed(MUS,D,start=SL.LIB['music'][MUS]['loop'][0],fade_out=.9);M+=m*(.155/SL.rms(m))
e=np.abs(V).max(1);k=int(.25*SR);env=np.convolve(np.pad((e>.01).astype('f4'),(k,k),'edge'),np.ones(k)/k,'same')[k:-k];M*=(.30-.16*np.clip(env,0,1))[:,None]
def w(i,k):return L[i]['w'][k][1]
S=[('whoosh',0,.30),('impact',.5,.55),('rumble',.5,.28),('whoosh',T['sat']-.1,.16),('glitch',T['sat']+.4,.20),('glitch',T['luft1']+.2,.12),('oxi_jump',L[2]['a']-.05,.22),('hit',L[3]['a'],.28),('whoosh',T['sonne'],.16),('ding',T['sonne']+1.3,.14),('wrong',T['nein']+.05,.13),('whoosh',T['nein']+.5,.22),('riser',T['fl']-1.6,.15),('explosion',T['fl'],.30),('hit',w(6,9),.25),('oxi_jump',L[7]['a']-.05,.2),('whoosh',T['mond']+.3,.2),('impact',T['mond']+.85,.28),('impact',T['mond']+1.95,.25),('whoosh',T['taeter'],.25),('heartbeat',T['taeter']+.6,.2),('sparkle',T['karte']+.9,.2),('pop',w(10,9)+.95,.16),('crack',T['riss']+.25,.45),('explosion',T['riss']+.95,.3),('whoosh',T['niemand'],.2),('rumble',T['nah'],.18),('explosion',T['ozon'],.33),('crack',T['ozon']+.3,.2),('oxi_jump',L[14]['a']-.05,.2),('whoosh',T['ende']-.1,.15),('whoosh',T['naechst'],.18),('radio',T['satE']+.1,.09),('riser',D-1.5,.1)]
for c,t,g in S:
    x=SL.sfx(c)[:int(3*SR)].copy();q=min(len(x),int(.4*SR));x[-q:]*=np.linspace(1,0,q,dtype='f4')[:,None];SL.add(F,x,t,g)
q=int(.25*SR);F[-q:]*=np.linspace(1,0,q,dtype='f4')[:,None]
X=V+M+F;sf.write('mix.wav',X/max(1,np.abs(X).max()),SR,subtype='FLOAT')
r=subprocess.run(['ffmpeg','-i','mix.wav','-af','loudnorm=I=-14:TP=-2:LRA=9:print_format=json','-f','null','-'],capture_output=True,text=True).stderr;j=json.loads(r[r.rindex('{'):])
subprocess.run(['ffmpeg','-v','error','-y','-i','mix.wav','-af',f"loudnorm=I=-14:TP=-2:LRA=9:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']},aresample=48000",'-t',str(D),OUT],check=True)
print(subprocess.run('ffmpeg -i '+OUT+' -af ebur128=peak=true -f null - 2>&1|tail -12',shell=True,capture_output=True,text=True).stdout)
