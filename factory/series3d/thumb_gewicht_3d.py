"""Thumbnail (1080x1920): python3 thumb_gewicht_3d.py <ziel.png>   (nach der Oxi-Animation). Oxi stemmt mit einer Hand die riesige Hantel, der Ort bleibt offen."""
import sys; ziel = sys.argv[1]; sys.argv = ["stage3d.py", "gewicht-3d", "--preview", "1"]
import cv2, stage3d as S
st = S.Stage("gewicht-3d"); st.load_oxi(); st.ui = lambda *a: None; t = 69.95; M = st.mod
def mond(P, t, oxi):
    M.himmel(P, (6, 6, 30), (58, 32, 120), 1., -100, 1900); M.sterne(P, 1., 150, 1900); P.strahlen(560, 1050, 1150, (255, 214, 130), 16, .42, 0); P.halo(560, 1100, 900, (255, 170, 90), .35)
    x, y, s = 480, 1800, 1.22; k = s / .84; M.hantel(P, x + (686 - 480) * k - 30, y - (1140 - 528) * k, .72, rot=-5); oxi()
    P.word("NUR 17", 540, 280, 250, -3, None, "gold", 0, wave=0, shine=-9, maxw=980); P.word("KILO?", 540, 520, 250, -3, None, "cream", 0, wave=0, shine=-9, maxw=960)
st.D["scenes"]["mond"] = mond; st.D["cam"] = [(0, (0, 0, 1.))]; [st.D.update({k: []}) for k in ("shake", "flash", "rumble", "blur", "warp")]; st.D["oxi"]["hops"] = []; st.D["oxi"]["pos"] = [(0, (480, 1800, 1.22))]; st.D["oxi"]["face"] = [(0, "joy")]
cv2.imwrite(ziel, st.frame(int(t * 30)), [cv2.IMWRITE_PNG_COMPRESSION, 9]); print("ok")
