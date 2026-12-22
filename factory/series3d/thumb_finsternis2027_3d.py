"""Thumbnail (1080x1920): python3 thumb_finsternis2027_3d.py   (nach der Oxi-Animation)"""
import sys; sys.argv = ["stage3d.py", "finsternis2027-3d", "--preview", "1"]
import cv2, stage3d as S
st = S.Stage("finsternis2027-3d"); st.load_oxi(); st.ui = lambda *a: None; M = st.mod; h = M.worte(st.V)["ende"]; t = h("Jetzt") + .1
def bild(P, t, oxi):
    M.nacht(P, 1.); M.sterne(P, 1., 1000); P.halo(540, 830, 900, (120, 150, 255), .22); M.korona(P, 540, 830, 235); M.ring_blitz(P, 540, 830, 235, -.75, .85)
    M.pn(P, "kuestendorf", 540, 1340, .90, 1.); M.lichter(P, "kuestendorf", 540, 1340, .90, 1.)
    P.word("DER TAG WIRD", 540, 250, 150, -3, None, "cream", 0, wave=0, shine=-9); P.word("ZUR NACHT", 540, 430, 205, -3, None, "gold", 0, wave=0, shine=-9); M.kalender(P, 760, 1500, .60, "AUGUST", "2", "Montag", 7, 1.); oxi(); M.oxibrille(P)
st.D["scenes"]["ende"] = bild; st.D["cam"] = [(0, (0, 0, 1.))]; st.D["shake"] = []; st.D["flash"] = []; st.D["blur"] = []; st.D["oxi"]["hops"] = []; st.D["oxi"]["pos"] = [(0, (285, 1790, .78))]
cv2.imwrite("/home/claude/astroox-videos/finsternis2027-3d.png", st.frame(int(t * 30)), [cv2.IMWRITE_PNG_COMPRESSION, 9]); print("ok", int(t * 30))
