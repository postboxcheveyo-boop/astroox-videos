"""Thumbnail (1080x1920): python3 thumb_sonne_aus_3d.py <ziel.png>   (nach der Oxi-Animation). Links heller Tag, rechts schwarze Nacht mit dunkler Sonne; Oxi und Ente mittendrin im Pool."""
import sys; ziel = sys.argv[1]; sys.argv = ["stage3d.py", "sonne-aus-3d", "--preview", "1"]
import cv2, numpy as np, stage3d as S
st = S.Stage("sonne-aus-3d"); st.load_oxi(); st.ui = lambda *a: None; t = 17.6; M = st.mod
def bild(P, t, oxi):
    def innen(R, xw, yw): M.oxi_an(R, xw - 90, yw + 270, 1.14); M.tp(R, "badeente", xw + 320, yw - 60, .78)
    def malen(R, n):
        M.welt(R, n, 0, False); R.fixed = R
        M.sonnenlampe(R, 540, 700, 190, 1 - n, 0, False)
        M.pool(R, 540, 1560, 1.16, 0, innen, n)
    malen(P, 0.); im = P.img.copy(); Q = S.Pen(st, im, t, P.cam); malen(Q, 1.); yy, xx = np.mgrid[0:S.H, 0:S.W].astype(np.float32); d = xx - 540 - (960 - yy) * .10; m = np.clip(d / 5 + .5, 0, 1)[..., None]; P.img[:] = (P.img * (1 - m) + im * m).astype(np.uint8)
    cv2.line(P.img, (int(540 + 96), 0), (int(540 - 96), 1920), (255, 255, 255), 10, cv2.LINE_AA)
    M.pool(P, 540, 1560, 1.16, 0, innen, .25)
    P.word("NOCH", 540, 235, 200, -3, None, "cream", 0, wave=0, shine=-9, maxw=960); P.word("8 MIN.", 540, 455, 270, -3, None, "gold", 0, wave=0, shine=-9, maxw=980)
st.D["scenes"]["dunkel"] = bild; st.D["cam"] = [(0, (0, 0, 1.))]; [st.D.update({k: []}) for k in ("shake", "flash", "rumble", "blur", "warp")]; st.D["oxi"]["hops"] = []; st.D["oxi"]["face"] = [(0, "wow")]
cv2.imwrite(ziel, st.frame(int(t * 30)), [cv2.IMWRITE_PNG_COMPRESSION, 9]); print("ok")
