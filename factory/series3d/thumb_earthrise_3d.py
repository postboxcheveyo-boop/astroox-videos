"""Thumbnail (1080x1920) aus den 3D-Bausteinen: python3 thumb_earthrise_3d.py"""
import sys; sys.argv = ["stage3d.py", "earthrise-3d", "--preview", "1"]
import cv2, math, stage3d as S, bausteine, earthrise_3d as E
st = S.Stage("earthrise-3d"); st.load_oxi(); st.ui = lambda *a: None; t = 5.55
def hook(P, t, oxi):
    P.halo(540, 960, 900, (255, 170, 110), .5); P.strahlen(540, 960, 980, (255, 190, 120), 14, .4, 0); q = S.prop("rahmen_weihnacht")["spr"][0]; sc = .96; y = 1000; r = -4; a = math.radians(r)
    S.blit(P.img, E.foto("leer", False), 540 - math.sin(a) * 23.5 * sc, y + math.cos(a) * 23.5 * sc, sc, r); S.blit(P.img, q.shadow(), 560, y + 40, sc * 4, r, .5); S.blit(P.img, q, 540, y, sc, r)
    P.word("?", 560, 960, 300, -3, None, "cream", 0, wave=0, shine=-9); P.halo(800, 1330, 420, E.EB, .7); P.planet("earth", 800, 1330, 205, lon=-25, lat=-8, sun=E.SUN); P.eyes(800, 1330, 205, "wow", t); P.burst(720, 1130, t - .2, 40, "spark", 520, .9, 2)
    P.word("FAST", 540, 300, 230, -3, None, "cream", 0, wave=0, shine=-9); P.word("VERPASST!", 540, 490, 200, -3, None, "gold", 0, wave=0, shine=-9); oxi()
st.D["scenes"]["hook"] = hook; st.D["cam"] = [(0, (0, 0, 1.))]; st.D["shake"] = []; st.D["flash"] = []; st.D["oxi"]["pos"] = [(0, (250, 1700, .98))]
cv2.imwrite("/home/claude/astroox-videos/earthrise-3d.png", st.frame(int(t * 30))); print("ok")
