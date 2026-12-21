import bpy,sys,math,numpy as np
from mathutils import Vector,noise
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; C=S.collection
nx,ny=520,360
def h(x,y):
    p=Vector((x*.13+7.3,y*.13+4.1,0)); r=noise.ridged_multi_fractal(p,.95,2.1,7,1.0,2.2,noise_basis='PERLIN_ORIGINAL')
    env=min(1,max(0,(y-7)/9)); near=.25*noise.noise(Vector((x*.12,y*.12,5)))
    return max(0,(r-.35))*3.3*env*(.75+.5*noise.noise(Vector((x*.07,9,2))))+near*(1-env)*1.2
v=[];f=[]
for j in range(ny):
    y=4+j/ny*26
    for i in range(nx): x=(i/(nx-1)-.5)*(16+y*1.5); v.append((x,y,h(x,y)))
for j in range(ny-1):
    for i in range(nx-1): a=j*nx+i; f.append((a,a+1,a+nx+1,a+nx))
me=bpy.data.meshes.new('t');me.from_pydata(v,[],f);o=bpy.data.objects.new('t',me);C.objects.link(o);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
m=bpy.data.materials.new('m');m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF'];b.inputs['Roughness'].default_value=.75
g=n.new('ShaderNodeNewGeometry');s=n.new('ShaderNodeSeparateXYZ');l.new(g.outputs['Normal'],s.inputs[0]);t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=2.5;t.inputs['Detail'].default_value=8;tc=n.new('ShaderNodeTexCoord');l.new(tc.outputs['Object'],t.inputs['Vector'])
a=n.new('ShaderNodeMath');a.operation='MULTIPLY_ADD';a.inputs[1].default_value=.35;l.new(t.outputs[0],a.inputs[0]);l.new(s.outputs['Z'],a.inputs[2])
r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.80;r.color_ramp.elements[0].color=(.045,.05,.075,1);r.color_ramp.elements[1].position=.97;r.color_ramp.elements[1].color=(.86,.9,1,1);l.new(a.outputs[0],r.inputs[0]);l.new(r.outputs[0],b.inputs['Base Color'])
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.13,.2,.55,1);w.node_tree.nodes['Background'].inputs[1].default_value=.4
def sun(e,c,d,an):
    q=bpy.data.lights.new('s','SUN');q.energy=e;q.color=c;q.angle=math.radians(an);k=bpy.data.objects.new('s',q);C.objects.link(k);k.rotation_euler=(-Vector(d)).to_track_quat('-Z','Y').to_euler()
sun(4.2,(1,.45,.2),(8,-1.5,2.0),3); sun(.25,(.75,.8,1),(0,3,8),30)
cd=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',cd);C.objects.link(cam);S.camera=cam;cd.sensor_fit='HORIZONTAL';cd.angle=math.radians(62);cam.location=(0,0,2.2);cam.rotation_euler=(math.radians(88),0,0)
R=S.render;R.engine='CYCLES';S.cycles.samples=48;S.cycles.use_denoising=True;S.cycles.max_bounces=3;R.film_transparent=True;R.resolution_x,R.resolution_y=1300,1300;R.image_settings.file_format='PNG';R.image_settings.color_mode='RGBA';S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=-.1
R.filepath='/home/claude/v2/terr.png';bpy.ops.render.render(write_still=True)
