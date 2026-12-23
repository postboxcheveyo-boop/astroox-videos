"""Zeitachse aus vo/meta.json (gleich wie common.Video der alten Shorts)"""
import os, json, re
BASE = "/home/claude/fx/series"

class Timeline:
    def __init__(self, name):
        d = f"{BASE}/{name}"; self.meta = json.load(open(f"{d}/vo/meta.json"))
        L0, L, G, T = json.load(open(f"{d}/pace.json")) if os.path.exists(f"{d}/pace.json") else (.35, .6, .5, .95)
        for f in ("dur7.txt", "dur.txt"):
            if os.path.exists(f"{d}/{f}"): self.dur = float(open(f"{d}/{f}").read()); break
        hold = float(open(f"{d}/end.txt").read()) if os.path.exists(f"{d}/end.txt") else 1.2
        keys = []
        for m in self.meta:
            if m["key"] not in keys: keys.append(m["key"])
        if os.path.exists(f"{d}/long3d.json"):     # langes 3D-Video: feste Pausen plus «nach» der Zeile, 1. Szene nicht immer «hook»
            self.scenes, t = [], 0.0; ruhe = json.load(open(f"{d}/long3d.json")).get("ruhe", 0)     # etwas laengere Pausen: Bilder stehen laenger, Stimme bleibt gleich schnell
            for k in keys:
                st = t; t += .45; out = []; ls = [m for m in self.meta if m["key"] == k]
                for i, m in enumerate(ls): out.append(dict(m, t0=t, t1=t + m["dur"])); t += m["dur"] + (max(.38, m.get("nach", 0)) if i < len(ls) - 1 else max(.55, m.get("nach", 0))) + ruhe
                self.scenes.append(dict(key=k, start=st, end=t, lines=out))
            if keys[-1] == "ende": t += 17; self.scenes[-1]["end"] = t     # Platz fuer den YouTube-Endbildschirm
            self.dur = round(t * 30) / 30; self.scenes[-1]["end"] = self.dur; return
        need = sum(m["dur"] for m in self.meta) + L0 + L * (len(keys) - 1) + G * (len(self.meta) - len(keys)) + T * (len(keys) - 1)
        extra = min(1.6, max(0.0, (self.dur - hold - need) / max(1, len(keys) - 1)))
        self.scenes, t = [], 0.0
        for k in keys:
            ls = [m for m in self.meta if m["key"] == k]; st = t; t += L0 if k == "hook" else L; out = []
            for i, m in enumerate(ls):
                if i: t += G
                out.append(dict(m, t0=t, t1=t + m["dur"])); t += m["dur"]
            t += T + extra; self.scenes.append(dict(key=k, start=st, end=t, lines=out))
        self.scenes[-1]["end"] = self.dur
    def S(self, key): return next(s for s in self.scenes if s["key"] == key)
    def at(self, t):
        for s in self.scenes:
            if s["start"] <= t < s["end"]: return s
        return self.scenes[-1]
    def wt(self, key, line, word):
        L = self.S(key)["lines"][line]
        if isinstance(word, str):
            idx = next(i for i, w in enumerate(L["words"]) if re.sub(r"[^\w'äöüÄÖÜß]", "", w[0]).lower().startswith(word.lower()))
        else: idx = word
        return L["t0"] + L["words"][idx][1]
    def lt(self, key, line=0, end=False):
        L = self.S(key)["lines"][line]; return L["t1"] if end else L["t0"]

