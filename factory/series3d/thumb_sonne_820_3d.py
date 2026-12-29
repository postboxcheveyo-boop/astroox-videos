"""Thumbnail (1080x1920): python3 thumb_sonne_820_3d.py <ziel.png>   (nach der Oxi-Animation). Oxi als Zauberer erschrickt, die Erde fliegt davon, wo die Sonne war, ist nur noch Rauch."""
import sys; ziel = sys.argv[1]; sys.argv = ["stage3d.py", "sonne-820-3d", "--preview", "1"]
import cv2, stage3d as S
st = S.Stage("sonne-820-3d"); st.load_oxi(); st.ui = lambda *a: None; t = 60.3; M = st.mod
def bild(P, t, oxi):
    M.himmel(P, (8, 6, 34), (74, 34, 128), 1., -100, 1900); M.sterne(P, 1., 170, 1900); [M.tp(P, "vorhang", x, 900, 3.3, flip=f, sx=.62) for x, f in ((-60, 0), (1140, 1))]
    P.halo(330, 830, 420, (255, 180, 230), .5); [S.blit(P.img, S.prop("wolke")["spr"][0], 330 + 150 * M.cs(i * .9), 830 + 120 * M.sn(i * .9), .46, i * 40, .9, tint=(1., .78, .92)) for i in range(7)]; M.leer(P, 330, 830, 150)
    [P.trail([(560 - 40 * i - 30 * j, 900 + 60 * j + 14 * i) for i in range(7)], (255, 210, 150), 14, .75) for j in range(3)]; M.erde(P, 760, 770, 215, "wow", 1, 30, (-50, 26), (4, 2)); oxi()
    P.word("UPS!", 540, 350, 400, -3, None, "gold", 0, wave=0, shine=-9, maxw=930)
st.D["scenes"]["dunkel"] = bild; st.D["cam"] = [(0, (0, 0, 1.))]; [st.D.update({k: []}) for k in ("shake", "flash", "rumble", "blur", "warp")]; st.D["oxi"]["hops"] = []; st.D["oxi"]["pos"] = [(0, (520, 1810, 1.10))]; st.D["oxi"]["face"] = [(0, "wow")]
cv2.imwrite(ziel, st.frame(int(t * 30)), [cv2.IMWRITE_PNG_COMPRESSION, 9]); print("ok")
