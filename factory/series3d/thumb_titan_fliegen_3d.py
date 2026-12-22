"""Thumbnail (1080x1920): python3 thumb_titan_fliegen_3d.py   (nach der Oxi-Animation)"""
import sys; sys.argv = ["stage3d.py", "titan-fliegen-3d", "--preview", "1"]
import cv2, stage3d as S
st = S.Stage("titan-fliegen-3d"); st.load_oxi(); st.ui = lambda *a: None; t = 47.75
def bild(P, t, oxi):
    P.halo(540, 900, 1000, (255, 214, 130), .55); sp = S.prop("wolke")["spr"][0]
    for x, y, k in ((90, 700, .9), (980, 640, 1.0), (560, 610, .8)): S.blit(P.img, sp, x, y, k, 0, .5, sx=1.7, tint=(.55, .80, 1.05))
    P.p("titanboden", 540, 1640, 1.25, None, sh=0); P.halo(540, 930, 620, (255, 240, 200), .7); P.p("flieger_vorn", 540, 900, 1.16, None, rot=-4, frame=0); P.burst(540, 900, t - .22, 46, "spark", 760, .9, 2)
    P.word("DU KANNST", 540, 270, 170, -3, None, "cream", 0, wave=0, shine=-9); P.word("FLIEGEN!", 540, 465, 262, -3, None, "gold", 0, wave=0, shine=-9); P.word("auf Titan", 330, 1720, 150, -3, None, "cream", 0, wave=0, shine=-9); oxi()
st.D["scenes"]["flug"] = bild; st.D["cam"] = [(0, (0, 0, 1.))]; st.D["shake"] = []; st.D["flash"] = []; st.D["rumble"] = []; st.D["blur"] = []; st.D["oxi"]["hops"] = []; st.D["oxi"]["pos"] = [(0, (800, 1640, .62))]
cv2.imwrite("/home/claude/astroox-videos/titan-fliegen-3d.png", st.frame(int(t * 30))); print("ok")
