import sys,os
os.environ['LAYER']='char';os.chdir('/home/claude')
s=open('scene.py').read();a=s.index('# ---------------- ASTEROIDS');sys.argv=['x','v2/rk','360','360','24','0-23']
exec(s[:s.index('ORANGE = mat')]);exec(s[s.index('def finish('):s.index('def sphere(')]);exec(s[a:s.index('# ---------------- WORLD')])
for o,_,_ in AST:o.hide_render=True
o=AST[5][0];o.hide_render=False;o.scale=(1,.8,.9);o.location=(0,0,0)
def L_(e,c,d):
    q=bpy.data.lights.new('s','SUN');q.energy=e;q.color=c;k=bpy.data.objects.new('s',q);C.objects.link(k);k.rotation_euler=(-Vector(d)).to_track_quat('-Z','Y').to_euler()
L_(5,(1,.93,.82),(-6,-4,4));L_(.5,(.4,.6,1),(5,2,1))
cd=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',cd);C.objects.link(cam);S.camera=cam;cam.location=(0,-6,0);cam.rotation_euler=(math.pi/2,0,0);cd.type='ORTHO';cd.ortho_scale=2.9
r=S.render;r.engine='CYCLES';S.cycles.samples=16;S.cycles.use_denoising=True;r.film_transparent=True;r.resolution_x=r.resolution_y=360;r.image_settings.file_format='PNG';r.image_settings.color_mode='RGBA'
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
for f in range(24):
    o.rotation_euler=(2*math.pi*f/24,.5,.3);r.filepath=f'/home/claude/v2/rk/{f:04d}.png';bpy.ops.render.render(write_still=True)
