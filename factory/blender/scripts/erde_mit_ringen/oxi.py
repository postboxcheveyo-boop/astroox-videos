"""python3 oxi.py OUT SPP f1,f2|a-b  -> RGBA 720x1280, nur Oxi (+Schneehügel in Szene 2)"""
import sys,os,json,math
out,SPP,fr=sys.argv[1],int(sys.argv[2]),sys.argv[3]
os.environ['LAYER']='char'; os.chdir('/home/claude')
src=open('scene.py').read(); src=src[:src.index('# ---------------- SATURN')]
T0=json.load(open('v2/timing.json')); 
sys.argv=['x','v2/'+out,'720','1280',str(SPP),fr]
exec(src)
ST=T0['ST']; MO=T0['mouth']
for q_ in(-1,1):sphere(.168,ORANGE,body,(q_*.36,0,.3),seg=40)
# offene Augen
OPEN=[sphere(1,BLUE,head,(0,0,0),(.05,.02,.085),32) for _ in range(2)]
def face2(wide,blink,mo,smile=0,O=0):
    face(1,0 if wide>.5 else blink,max(mo,0) if mo>.04 else smile*.2)
    for i,sx in enumerate((-1,1)):
        p=onv(sx*.19,.045); OPEN[i].location=p; w=wide>.5
        OPEN[i].scale=(.056,.02,.092*(1-.9*blink)) if w else (.0001,)*3
        hid=.0001 if w else 1
        EYES[i].scale=(hid,)*3 if w else (1,1,1)
        for o in TIPS[i]:
            if w:o.scale=(.0001,)*3
    if O>.3 and mo<.3:  # rundes Staun-Mündchen
        face_o(.045+.03*O)
    elif SAD[0]>.5 and mo<.35:face_sad()
SAD=[0]
def face_sad():
    n=20;v=[]
    for k in range(n+1):
        u=-1+2*k/n;x,y,z=onv(.085*u,-.15+.04*(1-u*u));v.append((x,y-.018,z))
    for k in range(n+1):
        u=-1+2*k/n;x,y,z=onv(.085*u,-.178+.04*(1-u*u));v.append((x,y-.018,z))
    me=MOUTH.data;me.clear_geometry();me.from_pydata(v,[],[(k,k+1,n+2+k,n+1+k) for k in range(n)]);me.update()
def face_o(r):
    n=28;v=[onv(0,-.13)]+[onv(r*math.cos(2*math.pi*k/n),-.13+1.25*r*math.sin(2*math.pi*k/n)) for k in range(n)]
    v=[(x,y-.018,z) for x,y,z in v]; me=MOUTH.data; me.clear_geometry(); me.from_pydata(v,[],[(0,k+1,(k+1)%n+1) for k in range(n)]); me.update()
# Umgebung (nur Spiegelungen/Fülllicht)
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;n=w.node_tree.nodes;l=w.node_tree.links;bg=n['Background']
im=n.new('ShaderNodeTexEnvironment');im.image=bpy.data.images.load(os.path.abspath('sky.exr'));l.new(im.outputs[0],bg.inputs[0])
def light(kind,loc,size=1):
    d=bpy.data.lights.new(kind,kind)
    if kind=='SUN':d.angle=math.radians(1.5)
    else:d.size=size
    o=bpy.data.objects.new(kind,d);C.objects.link(o);return o
KEY,COOL,WARM,FILL=light('SUN',0),light('AREA',0,4),light('AREA',0,2.5),light('AREA',0,1.4)
def setl(o,e,col,loc,tgt=(0,0,0)): o.data.energy=e;o.data.color=srgb(col)[:3];o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
# Schneehügel
snow=mat('snow','eef4ff',.8,bump=.12)
bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=96,ring_count=48);HILL=bpy.context.object
from mathutils import noise as nz_
for vv in HILL.data.vertices: vv.co*=1+.035*nz_.noise(vv.co*2.6)
finish(HILL,snow,None,(0,0,0));HILL.scale=(6,4,2.2)
cd=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',cd);C.objects.link(cam);S.camera=cam;cd.sensor_fit='VERTICAL';cd.sensor_height=24;cd.lens=34
cam.location=(0,-10,0);cam.rotation_euler=(math.pi/2,0,0)
def ss(a,b,x):x=min(1,max(0,(x-a)/(b-a)));return x*x*(3-2*x)
def back(a,b,x):
    x=min(1,max(0,(x-a)/(b-a)));c=1.5;return 1+(c+1)*(x-1)**3+c*(x-1)**2
def mix(a,b,k):return tuple(p+(q-p)*k for p,q in zip(a,b))
sn=math.sin
def P(name,t):
    z=.05*sn(t*2.3);g=.06*sn(t*6.5);w1=sn(t*9.5);q=.022*sn(t*46)
    D={'down':((-.68,-.05,-.02+z),(-.80,-.18,-.38+z),(.70,-.05,.02-z),(.84,-.18,-.33-z)),
    'wave':((-.68,-.05,-.02+z),(-.80,-.18,-.38+z),(.80,-.08,.36),(1.04+.15*w1,-.14,.84)),
    'point':((-.68,-.08,0+z),(-.72,-.36,-.26+z),(.78,.02,.42),(1.08,.12,.86+g*.4)),
    'pointL':((-.78,.02,.42),(-1.08,.12,.86+g*.4),(.68,-.08,0+z),(.72,-.36,-.26+z)),
    'up':((-.80,-.08,.40),(-1.02,-.18,.92+g),(.80,-.08,.40),(1.02,-.18,.92-g)),
    'talk':((-.68,-.24,.02),(-.66,-.60,.22+g),(.68,-.24,.02),(.70,-.58,.18-g)),
    'hug':((-.60,-.30,-.02+q),(-.12,-.66,.10+q),(.60,-.30,-.02-q),(.14,-.62,-.02-q)),
    'shock':((-.78,-.16,.30),(-.80,-.44,.74+g*.4),(.78,-.16,.30),(.80,-.44,.74-g*.4)),
    'sad':((-.62,-.10,-.06),(-.58,-.24,-.44),(.62,-.10,-.06),(.58,-.24,-.44)),
    'fly':((-.60,.12,.0),(-.70,.34,-.30),(.76,-.16,.40),(.86,-.52,.66))}
    return D[name]
def arms(keys,t):  # [(t,name)]
    cur=P(keys[0][1],t)
    for tk,nm in keys[1:]:
        k=back(tk,tk+.36,t)
        if t>tk:cur=tuple(mix(a,b,k) for a,b in zip(cur,P(nm,t)))
    arm(0,cur[0],cur[1]);arm(1,cur[2],cur[3])
CUT=[0,92,253,388,564,686]
def blinkf(t,L):return max(max(0,1-abs(t-b)/.085) for b in L)
def pose(f):
    t=f/24;sc=max(i for i in range(5) if f>=CUT[i]);u=t-CUT[sc]/24;mo=MO[f];HILL.hide_render=sc!=1
    B=blinkf(t,(1.1,3.2,5.6,9.9,12.3,14.0,17.0,19.1,22.0,25.2,27.4))
    SAD[0]=0;bob=sn(t*2.1);fl=.45;wide=O=smile=0;rot=[2*sn(t*1.7),3.5*sn(t*1.1),5*sn(t*.9)];hd=[3*sn(t*1.9),5*sn(t*1.25),4*sn(t*1.05)];lk=.08*sn(t*2.2);ks=0;tuck=0
    setl(FILL,25,'ffffff',(-1.5,-6,2));bg.inputs[1].default_value=.5
    if sc==0:   # fliegt vorne vorbei, Ring entsteht
        e=back(-.35,.75,t);pos=[-.62+(-2.2)*(1-e)+.05*sn(t*1.3),.4,-1.72-.9*(1-e)+.07*bob];z=.92
        r=ss(1.55,1.85,t);rot[2]+=16+16*r;rot[0]+=8*(1-e);hd[2]+=14*r;hd[0]-=13*r;hd[1]+=20*(1-e);wide=r;O=r;fl+=1.2*(1-e)
        arms([(0,'fly'),(.55,'wave'),(1.6,'point')],t)
        setl(KEY,4.6,'fff1dc',(-9,-6,5));setl(COOL,130,'5f8dff',(1,4,4));setl(WARM,120,'ff9a55',(4,2,-1))
    elif sc==1: # Alpen
        jump=max(0,sn((t-8.0)*9.2))*ss(7.95,8.1,t)*(1-ss(9.9,10.3,t))
        pos=[.52,0,-1.42+.42*jump];z=.88;fl=0
        r=1-ss(7.75,8.05,t);rot=[-3*r+2*sn(t*1.3),2*sn(t*1.1),-26*r+8+3*sn(t*.9)];hd=[-20*r+2*sn(t*1.6)-4*mo,6*sn(t*1.2)-6*r,-28*r+3*sn(t)]
        wide=1 if 4.3<t<8.25 else 0;O=1 if 5.4<t<8 else 0
        arms([(0,'down'),(4.35,'pointL'),(5.9,'shock'),(7.98,'up')],t);tuck=.5*jump;lk*=.2
        setl(KEY,3.6,'ff9a5c',(8,2.5,2.4));setl(COOL,170,'7f9dff',(-4,-5,4));setl(WARM,190,'ffe2b8',(-1,5,4));setl(FILL,130,'dfe4ff',(-2,-7,3));bg.inputs[1].default_value=1.1
        HILL.location=(.9,.3,-1.42-.88*1.24-2.13)
    elif sc==2: # Schatten + Kälte
        k=ss(11.9,12.7,t);c=ss(14.55,14.85,t);sh=.012*sn(t*52)*c
        pos=[-.58+sh+.04*sn(t*1.2),0,-1.62+.06*bob];z=.98
        r=ss(11.3,11.7,t)*(1-ss(13.9,14.3,t));rot[2]+=20*r+4;hd[2]+=16*r;hd[0]+=-12*r+9*c;hd[1]+=sn(t*50)*1.6*c;wide=1 if 11.3<t<14.6 else 0;O=.8*c
        if c>.5:wide=1
        arms([(0,'talk'),(11.35,'point'),(13.95,'down'),(14.5,'hug')],t);tuck=.25*c
        setl(KEY,4.4*(1-.72*k),'fff1dc',(-9,-6,1.5));setl(COOL,130+170*k,'5f8dff',(3,-4,4));setl(WARM,100*(1-.9*k),'ff9a55',(4,2,-1));setl(FILL,25+10*k,'bcd2ff',(-1.5,-6,2))
    elif sc==3: # Asteroid
        pos=[.72+.05*sn(t*1.2),.6,-1.80+.07*bob];z=.80
        hit=ss(18.95,19.1,t);duck=hit*(1-ss(19.6,20.1,t));r=1-ss(22.9,23.2,t)*.6
        rot[2]+=-24*r+2;hd[2]+=-20*r;hd[0]+=-13*r+16*duck;rot[0]+=8*duck;pos[2]-=.16*duck
        wide=1 if t>17.5 else 0;O=1 if 18.9<t<21.5 or t>22.6 else 0
        arms([(0,'talk'),(17.45,'pointL'),(18.9,'shock'),(20.3,'pointL'),(22.5,'shock')],t)
        fl2=math.exp(-max(0,t-19.0)*5)*(t>=19.0)
        setl(KEY,4.4,'fff1dc',(-9,-6,4));setl(COOL,130,'5f8dff',(3,3,4));setl(WARM,100+1500*fl2,'ffb070',(-3,3.5,4))
    else:       # Nahaufnahme, Frage
        e=back(23.42,23.75,t);pos=[-.04+.03*sn(t*1.2),-2.6,-.92+.05*bob-.25*(1-e)];z=1.0
        s1=ss(23.55,23.7,t)*(1-ss(24.45,24.7,t));sd=ss(24.5,24.75,t)*(1-ss(25.8,26.0,t));q=ss(25.95,26.15,t)
        rot[2]=4*sn(t*.9);rot[0]=2*sn(t*1.7);hd=[-4*s1+15*sd-3*q-3*mo,(3+9*sd)*sn(t*1.4)+9*q*sn((t-26)*2.4),4*sn(t)]
        pos[2]+=.10*s1-.08*sd;wide=1 if t<26.9 else 0;O=s1;B=max(B,.5*sd);smile=0;SAD[0]=sd
        arms([(0,'shock'),(24.5,'sad'),(25.95,'talk'),(26.75,'up'),(27.75,'wave')],t)
        setl(KEY,4.4,'fff1dc',(-9,-8,5));setl(COOL,150,'5f8dff',(3,3,4));setl(WARM,150,'ff9a55',(4,1,-1));setl(FILL,40,'ffffff',(-1.5,-8,1.5))
    root.location=pos;root.scale=(z,)*3;root.rotation_euler=[math.radians(a) for a in rot];head.rotation_euler=[math.radians(a) for a in hd]
    sq=1+.012*sn(t*3.2);body.scale=(1/sq**.5,1/sq**.5,sq)
    ant.rotation_euler=(math.radians(9*sn(t*5.3)),math.radians(8*sn(t*4.4)),0)
    face2(wide,B,mo,smile,O)
    ft=-1.10+.22*tuck
    leg(0,(-.25,-.12-lk-.16*tuck,-.80),(-.27,.06+lk,ft),.15+lk*2+.3*tuck);leg(1,(.25,-.12+lk-.16*tuck,-.80),(.27,.06-lk,ft),.15-lk*2+.3*tuck)
    for i,o in enumerate(FL):o.hide_render=fl==0;o.scale=(1,1,(1.4+2.2*fl)*(1+.18*sn(f*2.7+i*2)));o.location.z=-.55-.09*fl
    return sc,z,pos
r=S.render;r.engine='CYCLES';cy=S.cycles;cy.device='CPU';cy.samples=SPP;cy.use_adaptive_sampling=True;cy.adaptive_threshold=.05
cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.max_bounces=3;cy.diffuse_bounces=1;cy.glossy_bounces=2;cy.caustics_reflective=cy.caustics_refractive=False;cy.sample_clamp_indirect=3;cy.blur_glossy=1
r.resolution_x,r.resolution_y,r.resolution_percentage=720,1280,100;r.use_persistent_data=True;r.film_transparent=True
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.2
r.image_settings.file_format='PNG';r.image_settings.compression=10;r.image_settings.color_mode='RGBA'
r.use_border=True;r.use_crop_to_border=False
os.makedirs('v2/'+out.replace('v2/',''),exist_ok=True);import time
from bpy_extras.object_utils import world_to_camera_view as w2c
for f in frames:
    p=f'/home/claude/v2/{sys.argv[1][3:]}/{f:04d}.png'
    if os.path.exists(p) and '-' in fr:continue
    t0=time.time();S.frame_set(f);sc,z,pos=pose(f);bpy.context.view_layer.update()
    pts=[w2c(S,cam,root.matrix_world@Vector((x,y,zz))) for x in(-1.35,1.35) for y in(-.7,.7) for zz in(-1.65,2.4)]
    a,b,c_,d_=min(q.x for q in pts),max(q.x for q in pts),min(q.y for q in pts),max(q.y for q in pts)
    if sc==1:a,b,c_=0,1,0
    r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=max(0,a),min(1,b),max(0,c_),min(1,d_)
    r.filepath=p;bpy.ops.render.render(write_still=True);print('T',f,round(time.time()-t0,1),flush=True)
