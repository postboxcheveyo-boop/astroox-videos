"""Profilbilder (1024x1024) und YouTube-Banner (2560x1440, sicherer Bereich 1546x423) bauen: python3 compose.py SPRITES OUT [nur...]"""
import sys, os, json, math; SP, OUT = sys.argv[1], sys.argv[2]; NUR = sys.argv[3:]; sys.argv = ['x']
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'series3d'))
import cv2, numpy as np, stage3d as S, face
from PIL import Image, ImageDraw, ImageFont
os.makedirs(OUT, exist_ok=True); rng = np.random.default_rng(4)
def hexc(h): return np.array([int(h[i:i+2], 16) for i in (4, 2, 0)], np.float32)
def spr(n):
    im = cv2.imread(f'{SP}/{n}.png', -1)
    if n.startswith('oxi_'):
        J = json.load(open(f'{SP}/{n}.json')); a = im[..., 3].copy(); b = np.ascontiguousarray(im[..., :3]); face.draw_face(b, J['grid'], J['expr']); im = np.dstack([b, a])
    return im
def crop(im): ys, xs = np.where(im[..., 3] > 8); return np.ascontiguousarray(im[ys.min():ys.max()+1, xs.min():xs.max()+1])
_c = {}
def G(n, cr=True):
    if (n, cr) not in _c: _c[n, cr] = S.Spr(crop(spr(n)) if cr else spr(n))
    return _c[n, cr]
def size(w, h): S.W, S.H = w, h
def grad(w, h, cx, cy, r, inn, out):
    y, x = np.mgrid[0:h, 0:w].astype(np.float32); d = np.clip(np.hypot(x-cx, y-cy)/r, 0, 1)[..., None]; d = d*d*(3-2*d); return hexc(inn)*(1-d)+hexc(out)*d
def mixx(a, b, x0, x1, w, slope=0):
    y, x = np.mgrid[0:a.shape[0], 0:w].astype(np.float32); k = np.clip((x+slope*(y-a.shape[0]/2)-x0)/(x1-x0), 0, 1)[..., None]; k = k*k*(3-2*k); return a*(1-k)+b*k
def fin(im): return np.ascontiguousarray(np.clip(im+rng.normal(0, .9, im.shape[:2]+(1,)), 0, 255).astype(np.uint8))
def rays(im, cx, cy, col, n, amp, ph=0):
    h, w = im.shape[:2]; y, x = np.mgrid[0:h, 0:w].astype(np.float32); a = np.arctan2(y-cy, x-cx); k = (np.clip(np.sin(a*n+ph)*3, -1, 1)*.5+.5)[..., None]*amp; return im*(1-k)+hexc(col)*k
def stars(im, n, x0=0, x1=None, y1=None):
    h, w = im.shape[:2]
    for _ in range(n):
        x, y, r, a = rng.uniform(x0, x1 or w), rng.uniform(0, y1 or h), rng.uniform(.8, 2.6), rng.uniform(.25, .95); cv2.circle(im, (int(x*16), int(y*16)), int(r*16), tuple(int(v) for v in np.array([255, 240, 225])*a+np.array([60, 30, 60])*(1-a)), -1, cv2.LINE_AA, 4)
def put(im, sp, x, y, h=None, w=None, rot=0, a=1, sh=0, **k):
    sc = h/sp.h if h else w/sp.w
    if sh: S.blit(im, sp.shadow(), x+sc*sp.h*.03, y+sc*sp.h*.05, sc*4, rot, sh)
    S.blit(im, sp, x, y, sc, rot, a, **k)
def P(n, i=None): q = S.prop(n)['spr']; return q[len(q)//3 if i is None else i]
def text(im, t, cx, y, sz, col='fff3df', wgt='Bold', sh=.55, an='mm'):
    f = ImageFont.truetype(f'/usr/share/fonts/truetype/google-fonts/Poppins-{wgt}.ttf', sz); m = Image.new('L', im.shape[1::-1], 0); ImageDraw.Draw(m).text((cx, y), t, font=f, fill=255, anchor=an); m = np.asarray(m).astype(np.float32)/255
    s = cv2.GaussianBlur(np.roll(m, 5, 0), (0, 0), 7)[..., None]*sh; v = im*(1-s); m = m[..., None]; im[:] = np.clip(v*(1-m)+hexc(col)*m, 0, 255).astype(np.uint8)
def dust(im, x0, x1, y0, y1, n, cols, r0, r1):
    for _ in range(n):
        x, y, r = rng.uniform(x0, x1), rng.uniform(y0, y1), rng.uniform(r0, r1); S.halo(im, x, y, r*5, tuple(int(v) for v in hexc(cols[_ % len(cols)])[::-1]), .55); cv2.circle(im, (int(x*16), int(y*16)), int(r*16), tuple(int(v) for v in np.minimum(255, hexc(cols[_ % len(cols)])*.45+140)), -1, cv2.LINE_AA, 4)

# ---------------------------------------------------------------- Profilbilder
N = 1024
def pA():   # Feuer und Eis
    size(N, N); im = fin(rays(mixx(grad(N, N, 420, 470, 760, '4fb4ff', '0b2f86'), grad(N, N, 600, 470, 760, 'ffa030', 'a51d08'), 470, 554, N), 512, 480, 'ffffff', 9, .06)); S.halo(im, 512, 470, 620, (255, 235, 220), .35)
    dust(im, 60, 330, 120, 900, 26, ['ffffff', 'bfe6ff'], 3, 9); dust(im, 700, 970, 120, 900, 26, ['ffd35a', 'ff7a26'], 3, 8); put(im, G('oxi_feuereis'), 512, 602, h=1010, sh=.5, ); return im
def pB():   # freundlich auf Gelb
    size(N, N); im = fin(rays(grad(N, N, 512, 440, 780, 'ffd45c', 'f28a1a'), 512, 470, 'ffffff', 8, .10, .4)); put(im, G('oxi_kopf'), 500, 606, h=1010, sh=.45); return im
def pC():   # Logo in 3D
    size(N, N); im = fin(grad(N, N, 512, 470, 720, '8a2f63', '24103a')); stars(im, 90); S.halo(im, 512, 512, 560, (255, 140, 90), .45); put(im, G('logo_a'), 512, 512, w=900, sh=.5); return im
def pD():   # Oxi mit Umlaufbahn
    size(N, N); im = fin(grad(N, N, 512, 420, 760, '1f9aa5', '0a2447')); stars(im, 80); S.halo(im, 512, 420, 640, (120, 240, 235), .4); q = G('oxi_orbit'); put(im, q, 512, 1040-435*q.h/q.w, w=870, sh=.45); return im

# ---------------------------------------------------------------- Banner
BW, BH = 2560, 1440; X0, X1, Y0, Y1 = 507, 2053, 508, 931
def b1():   # Feuer und Eis: Oxi in der Mitte
    size(BW, BH); im = fin(mixx(grad(BW, BH, 900, 700, 1500, '3aa0f2', '08226a'), grad(BW, BH, 1660, 700, 1500, 'ff8f2a', '7a1206'), 1180, 1380, BW, .12)); S.halo(im, 1280, 650, 760, (255, 235, 220), .5)
    put(im, P('berg'), 230, 815, h=620); put(im, P('berg'), 560, 880, h=440); put(im, P('vulkan'), 2330, 770, h=700); put(im, P('vulkan'), 1990, 860, h=470)
    y = np.arange(BW); e = np.array([[x, 968+20*math.sin(x/170)+14*math.sin(x/61)] for x in range(0, BW+20, 20)]); poly = np.int32(np.vstack([e, [[BW, BH], [0, BH]]]))
    m = np.zeros((BH, BW), np.uint8); cv2.fillPoly(m, [poly], 255, cv2.LINE_AA); g = mixx(grad(BW, BH, 600, 900, 1300, 'e8f7ff', '5aa6e0'), grad(BW, BH, 1900, 930, 1200, '6a2a1c', '2a0d0c'), 1200, 1360, BW); k = m[..., None]/255.; im = np.ascontiguousarray((im*(1-k)+g*k).astype(np.uint8))
    dust(im, 0, 1080, 380, 1000, 80, ['ffffff', 'd7f0ff'], 2, 8); dust(im, 1480, 2560, 380, 1000, 80, ['ffd35a', 'ff7a26'], 2, 7)
    put(im, P('eiswuerfel'), 640, 1040, h=170, rot=-8, sh=.3); put(im, P('asteroid_glut'), 1930, 1040, h=170, sh=.4); put(im, P('eiswuerfel'), 300, 1130, h=260, rot=10, sh=.3); put(im, P('asteroid_glut'), 2280, 1150, h=270, sh=.4)
    put(im, G('oxi_duo_jubel'), 1280, 770, h=700, sh=.45); put(im, G('wort'), 1280, 788, w=760, sh=.6); text(im, 'Extreme Orte. Unglaubliche Fakten.', 1280, 892, 50, 'fff3df'); return im
def b2():   # Reiseziele
    size(BW, BH); im = fin(rays(grad(BW, BH, 1500, 640, 1650, 'd8506a', '3a1140'), 1500, 720, 'ffb070', 11, .07)); stars(im, 150, 0, BW, 560); S.halo(im, 1500, 700, 900, (255, 170, 110), .45)
    put(im, P('schwarzes_loch'), 2230, 640, w=640); S.planet(im, 'mars', 160, 560, 210, lon=20, sun=(-40, 20)); S.planet(im, 'saturn', 2240, 230, 120, sun=(-40, 20)); put(im, P('iss'), 760, 280, w=420, rot=-10)
    m = np.zeros((BH, BW), np.uint8); cv2.ellipse(m, (1280, 2900), (3300, 2010), 0, 0, 360, 255, -1, cv2.LINE_AA); g = grad(BW, BH, 1300, 860, 1500, '7a2c66', '260c33'); k = m[..., None]/255.; im = np.ascontiguousarray((im*(1-k)+g*k).astype(np.uint8))
    put(im, P('vulkan'), 1905, 765, h=350, sh=.4); put(im, P('berg'), 1660, 805, h=250, sh=.35); put(im, P('berg'), 330, 830, h=330, sh=.3); put(im, P('wal'), 2340, 915, w=330, sh=.4); put(im, P('tornado'), 2120, 848, h=230, sh=.3); put(im, P('kapsel'), 130, 925, h=230, sh=.4)
    put(im, G('oxi_zeigt'), 1425, 760, h=540, sh=.5); put(im, G('wort'), 870, 680, w=680, sh=.6); text(im, 'Extreme Orte.', 532, 795, 54, 'ffc65a', an='lm'); text(im, 'Unglaubliche Fakten.', 532, 865, 54, 'fff3df', an='lm'); return im
def b3():   # ueber der Erde
    size(BW, BH); im = fin(grad(BW, BH, 1280, 980, 1600, '2b5fc4', '070c26')); stars(im, 420, 0, BW, 1000)
    S.halo(im, 1280, 1100, 1500, (70, 150, 255), .6); img = S.PL.render_planet('earth', cam_dist=1.62, cam_lon=12, cam_lat=30, fov=76, sun_lon=-28, sun_lat=36, size=(1600, 1600), stars=0)
    r = 1600/2*math.tan(math.asin(1/1.62))/math.tan(math.radians(38)); a = np.zeros((1600, 1600), np.uint8); R = min(r, 800); cv2.circle(a, (800, 800), int(R), 255, -1, cv2.LINE_AA); q = S.Spr(np.dstack([img, a])); sc = 1500/R; S.blit(im, q, 1280, 860+1500, sc)
    put(im, G('wort'), 1130, 690, w=860, sh=.6); text(im, 'Extreme Orte. Unglaubliche Fakten.', 1130, 840, 50, 'ffc65a'); put(im, G('oxi_winkt'), 1790, 716, h=540, rot=6, sh=.5); S.planet(im, 'moon', 300, 640, 130, sun=(-40, 20)); put(im, P('rakete_flug'), 2300, 690, h=360, rot=28); return im
A = dict(profil_A=pA, profil_B=pB, profil_C=pC, profil_D=pD, banner_1=b1, banner_2=b2, banner_3=b3)
for k, f in A.items():
    if not NUR or k in NUR: im = f(); cv2.imwrite(f'{OUT}/{k}.png', im); print(k, flush=True)
