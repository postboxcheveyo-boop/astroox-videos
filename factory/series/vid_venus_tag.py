from kit6 import *

THEMES = {"space": ((10, 6, 18), (45, 30, 40))}
STAR_WEIGHT = {"space": 1.0}
MUSIC = dict(root=53, bpm=96, seed=243, minor=False)
def theme_for(V, t): return "space"
def backdrop_wanted(V, t): return False
def backdrop(im, t, cy): pass

def hook(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.35)
    paste_c(im, venus(230, t * 0.01), 540, 800, kin)
    head(im, d, clamp((lt - 0.05) / 0.3), "TAG > JAHR", "auf der Venus", subk=kw(V, t, "hook", 0, "Jahr"))

def spin(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, venus(200, t * 0.004), 540, 800, kin)
    arrow_arc(d, 540, 800, 260, 200, 340, A(GOLD, kin), 10, 34)
    if before(V, t, "spin", 1): head(im, d, kl(V, t, "spin"), "SUPER LANGSAM")
    else: head(im, d, kw(V, t, "spin", 1, "243"), "243 TAGE", "für eine Drehung")

def year(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    paste_c(im, sun(80, t * 0.01), 540, 830, kin)
    d.ellipse([540 - 240, 830 - 240, 780, 1070], outline=A(WHITE, kin * 0.35), width=3)
    a = -math.pi / 2 + 2 * math.pi * eio(lt / 3)
    paste_c(im, venus(40, 0.1), 540 + 240 * math.cos(a), 830 + 240 * math.sin(a), kin)
    head(im, d, kw(V, t, "year", 0, "225"), "JAHR: 225 TAGE", "kürzer als eine Drehung!")

def back(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    if before(V, t, "back", 1):
        paste_c(im, venus(200, -t * 0.02), 540, 800, kin)
        arrow_arc(d, 540, 800, 260, 340, 200, A(RED, kin), 10, 34)
        head(im, d, kl(V, t, "back"), "RÜCKWÄRTS!")
    else:
        k2 = kl(V, t, "back", 1)
        d.rectangle([0, 900, 1080, 1180], fill=A((150, 110, 60), k2))
        paste_c(im, sun(60, 0.1), 180, 880 - 140 * eio((t - V.lt("back", 1)) / 3), k2)
        txt(d, (180, 960), "WESTEN", font=F("black", 48), fill=A(WHITE, k2), anchor="mm"); txt(d, (900, 960), "OSTEN", font=F("black", 48), fill=A(WHITE, k2), anchor="mm")
        head(im, d, kw(V, t, "back", 1, "Westen"), "SONNE IM WESTEN", "geht dort auf")

def solar(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.5)
    clock(d, 540, 820, 190, kin, t * 3)
    head(im, d, kw(V, t, "solar", 0, "117"), "117 TAGE", "von Sonnenaufgang zu Sonnenaufgang")

def end(V, im, d, t, sc):
    lt = t - sc["start"]; kin = eo(lt / 0.4)
    paste_c(im, venus(230, t * 0.01), 540, 800, kin)
    end_cta(V, im, d, t, "FAST 2 MONATE NACHT", "Welcher Planet als Nächstes?", "Wünsch ihn dir in den Kommentaren", head_word="Nacht")

DRAW = dict(hook=hook, spin=spin, year=year, back=back, solar=solar, end=end)
def sfx(V, fx): story_sfx(V, fx); fx.ding(V.wt("spin", 1, "243") + 0.1, 1568, 0.1); fx.ding(V.wt("year", 0, "225") + 0.1, 2093, 0.1)

from oxi import oxi_scene
def post(V, im, t, i): return oxi_scene(im, V, t, "venus-tag")
