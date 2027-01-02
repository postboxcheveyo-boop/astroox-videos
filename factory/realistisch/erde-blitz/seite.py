import http.server,threading,functools,base64,json,sys,time,os
from playwright.sync_api import sync_playwright
Z=json.load(open('/home/claude/blitz/zeit.json')); L=Z['lines']
def w(i,k): return L[i]['w'][k][1]
t=dict(sat=L[1]['a']-.08,luft1=w(1,3)-.1,oxi1=L[2]['a']-.05,sonne=L[4]['a']-.1,nein=L[5]['a']-.05,en=L[6]['a'],fl=w(6,3)-.05,oxi2=L[8]['a']-.1,mond=L[8]['a']-.1,ab=w(8,8),taeter=L[9]['a']-.1,karte=w(10,2)-.12,riss=L[11]['a']-.1,niemand=L[12]['a']-.1,nah=L[13]['a']-.1,ozon=w(13,5),nein2=L[15]['a']-.05,ende=L[16]['a'],naechst=w(16,10)-.1,satE=L[17]['a']-.1)
class S:
    def __init__(s,W=1080,H=1920):
        class Q(http.server.SimpleHTTPRequestHandler):
            def log_message(s,*a): pass
        s.srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/blitz'));threading.Thread(target=s.srv.serve_forever,daemon=True).start()
        s.p=sync_playwright().start();s.b=s.p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);s.pg=s.b.new_page();s.pg.set_default_timeout(600000);s.f=[]
        s.pg.on('pageerror',lambda e:s.f.append(str(e)));s.pg.on('console',lambda m:s.f.append(m.text[:900]) if m.type=='error' and 'favicon' not in m.text and '404' not in m.text else None)
        s.pg.goto(f'http://127.0.0.1:{s.srv.server_port}/index.html');s.pg.wait_for_function('()=>!!window.init');s.pg.evaluate('([w,h,Z])=>init(w,h,Z)',[W,H,dict(t=t,ende=Z['ende'])]);assert not s.f,s.f[:3]
    def bild(s,x):
        d=s.pg.evaluate('t=>frame(t)',x);assert not s.f,s.f[:3];return base64.b64decode(d.split(',')[1])
if __name__=='__main__':
    import cv2,numpy as np
    T=[float(x) for x in sys.argv[1].split(',')];s=S(540,960);I=[]
    for x in T:
        a=time.time();I.append(cv2.imdecode(np.frombuffer(s.bild(x),np.uint8),1))
    print('s/Bild',time.time()-a); r=[np.hstack(I[i:i+6]) for i in range(0,len(I),6)]; m=max(q.shape[1] for q in r); r=[np.pad(q,((0,0),(0,m-q.shape[1]),(0,0))) for q in r]
    cv2.imwrite(sys.argv[2],cv2.resize(np.vstack(r),None,fx=.6,fy=.6,interpolation=3))
