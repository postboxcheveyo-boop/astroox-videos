"""Misst, wie schnell Oxi auf diesem Computer rendert. Aufruf: python gpu_test.py BLEND AUSGABE [cpu]"""
import bpy, sys, os, time
blend, out = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]); cpu = 'cpu' in sys.argv[3:]
bpy.ops.wm.open_mainfile(filepath=blend); S = bpy.context.scene; cy = S.cycles; dev = 'Prozessor'
if not cpu:
    pr = bpy.context.preferences.addons['cycles'].preferences; ok = False
    for typ in ('OPTIX', 'CUDA'):
        try:
            pr.compute_device_type = typ; pr.get_devices(); g = [d for d in pr.devices if d.type == typ]
            if not g: continue
            for d in pr.devices: d.use = d.type == typ
            cy.device = 'GPU'
            if typ == 'CUDA': cy.denoising_use_gpu = True
            S.render.resolution_percentage = 25; S.render.filepath = os.path.join(out, 'aufwaermen.png'); S.frame_set(300); bpy.ops.render.render(write_still=True)
            dev = f'{g[0].name} ({typ})'; ok = True; break
        except Exception as e: print('Geht nicht mit', typ, '->', e)
    if not ok: sys.exit('FEHLER: Keine nutzbare NVIDIA-Grafikkarte gefunden. Bitte diese Ausgabe an Claude schicken.')
else: cy.device = 'CPU'
S.render.image_settings.file_format = 'PNG'; S.render.image_settings.color_mode = 'RGBA'; S.render.use_persistent_data = True
def run(name, frames, w, h, spp):
    S.render.resolution_x, S.render.resolution_y, S.render.resolution_percentage = w, h, 100; cy.samples = spp; ts = []
    for i, f in enumerate(frames):
        S.frame_set(f); S.render.filepath = os.path.join(out, name, f'{f:04d}.png'); t = time.time(); bpy.ops.render.render(write_still=True)
        if i: ts.append(time.time()-t)   # erstes Bild zaehlt nicht (Aufwaermen)
        print(f'>>> {name}: Bild {i+1}/{len(frames)}', flush=True)
    return sum(ts)/len(ts)
fr = list(range(0, 686, 14)); a = run('normal', fr[:8] if 'kurz' in sys.argv else fr, 720, 1280, 5); b = None if cpu else run('schoen', fr[::6], 1080, 1920, 64)
z = [f'Geraet: {dev}', f'Normal (wie im Ringe-Video, 720x1280): {a:.2f} s pro Bild = {a*686/60:.0f} Min. fuer 28,6 s Video']
if b: z.append(f'Schoener (1080x1920, feiner gerechnet): {b:.2f} s pro Bild = {b*686/60:.0f} Min. fuer 28,6 s Video')
t = '\n'.join(z); open(os.path.join(out, 'ergebnis.txt'), 'w').write(t+'\n'); print('\n===== ERGEBNIS =====\n'+t+'\n====================')
