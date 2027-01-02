import json,re,numpy as np
M=json.load(open('/home/claude/fx/series/erde-blitz/vo/meta_raw.json')); P='/home/claude/astroox-videos/factory/takes/erde-blitz/'
gap={0:.05,3:.25,4:.25,8:.4,9:.35,12:.3,13:.35,16:.35,17:.3}
t=0;S=[]
def let(w): return max(2,len(re.sub(r"[^a-zäöüß0-9]","",w.lower())))
HW=json.load(open(P+'helmut.words.json')); OW=json.load(open(P+'oxi.words.json')); OW=[w for w in OW if w.get('type','word')=='word' and re.search(r'\w',w['text'])]
hi=oi=0
for m in M:
    t+=gap.get(m['idx'],.18); i=m['idx']; ox=m['speaker']=='oxi'
    import sys; sys.path.insert(0,'/home/claude/fx/series'); from lines import VIDEOS
    sp=VIDEOS['erde-blitz'][i][1].split(); sh=m['shown'].split()
    if ox: ws=OW[oi:oi+len(sp)];oi+=len(sp);te=1
    else: ws=HW[hi:hi+len(sp)];hi+=len(sp);te=1.1
    a0=ws[0]['start']-.06 
    st=[max(0,(w['start']-a0)/te) for w in ws]; en=[(w['end']-a0)/te for w in ws]
    # angezeigte Woerter den gesprochenen zuordnen
    if len(sh)!=len(sp):
        C=np.cumsum([0]+[let(w) for w in sp]);f=C/C[-1]; X=[*st,en[-1]]
        alt={'2004.':'zweitausendvier.','0,2':'null Komma zwei',"100'000":'hunderttausend','10':'zehn'}
        st2=[];en2=[];k=0
        for w in sh:
            n=len(alt.get(w,w).split()); st2.append(st[k]);en2.append(en[k+n-1]);k+=n
        assert k==len(sp),(sh,sp); st,en=st2,en2
    S.append(dict(i=i,key=m['key'],ox=ox,a=round(t,3),b=round(t+m['dur'],3),file=m['file'],w=[(w,round(t+x,3),round(t+y,3)) for w,x,y in zip(sh,st,en)])); t+=m['dur']
json.dump(dict(lines=S,ende=round(t+.9,2)),open('zeit.json','w'),ensure_ascii=False)
for s in S: print(s['i'],s['key'],s['a'],s['b'],' '.join(w[0] for w in s['w']))
print(t+.9)
