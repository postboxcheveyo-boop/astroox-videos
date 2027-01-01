// dino-spawn «glas»: die Kamera faellt mit einer gluehenden Glasperle aus den Wolken, bis sie Oxi auf den Kopf trifft; danach Fahrt um Oxi im Glasregen
import {THREE,V,cl,ss,lerp,back,rng,phys,himmel,umgebung,teil,oxi,gesicht,ARM,mischArm,schein,wolke,wiese,wort,ground,start} from '../buehne.js';
const {sin,cos,PI,max,min,abs,exp}=Math,O={},HOCH=40,KOPF=3.95,NR=420;let X,A;
const klein=(o,h)=>{const b=new THREE.Box3().setFromObject(o),s=b.getSize(V(0,0,0));const g=new THREE.Group();o.position.sub(V((b.min.x+b.max.x)/2,(b.min.y+b.max.y)/2,b.min.z));g.add(o);g.scale.setScalar(h/s.z);return g};
const steht=(g,x,y,rz=0)=>{g.position.set(x,y,ground(x,y)-.05);g.rotation.z=rz;return g};
const SZENE={
  schnell:t=>A&&t>A[0]-.9&&t<A[0]+.25,
  async bau(B){const s=B.scene;A=[1,2,3].map(i=>B.h('aua',i)+.06);O.a=A;
   s.add(himmel([[67,58,88],[236,163,110]],undefined,.22));s.environment=umgebung('space');s.environmentIntensity=.75;s.fog=new THREE.Fog(new THREE.Color(.62,.27,.13),38,120);
   s.add(O.w=wiese());O.w.children.filter(c=>c.isMesh&&!c.isInstancedMesh&&c.position.z>8).forEach(c=>c.visible=false);
   const gr=O.w.children.find(c=>c.isInstancedMesh),n=5200,im=new THREE.InstancedMesh(gr.geometry,gr.material,n),M=new THREE.Matrix4(),q=new THREE.Quaternion(),E=new THREE.Euler(),r=rng(77),c=new THREE.Color();
   for(let i=0;i<n;i++){const x=(r()-.5)*7.6,y=(r()-.5)*4,h=.26+.28*r();E.set((r()-.5)*.35,(r()-.5)*.35,r()*6.28);q.setFromEuler(E);M.compose(V(x,y,ground(x,y)-.02),q,V(1.3,h,h));im.setMatrixAt(i,M);gr.getColorAt(i*7,c);im.setColorAt(i,c)}im.receiveShadow=true;im.frustumCulled=false;O.w.add(im);
   let tr,tk,pa;[X,tr,tk,pa,O.gl,O.au]=await Promise.all([oxi(),teil('trex_gross'),teil('trike'),teil('baumfarn'),wort('w_glas'),wort('w_aua')]);s.add(X.g,O.gl,O.au);
   O.tk=steht(klein(tk,2.5),4.1,3.6,.25);O.tr=steht(klein(tr,5.4),-5.6,10.5,2.7);s.add(O.tk,O.tr);
   const p0=klein(pa,1);O.pa=[[-5.2,3.8,5.2],[6.8,8,6.2],[-10,13,6.5],[1.2,15,5.6],[11,15,7],[-7.5,-3,5],[9,-1,5.4],[-13,5,6]].map(([x,y,h],i)=>{const g=p0.clone();g.scale.setScalar(p0.scale.x*h);steht(g,x,y,i*1.3);s.add(g);return g});
   // Wolken, durch die die Kamera faellt
   const wm=phys('#f3c7ab',{roughness:.95,emissive:'#9a4a3a',emissiveIntensity:.22});O.wo=[[-5,7,34,1.7],[5,9,30,1.9],[-3,13,25,2.3],[6,3,22,1.4],[-6.5,4,18,1.5],[2,16,16,2.4],[9,12,38,2.3],[-9,14,40,2.4],[0,20,33,3]].map((w,i)=>{const o=wolke(60+i,wm);o.position.set(w[0],w[1],w[2]);o.scale.setScalar(w[3]);o.x0=w[0];s.add(o);return o});
   // Glas: bernsteinfarben, innen gluehend
   const gm=new THREE.MeshPhysicalMaterial({color:'#b8620c',roughness:.06,clearcoat:1,clearcoatRoughness:.02,emissive:'#ff8a10',emissiveIntensity:.5,envMapIntensity:2.2}),kg=new THREE.SphereGeometry(1,24,18);
   O.re=new THREE.InstancedMesh(kg,gm,NR);O.re.frustumCulled=false;O.re.castShadow=true;s.add(O.re);
   const tg=new THREE.ConeGeometry(.8,1,10,8,true);tg.rotateX(PI/2);tg.translate(0,0,.5);const col=[],tp=tg.attributes.position;for(let i=0;i<tp.count;i++){const k=(1-tp.getZ(i))**1.4;col.push(2.6,.85+.5*k,.10+.15*k,.8*k)}tg.setAttribute('color',new THREE.Float32BufferAttribute(col,4));
   const tm=new THREE.MeshBasicMaterial({vertexColors:true,transparent:true,depthWrite:false,fog:false,toneMapped:false});O.sp=new THREE.InstancedMesh(tg,tm,NR);O.sp.frustumCulled=false;s.add(O.sp);
   O.R=[];const z=rng(5);while(O.R.length<NR){const x=(z()-.5)*26,y=-9+z()*27;if(Math.hypot(x,y)<1.5)continue;O.R.push({x,y,v:10+4*z(),ph:z(),s:.07+.13*z()**2,w:z()*6.28,d:(z()-.5)*2})}
   // drei Treffer auf Oxis Kopf
   O.T=A.map((a,i)=>{const g=new THREE.Group(),k=new THREE.Mesh(new THREE.SphereGeometry(1,56,40),new THREE.MeshPhysicalMaterial({color:'#ff9a2a',roughness:.03,clearcoat:1,clearcoatRoughness:.01,transparent:true,opacity:.5,envMapIntensity:3,emissive:'#ff6a08',emissiveIntensity:.35,depthWrite:false})),ki=new THREE.Mesh(new THREE.SphereGeometry(.62,32,24),new THREE.MeshPhysicalMaterial({color:'#ffb030',roughness:.3,emissive:'#ff9a18',emissiveIntensity:1.5})),bl=[[.3,-.55,.45,.10],[-.42,-.5,-.25,.07],[.1,-.75,-.3,.05]].map(b=>{const m=new THREE.Mesh(new THREE.SphereGeometry(b[3],14,10),new THREE.MeshBasicMaterial({color:new THREE.Color(1.6,1.3,.8)}));m.position.set(b[0],b[1],b[2]);return m}),sw=new THREE.Mesh(tg,tm);k.castShadow=true;ki.castShadow=true;g.add(ki,...bl,k,sw);sw.scale.set(.95,.95,6.5);sw.position.z=.55;sw.renderOrder=-1;const h=schein('#ff7a20',5.2,.55);g.add(h);g.k=k;g.h=h;g.sw=sw;g.scale.setScalar(i?.27:.36);s.add(g);return g});
   const im2=phys('#ffd070',{roughness:.1,clearcoat:1,emissive:'#ff8a10',emissiveIntensity:.9}),f=rng(9);O.fu=[];A.forEach((a,i)=>{for(let j=0;j<14;j++){const m=new THREE.Mesh(kg,im2);m.a=a;m.v=V(cos(j*.449*2)*(1.5+1.6*f()),sin(j*.9)*(1.5+1.3*f()),2.2+2.4*f());m.s=.05+.06*f();s.add(m);O.fu.push(m)}});
   // Herzen wie in den anderen Szenen
   const hs=new THREE.Shape();hs.moveTo(0,-.5);hs.bezierCurveTo(-.25,-.28,-.56,-.06,-.56,.2);hs.bezierCurveTo(-.56,.55,-.12,.58,0,.28);hs.bezierCurveTo(.12,.58,.56,.55,.56,.2);hs.bezierCurveTo(.56,-.06,.25,-.28,0,-.5);const hg=new THREE.ExtrudeGeometry(hs,{depth:.12,bevelEnabled:true,bevelSize:.09,bevelThickness:.14,bevelSegments:8,curveSegments:24});hg.translate(0,0,-.06);hg.rotateX(PI/2);const voll=phys('#ff2f55',{roughness:.16,clearcoat:1,emissive:'#ff2040',emissiveIntensity:.25}),dunkel=phys('#3a1420',{roughness:.5});O.he=[...Array(5)].map((_,i)=>{const g=new THREE.Mesh(hg,voll),d=new THREE.Mesh(hg,dunkel),G=new THREE.Group();G.add(g,d);G.v=g;G.d=d;s.add(G);return G});[...O.he,O.gl,O.au].forEach(o=>o.traverse(m=>{m.castShadow=m.receiveShadow=false}));[O.gl,O.au].forEach(o=>o.traverse(m=>{if(m.isMesh&&m.material.emissive){m.material.emissive.copy(m.material.color);m.material.emissiveIntensity=.38}}));
   B.sonne.color.set('#ffb277');B.sonne.intensity=3.1;B.dom.color.set('#c9a0b8');B.domLicht=1.25;B.kalt.intensity=1.5;B.warm.intensity=2.6},
  bild(t,B,erst){const {cam}=B,t0=B.t0,fall=cl((t-t0)/(A[0]-t0)),zP=lerp(HOCH,KOPF,.55*fall+.45*fall**2.4);O.w.lebt(t,0);O.wo.forEach((o,i)=>{o.position.x=o.x0+.25*sin(t*.6+i)});
   // Regen
   const M=new THREE.Matrix4(),Q=new THREE.Quaternion();O.R.forEach((p,i)=>{const H=46,d=H/p.v,per=d+.62,e=((t/per+p.ph)%1)*per,g=ground(p.x,p.y)+p.s;let x=p.x,y=p.y,z;
    if(e<d){z=g+H-p.v*e;M.compose(V(x,y,z),Q,V(p.s*.95,p.s*.95,.7+p.v*.11*(1+p.s*3)));O.sp.setMatrixAt(i,M)}else{const u=e-d;z=g+max(0,3.1*u-5*u*u);x+=p.d*u;M.makeScale(0,0,0);O.sp.setMatrixAt(i,M)}
    M.compose(V(x,y,z),Q,V(p.s,p.s,p.s));O.re.setMatrixAt(i,M)});O.re.instanceMatrix.needsUpdate=O.sp.instanceMatrix.needsUpdate=true;
   // Treffer
   const tref=A.map(a=>t>a?exp(-(t-a)*6.5):0),hit=max(...tref);O.T.forEach((g,i)=>{const u=t-A[i],s=i%2?-1:1;g.visible=i==0?u<1.3:u>-.9&&u<1.3;if(u<0)g.position.set(0,-.1,i?KOPF-15*u:zP);else{const z=KOPF+3.6*u-6.5*u*u;g.position.set(s*3.1*u,-.1-1.5*u,max(ground(s*3.1*u,-1.5*u)+.3,z))}g.sw.visible=u<0;g.h.material.opacity=u<0?1:max(0,1-u*2);g.k.rotation.y=t*2});
   O.fu.forEach(m=>{const u=t-m.a;m.visible=u>0&&u<.75;if(m.visible){m.position.set(m.v.x*u,-.1+m.v.y*u,KOPF+m.v.z*u-5.2*u*u);m.scale.setScalar(m.s*(1-u/.75))}});
   // Oxi
   const w=sin(t*8),sq=hit*cos((t-A[tref.indexOf(hit)])*20)*(hit>0),schutz=ss(A[0]+.05,A[0]+.25,t),zap=hit>.02?sin(t*50)*.03*hit:0,duck=.35*schutz+.5*hit;
   X.root.position.set(zap,0,1.24-.26*duck);X.root.rotation.set(.08*schutz,.05*sin(t*7)*schutz,.10*sin(t*3)*schutz);X.body.scale.z=1-.10*sq;X.head.rotation.set(t<A[0]?-.45:.22*hit+.06,.16*sin(t*9)*schutz,.10*sin(t*2.2));X.ant.rotation.set(.3*hit*sin(t*40),.25*sin(t*9),0);X.g.updateMatrixWorld(true);
   const arm=[],fu=[];for(const i of[0,1]){const s=i?1:-1;arm.push(mischArm(ARM.schreck(s,w),[V(s*.60,-.30,1.16+.05*w),V(s*.92,-.15,.52)],schutz));fu.push(X.welt(V(s*.36+zap,.02+.10*s*sin(t*9)*schutz,+.03+.12*max(0,s*sin(t*9))*schutz)))}X.glieder(arm,fu,duck);
   O.tk.position.z=ground(4.1,3.6)-.05+.07*abs(sin(t*6));O.tk.rotation.y=.03*sin(t*6);O.tr.rotation.y=.02*sin(t*3);O.pa.forEach((g,i)=>{g.rotation.x=.03*sin(t*1.4+i)});
   // Kamera: mit der Perle hinunter, dann um Oxi herum
   const u0=(t-t0)/(A[0]-t0),k=ss(.80,1.02,u0),ho=ss(.25,.72,fall),e=cl((t-A[0])/(B.t1-A[0])),an=lerp(-.30,.42,ss(0,1,e)*.9+.1*e),ra=lerp(16.6,14.6,e);const c1=V(1.3+1.6*sin(fall*2.2),-7.2-6.2*ho,zP+2.6+5.6*ho),l1=V(0,0,zP-.55-4.3*ho);
   const c2=V(ra*sin(an),-ra*cos(an),2.6-.9*e),l2=V(0,0,.72);cam.position.copy(c1).lerp(c2,k);const sh=.12*hit;cam.position.x+=sh*sin(t*77);cam.position.z+=sh*cos(t*91);cam.up.set(.10*sin(fall*PI)*(1-k),0,1);cam.fov=36+10*(1-k);cam.lookAt(l1.lerp(l2,k));cam.updateMatrixWorld(true);
   // Schrift und Herzen haengen vor der Kamera
   const D=4,ft=2*D*Math.tan(cam.fov*PI/360),HQ=cam.quaternion.clone().multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(-PI/2,0,0))),vor=(o,x,y,g)=>{o.position.copy(cam.localToWorld(V(x*ft,(.5-y)*ft,-D)));o.quaternion.copy(HQ);o.scale.setScalar(g*ft)};
   O.gl.zeig(t,B.h('glas')-.05,B.h('geschmolzenes')+.55,V(0,0,0),1,cam);if(O.gl.visible)vor(O.gl,0,.185,.140);O.au.zeig(t,A[0]-.05,99,V(0,0,0),1,cam);if(O.au.visible)vor(O.au,0,.185,.155*(1+.12*hit));
   O.he.forEach((g,i)=>{const voll=i<2||(i==2&&t<A[0]+.12);g.v.visible=voll;g.d.visible=!voll;const a=t-A[0],p=i==2&&a>0?1+.5*exp(-a*7):1;vor(g,(i-2)*.048,.097,.034*p)});
   if(erst)gesicht(t<A[0]?'wow':hit>.07?'strain':t<A[2]?'wow':'sad',t<A[0]?B.mund(t):hit>.07?min(.1,B.mund(t)):t<A[2]?min(.2,B.mund(t)):0,B.blinzeln(t))}
};
start(SZENE);
