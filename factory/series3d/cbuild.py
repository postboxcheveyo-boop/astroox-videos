"""C-Helfer fuer genau diese Maschine uebersetzen (nicht im Repo: -march=native laeuft nicht ueberall)"""
import os, subprocess, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
def lib(name):
    src = os.path.join(HERE, "c", name + ".c"); cpu = open("/proc/cpuinfo").read().split("flags", 1)[-1].split("\n", 1)[0]
    h = hashlib.md5(open(src, "rb").read() + cpu.encode()).hexdigest()[:10]; d = "/tmp/astroox_c"; os.makedirs(d, exist_ok=True); so = f"{d}/{name}-{h}.so"
    if not os.path.exists(so): t = f"{so}.{os.getpid()}"; subprocess.run(["gcc", "-O3", "-march=native", "-ffast-math", "-fopenmp", "-shared", "-fPIC", src, "-o", t, "-lm"], check=True); os.replace(t, so)
    return so
