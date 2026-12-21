"""python3 comp.py [f1,f2,..]  - Hintergrund + Oxi + Effekte + Untertitel -> mp4"""
import sys, subprocess, json
from bgr import *
from PIL import ImageDraw, ImageFont
CUT = [0, 92, 253, 388, 564, 686]; T = json.load(open('timing.json')); ST = T['ST']
FN = ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf', 84)
def ss(a, b, x): x = min(1, max(0, (x-a)/(b-a))); return x*x*(3-2*x)
# --- Untertitel: (Start, Ende, Text, Oxi?)
h1, o1, h2, h3, o2 = (ST[k] for k in ('h1', 'o1', 'h2', 'h3', 'o2'))
C = [(h1, h1+1.0, 'Stell dir vor,', 0), (h1+1.05, h1+1.92, 'die Erde hätte', 0), (h1+1.92, h1+3.45, '*Ringe* wie *Saturn!*', 0),
     (h1+3.7, h1+5.25, 'Bei uns sähest du abends', 0), (h1+5.26, h1+6.5, 'einen *leuchtenden Bogen*', 0), (h1+6.5, h1+7.65, 'am Südhimmel.', 0),
     (o1, o1+.44, '*Boah!*', 1), (o1+.44, o1+1.41, 'Das ist ja *schöner*', 1), (o1+1.41, o1+2.5, 'als jedes *Feuerwerk!*', 1),
     (h2, h2+.7, 'Aber:', 0), (h2+.72, h2+1.65, 'Im *Winter* fiele', 0), (h2+1.66, h2+3.15, 'ihr *Schatten* auf die Erde.', 0), (h2+3.26, h2+4.05, 'Und dort', 0), (h2+4.06, h2+5.4, 'würde es *kälter.*', 0),
     (h3, h3+1.2, "Und jetzt kommt's:", 0), (h3+1.28, h3+2.4, '*Vielleicht* hatte die Erde', 0), (h3+2.41, h3+4.05, 'wirklich mal einen *Ring.*', 0), (h3+4.26, h3+5.98, 'Vor *466*', 0), (h3+5.98, h3+7.2, '*Millionen Jahren!*', 0),
     (o2, o2+.8, '*Was?!*', 1), (o2+1.04, o2+2.42, "Und ich hab's *verpasst!*", 1), (o2+2.46, o2+3.4, 'Würdest du die Ringe', 1), (o2+3.41, 28.6, '*behalten?*', 1)]
def cap(s, ox):
    w = sum(ImageDraw.Draw(Image.new('L', (1, 1))).textlength(p, FN) for p in s.split('*')); F = FN if w < 960 else ImageFont.truetype(FN.path, int(84*960/w))
    im = Image.new('RGBA', (W, 260)); d = ImageDraw.Draw(im); parts = [(p, i % 2) for i, p in enumerate(s.split('*'))]; x = (W-sum(d.textlength(p, F) for p, _ in parts))/2
    for p, k in parts: d.text((x, 130), p, font=F, anchor='lm', fill=((79, 190, 255) if ox else (255, 138, 61)) if k else (255, 255, 255), stroke_width=10, stroke_fill=(9, 11, 28)); x += d.textlength(p, F)
    a = np.array(im); sh = cv2.GaussianBlur(a[..., 3], (0, 0), 14)
    return a[..., 2::-1].copy(), a[..., 3].copy(), sh
caps = [(a, b, *cap(s, ox)) for a, b, s, ox in C]
# --- Effekte
terr = cv2.imread('terr.png', -1); terr = cv2.resize(terr, (1260, 1260), interpolation=cv2.INTER_CUBIC)
rocks = [cv2.imread(f'rk/{i:04d}.png', -1) for i in range(24)]
rng = np.random.default_rng(8); NP = 3600
pw = rng.normal(size=NP); pw = np.sign(pw)*np.abs(rng.uniform(0, 1, NP))**1.5*3.3; pr = R0_ = 1.27+rng.uniform(0, 1, NP)*.97; pz = rng.normal(size=NP)*.16; ps = rng.uniform(.5, 1, NP)**2*2.6+.7; pc = rng.uniform(.6, 1.1, NP)
sn = np.column_stack([rng.uniform(0, W, 150), rng.uniform(0, H, 150), rng.uniform(.35, 1, 150), rng.uniform(0, 6.28, 150)])
def over(im, spr, cx, cy, size, rot=0, bright=1):
    if size < 3: return
    s = size/spr.shape[0]; M = cv2.getRotationMatrix2D((spr.shape[1]/2, spr.shape[0]/2), rot, s); n = int(size)+2; M[0, 2] += n/2-spr.shape[1]/2+(cx-n/2)-int(cx-n/2); M[1, 2] += n/2-spr.shape[0]/2+(cy-n/2)-int(cy-n/2)
    p = cv2.warpAffine(spr, M, (n, n), flags=cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR).astype(np.float32); x0, y0 = int(cx-n/2), int(cy-n/2)
    a, b, c, d = max(0, x0), max(0, y0), min(W, x0+n), min(H, y0+n)
    if a >= c or b >= d: return
    q = p[b-y0:d-y0, a-x0:c-x0]; al = q[..., 3:]/255; im[b:d, a:c] = np.clip(im[b:d, a:c]*(1-al)+q[..., :3]*bright*al, 0, 255).astype(np.uint8)
def alpha(im, rgb, a):  # uint8 blend
    a3 = cv2.merge([a, a, a]); return cv2.add(cv2.multiply(im, 255-a3, scale=1/255), cv2.multiply(rgb, a3, scale=1/255))
TB, TH0 = 19.0, math.radians(20)     # Bruch-Zeitpunkt / Ort auf der Ringebene
def bg(f):
    t = f/24
    if f < CUT[1]:
        p = sph(-24+2.2*t, 17, 7.3-.17*t); b = cam(p, (0, 0, -.55), -16)
        return render(p, b, sph(-78, 12), 34, rot=.02+.002*t, crot=.02+.003*t, sweepc=math.radians(-70), sweep=.01+3.6*ss(1.75, 3.0, t), ringa=ss(1.72, 1.9, t))
    if f < CUT[2]:
        u = t-CUT[1]/24; q = sph(0, 47); up = nm(q); s0 = np.array([math.sin(math.radians(47)), 0, -math.cos(math.radians(47))]); east = np.array([0, 1., 0]); az = math.radians(4-1.5*u); s = s0*math.cos(az)+east*math.sin(az)
        el = math.radians(9+.35*u); fw = s*math.cos(el)+up*math.sin(el); r = nm(np.cross(fw, up)); fov = 88-1.2*u
        im = render(q, (fw, r, np.cross(r, fw)), sph(-112, 16), fov, st=1, skymode=1, stars=1.5, expo=1.0)
        hy = H/2+H/2*math.tan(el/2)/math.tan(math.radians(fov/4)); z = 1+.012*u; M = np.float32([[z, 0, W/2-630*z+18*u-50], [0, z, hy-592*z]])
        te = cv2.warpAffine(terr, M, (W, H)); y0 = int(hy)
        g = cv2.GaussianBlur(im, (0, 0), 25); im = cv2.addWeighted(im, 1, g, .22, 0)
        im = alpha(im, te[..., :3], te[..., 3])
        if y0 < H: hz = np.zeros((H, W), np.uint8); hz[y0-40:] = np.clip(np.linspace(0, 1, H-y0+40)*330, 0, 105).astype(np.uint8)[:, None]; im = alpha(im, np.full_like(im, (150, 110, 118)), hz)
        return im
    if f < CUT[3]:
        u = t-CUT[2]/24; k = ss(11.3, 12.8, t); p = sph(2+1.6*u, 23+.6*u, 4.95-.09*u); b = cam(p, (0, 0, -.18), -10)
        return render(p, b, sph(-36, 2-25*k), 36, rot=0, crot=.004*u)
    if f < CUT[4]:
        u = t-CUT[3]/24; p = sph(30-1.6*u, 20, 6.8-.06*u); b = cam(p, (0, 0, -.5), 14)
        im = render(p, b, sph(-30, 14), 36, anc=True, crot=.003*u, sweepc=TH0, sweep=.01+3.6*ss(TB+1.0, TB+2.9, t)**.8, ringa=ss(TB+.8, TB+2.6, t))
        P0 = np.array([1.72*math.cos(TH0), 1.72*math.sin(TH0), 0]); X, Y, _ = proj(P0[None], p, b, 36); X, Y = X[0], Y[0]
        if 17.35 < t < TB:
            k = (t-17.35)/(TB-17.35); k = k**1.25
            for j in range(26, 0, -1):   # Schweif
                kk = max(0, k-j*.012); x, y = 1230+(X-1230)*kk, -160+(Y+160)*kk; cv2.circle(im, (int(x), int(y)), int((70+90*kk)*(.42-j*.013)), tuple(int(v) for v in (np.array([70, 105, 150])*(1-j/27)*.55+np.array([25, 22, 24])*(j/27))), -1, cv2.LINE_AA) if j > 60 else None
            over(im, rocks[int(f*1.3) % 24], 1230+(X-1230)*k, -160+(Y+160)*k, 90+190*k, rot=f*2)
        if t >= TB:
            v = t-TB; k = 1-math.exp(-v*1.15); k = k*min(1, 1.02)
            th = TH0+pw*(1-math.exp(-v*.95))*1.08; rr = 1.72+(pr-1.72)*(1-math.exp(-v*2.2)); zz = pz*math.exp(-v*.8)*(1-math.exp(-v*3)); Q = np.column_stack([rr*np.cos(th), rr*np.sin(th), zz])
            x, y, dz = proj(Q, p, b, 36); d = Q-p; L_ = np.linalg.norm(d, axis=1); d /= L_[:, None]; bb = d@p; D = bb*bb-(p@p-1); hid = (D > 0) & (-bb-np.sqrt(np.maximum(D, 0)) < L_)
            sd = nm(sph(-30, 14)); q = Q@sd; lit = np.where((q < 0) & (np.linalg.norm(Q-q[:, None]*sd, axis=1) < 1), .12, 1.)
            fade = 1-ss(TB+2.2, TB+3.6, t)*.88; lay = np.zeros((H, W, 3), np.uint8)
            for i in np.nonzero(~hid & (x > -5) & (x < W+5) & (y > -5) & (y < H+5))[0]:
                c = pc[i]*lit[i]*fade; hot = math.exp(-v*2.2); cv2.circle(lay, (int(x[i]*8), int(y[i]*8)), int(ps[i]*8*(1+.6*hot)), (int(min(255, (165+20*hot)*c)), int(min(255, (205+30*hot)*c)), int(min(255, 235*c+60*hot))), -1, cv2.LINE_AA, 3)
            im = cv2.max(im, lay)
            for j in range(9):   # grosse Brocken
                a = TH0+(-1)**j*(.10+.075*j)*(1-math.exp(-v*1.6))*2.2; r_ = 1.72+(.06*j-.25)*(1-math.exp(-v*2)); x_, y_, _ = proj(np.array([[r_*math.cos(a), r_*math.sin(a), .10*math.sin(j*2.4)*(1-math.exp(-v*3))*math.exp(-v*.6)]]), p, b, 36)
                over(im, rocks[(f*(1+j % 3)+j*5) % 24], x_[0], y_[0], (150-11*j)*math.exp(-v*1.05), rot=f*(3+j)*(-1)**j)
            fl = math.exp(-v*6.5)
            if fl > .02:
                g = np.zeros((H//4, W//4, 3), np.float32); cv2.circle(g, (int(X/4), int(Y/4)), int(26+110*(1-fl)), (150, 205, 255), -1); g = cv2.GaussianBlur(g, (0, 0), 16+20*(1-fl)); im = cv2.add(im, np.clip(cv2.resize(g, (W, H))*fl*1.7, 0, 255).astype(np.uint8))
        return im
    u = t-CUT[4]/24; p = sph(-4+2.4*u, 15, 6.0-.10*u); b = cam(p, (-.02, 0, -.78), 13)
    return render(p, b, sph(-62, 14), 35, rot=0, crot=.003*u)
def frame(f):
    t = f/24; im = bg(f); sc = max(i for i in range(5) if f >= CUT[i])
    if sc != 1: im = cv2.addWeighted(im, 1, cv2.resize(cv2.GaussianBlur(cv2.resize(cv2.subtract(im, (150,)*4), (W//4, H//4), interpolation=cv2.INTER_AREA), (0, 0), 9), (W, H)), .5, 0)
    c = cv2.imread(f'ox/{f:04d}.png', -1)
    if c is None: c = cv2.imread(f'ot/{f:04d}.png', -1)
    if c is None: c = np.zeros((1280, 720, 4), np.uint8)
    al = c[..., 3:].astype(np.float32)/255; pm = cv2.resize((c[..., :3]*al), (W, H), interpolation=cv2.INTER_CUBIC); A = np.clip(cv2.resize(al, (W, H), interpolation=cv2.INTER_CUBIC), 0, 1)
    A = A.reshape(H, W); fg = np.clip(pm, 0, 255).astype(np.uint8); iA = (255-A*255).astype(np.uint8)
    im = cv2.add(cv2.multiply(im, cv2.merge([iA]*3), scale=1/255), fg)
    g = cv2.GaussianBlur(cv2.resize(cv2.subtract(fg, (205,)*4), (W//4, H//4), interpolation=cv2.INTER_AREA), (0, 0), 8); im = cv2.addWeighted(im, 1, cv2.resize(g, (W, H)), .9, 0)
    cold = ss(14.3, 15.0, t) if sc == 2 else 0
    if cold > 0:   # Schneeflocken + Kältestich
        im = cv2.convertScaleAbs(im*np.array([1+.10*cold, 1.0, 1-.16*cold], np.float32)); lay = np.zeros((H, W, 3), np.uint8)
        for x, y, s, ph in sn: cv2.circle(lay, (int(((x+(t-14)*130*s+22*math.sin(t*2+ph)) % W)*8), int(((y+(t-14)*330*s) % H)*8)), int((2+6*s)*8), (int(255*cold*s),)*3, -1, cv2.LINE_AA, 3)
        im = cv2.add(im, cv2.GaussianBlur(lay, (0, 0), 1.8))
    sh = math.exp(-max(0, t-TB)*4.5)*(t >= TB) if sc == 3 else 0   # Kamerawackler
    if sh > .02: im = cv2.warpAffine(im, np.float32([[1.02, 0, -W*.01+16*sh*math.sin(f*2.9)], [0, 1.02, -H*.01+16*sh*math.cos(f*3.7)]]), (W, H), borderMode=cv2.BORDER_REFLECT)
    z = 1+.035*math.exp(-(f-CUT[sc])/3.2) if sc else 1     # weicher Schnitt-Zoom
    if z > 1.002: im = cv2.warpAffine(im, cv2.getRotationMatrix2D((W/2, H/2), 0, z), (W, H))
    for a, b, rgb, m, s2 in caps:
        if a <= t < b:
            s = 1+.12*max(0, 1-(t-a)/.13); M = cv2.getRotationMatrix2D((W/2, 130), 0, s); y = 225; R = im[y:y+260]; R = cv2.multiply(R, cv2.merge([255-(s2*.45).astype(np.uint8)]*3), scale=1/255); im[y:y+260] = alpha(R, cv2.warpAffine(rgb, M, (W, 260)), cv2.warpAffine(m, M, (W, 260)))
    return im
if __name__ == '__main__':
    if len(sys.argv) > 1:
        for f in map(int, sys.argv[1].split(',')): cv2.imwrite(f'k/{f:04d}.jpg', frame(f))
    else:
        ff = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 24 -i - -i mix.wav -af loudnorm=I=-14:TP=-1.5 -ar 48000 -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest final.mp4'.split(), stdin=subprocess.PIPE)
        for f in range(CUT[-1]): ff.stdin.write(frame(f).tobytes())
        ff.stdin.close(); ff.wait()
