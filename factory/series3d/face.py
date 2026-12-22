"""Oxis Gesicht in 2D auf das Visier zeichnen (3D-Look, Dez. 2026).

Die Oxi-Clips aus factory/assets/3d/oxi/ sind ohne Gesicht gerendert. visor.json enthaelt pro Bild
ein 7x9-Gitter der Visier-Flaeche in Clip-Pixeln. draw_face() malt Augen und Mund in Visier-Koordinaten
(u 0..1 links->rechts, v 0..1 oben->unten) und verzerrt sie Zelle fuer Zelle auf das Gitter.

Ausdruecke: happy (^ ^ + Laecheln), joy (^ ^ + offener Mund), wow (runde Augen + O-Mund),
talk (offene Augen, Mund nach Lautstaerke), think (ein Auge schmal, Mund schief), sad, meh.
mouth: 0..1 Oeffnung (Lippensync aus der Lautstaerke), blink: 0..1.
"""
import math
import numpy as np, cv2

TW, TH = 460, 346                      # Textur des Visiers (500 px pro Blender-Einheit)
BLUE = (255, 180, 53)                  # BGR von #35b4ff
LW = 24                                # Linienstaerke (Rohr-Radius .024 in Blender)

def _arc(img, cx, cy, w, h, up=True, thick=LW):
    pts = []
    for k in range(25):
        a = math.pi * k / 24
        pts.append((cx - math.cos(a) * w, cy - (math.sin(a) * h if up else -math.sin(a) * h)))
    cv2.polylines(img, [np.int32(np.array(pts) * 4)], False, 255, thick, cv2.LINE_AA, 2)

def face_texture(expr="happy", mouth=0.0, blink=0.0, look=(0.0, 0.0)):
    """weisse Maske (TH x TW, uint8) mit Augen und Mund in Visier-Koordinaten"""
    m = np.zeros((TH, TW), np.uint8)
    ex, ey = 0.293 * TW + look[0] * 18, 0.43 * TH + look[1] * 10
    ex2 = 0.707 * TW + look[0] * 18
    bl = 1 - min(1, max(0, blink))
    open_eyes = expr in ("wow", "talk", "think", "sad", "meh") or mouth > 0.35
    for i, cx in enumerate((ex, ex2)):
        if expr == "love":     # Herz-Augen
            tt = np.linspace(0, 2 * np.pi, 60); h = np.stack([16 * np.sin(tt) ** 3, -(13 * np.cos(tt) - 5 * np.cos(2 * tt) - 2 * np.cos(3 * tt) - np.cos(4 * tt))], 1) * 2.9; h[:, 1] *= max(.1, bl); cv2.fillPoly(m, [np.int32((h + [cx, ey]) * 4)], 255, cv2.LINE_AA, 2)
        elif open_eyes and not (expr == "think" and i == 0):
            h = 46 * bl + 3
            if expr == "sad": h *= .8
            if expr == "meh": h *= .55
            cv2.ellipse(m, (int(cx * 4), int(ey * 4)), (int(22 * 4), int(h * 4)), 0, 0, 360, 255, -1, cv2.LINE_AA, 2)
        elif expr == "think" and i == 0:
            cv2.line(m, (int((cx - 30) * 4), int((ey + 4) * 4)), (int((cx + 30) * 4), int((ey - 4) * 4)), 255, LW, cv2.LINE_AA, 2)
        else:   # happy ^ ^ (geschlossen)
            _arc(m, cx, ey + 12, 40, 36 * (0.25 + 0.75 * bl), up=True)
    mx, my = 0.5 * TW, 0.62 * TH
    mo = max(0.0, min(1.0, mouth))
    if expr == "wow" and mo < .3:
        cv2.ellipse(m, (int(mx * 4), int((my + 22) * 4)), (int(24 * 4), int(30 * 4)), 0, 0, 360, 255, -1, cv2.LINE_AA, 2)
    elif expr == "sad" and mo < .3:
        _arc(m, mx, my + 40, 44, 18, up=True)
    elif expr == "meh" and mo < .3:
        cv2.line(m, (int((mx - 36) * 4), int((my + 22) * 4)), (int((mx + 36) * 4), int((my + 18) * 4)), 255, LW, cv2.LINE_AA, 2)
    elif expr == "think" and mo < .3:
        _arc(m, mx + 14, my + 12, 30, 12, up=False)
    elif mo > .04 or expr in ("joy", "talk", "love"):
        o = max(mo, .45 if expr in ("joy", "love") else 0.12)
        w, d = 44 - 10 * o, 16 + 54 * o            # D-foermiger offener Mund
        pts = [(mx - w * math.cos(math.pi * k / 24), my + d * math.sin(math.pi * k / 24)) for k in range(25)]
        cv2.fillPoly(m, [np.int32(np.array(pts) * 4)], 255, cv2.LINE_AA, 2)
    else:       # Laecheln
        _arc(m, mx, my + 2, 42, 22, up=False)
    return m

def draw_face(frame, grid, expr="happy", mouth=0.0, blink=0.0, look=(0.0, 0.0), facing=1.0, glow=1.0):
    """frame: BGR uint8 (wird veraendert). grid: 7x9x2 Punkte (Pixel im frame)."""
    if facing < 0.25: return frame
    tex = face_texture(expr, mouth, blink, look)
    g = np.asarray(grid, np.float32).reshape(7, 9, 2)
    x0, y0 = np.floor(g.reshape(-1, 2).min(0)).astype(int) - 8; x1, y1 = np.ceil(g.reshape(-1, 2).max(0)).astype(int) + 8
    x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(frame.shape[1], x1), min(frame.shape[0], y1)
    if x1 <= x0 or y1 <= y0: return frame
    acc = np.zeros((y1 - y0, x1 - x0), np.uint8)
    cw, ch = TW / 8, TH / 6
    for j in range(6):
        for i in range(8):
            src = np.float32([[i * cw, j * ch], [(i + 1) * cw, j * ch], [(i + 1) * cw, (j + 1) * ch], [i * cw, (j + 1) * ch]])
            dst = (np.float32([g[j, i], g[j, i + 1], g[j + 1, i + 1], g[j + 1, i]]) - np.float32([x0, y0])).astype(np.float32)
            M = cv2.getPerspectiveTransform(src, dst)
            w = cv2.warpPerspective(tex, M, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR)
            cm = np.zeros_like(acc); cv2.fillConvexPoly(cm, np.int32(dst * 4), 255, cv2.LINE_AA, 2)
            acc = np.maximum(acc, cv2.min(w, cm))
    k = min(1.0, (facing - 0.25) / 0.25)
    a = acc.astype(np.float32) / 255 * k
    roi = frame[y0:y1, x0:x1].astype(np.float32)
    col = np.array(BLUE, np.float32)
    core = np.array([255, 235, 190], np.float32)        # heller Kern
    blur = cv2.GaussianBlur(a, (0, 0), 4.5) * glow
    roi = roi * (1 - a[..., None]) + (col * 0.75 + core * 0.25) * a[..., None]
    roi = roi + col * blur[..., None] * 0.55
    frame[y0:y1, x0:x1] = np.clip(roi, 0, 255).astype(np.uint8)
    return frame

def blink_at(t, seed=0):
    """natuerliches Blinzeln: alle 2.5-4.5 s ein Blinzeln von 0.17 s"""
    rng = np.random.default_rng(seed); ts = np.cumsum(rng.uniform(2.5, 4.5, 200)) - 1.0
    d = np.min(np.abs(ts - t)); return max(0.0, 1 - d / 0.085)
