// Three.js-Buehne der astroox-Fabrik: echte 3D-Hoehepunkte (Kamerafahrten, Stuerze) fuer 1-2 Stellen pro Video. Anleitung: README.md
// Achsen wie in Blender: x rechts, y nach hinten, z oben. Oxi schaut nach -y, die Kamera steht bei y < 0.
import * as THREE from 'three';
import {GLTFLoader} from 'three/examples/jsm/loaders/GLTFLoader.js';
import {mergeGeometries} from 'three/examples/jsm/utils/BufferGeometryUtils.js';
THREE.Object3D.DEFAULT_UP.set(0,0,1);
export {THREE,mergeGeometries};
export const V=(x,y,z)=>new THREE.Vector3(x,y,z); const {sin,cos,PI,max,min,abs,exp,hypot,sqrt}=Math;
export const cl=(x,a=0,b=1)=>min(b,max(a,x)), ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)}, lerp=(a,b,k)=>a+(b-a)*k;
export const back=x=>{x=cl(x);const c=1.9;return 1+(c+1)*(x-1)**3+c*(x-1)**2};
export const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const hal=(i,b)=>{let f=1,r=0;while(i>0){f/=b;r+=f*(i%b);i=Math.floor(i/b)}return r};
// Requisiten sind im alten Weg ohne AgX gerendert, also kraeftiger: Farbe vorher saettigen (Oxi bleibt, wie er ist)
export const satt=(c,p=1.12)=>{const q=new THREE.Color(c),m=Math.max(q.r,q.g,q.b,1e-4);return q.setRGB(m*(q.r/m)**p,m*(q.g/m)**p,m*(q.b/m)**p)};
export const phys=(c,o={})=>new THREE.MeshPhysicalMaterial({color:satt(c),roughness:.5,...o});
let R;

// ---------- Farbentwicklung: Mischung aus AgX (so ist Oxi gerendert) und neutral (so sind die Requisiten gerendert), dazu die Umkehrung fuer genaue Himmelsfarben
const KON=1.16, SAT=1.0, NEU=.62, EXP=1.0;
const mul=(m,c)=>[0,1,2].map(i=>m[i]*c[0]+m[i+3]*c[1]+m[i+6]*c[2]);
const M1=[.6274,.0691,.0164,.3293,.9195,.0880,.0433,.0113,.8956],M2=[.856627153315983,.137318972929847,.11189821299995,.0951212405381588,.761241990602591,.0767994186031903,.0482516061458583,.101439036467562,.811302368396859],M3=[1.1271005818144368,-.1413297634984383,-.14132976349843826,-.11060664309660323,1.157823702216272,-.11060664309660294,-.016493938717834573,-.016493938717834257,1.2519364065950405],M4=[1.6605,-.1246,-.0182,-.5876,1.1329,-.1006,-.0728,-.0083,1.1187];
function neutral(c){const s=.76,x=min(...c),o=x<.08?x-6.25*x*x:.04;c=c.map(q=>q-o);const p=max(...c);if(p<s)return c;const e=1-s,n=1-e*e/(p+e-s),g=1-1/(.15*(p-n)+1);return c.map(q=>lerp(q*n/p,n,g))}
function agx(c){const c0=neutral(c);c=mul(M2,mul(M1,c)).map(x=>{x=cl((Math.log2(max(x,1e-10))+12.47393)/16.5);const a=x*x,b=a*a;return 15.5*b*a-40.14*b*x+31.96*b-6.868*a*x+.4298*a+.1191*x-.00232});c=mul(M4,mul(M3,c).map(x=>max(0,x)**2.2)).map(x=>cl(x));
  c=c.map((x,i)=>lerp(max(0,x)**(1/2.2),cl(c0[i])**(1/2.2),NEU));c=c.map(x=>x<.5?.5*(2*x)**KON:1-.5*(2-2*x)**KON);const g=.21*c[0]+.72*c[1]+.07*c[2];return c.map(x=>cl(g+(x-g)*SAT))}
export function soll(r,g,b){const z=[r,g,b].map(x=>max(.004,x/255));let c=z.map(x=>x**2.2);for(let i=0;i<160;i++){const f=agx(c);c=c.map((x,k)=>cl(x*(z[k]/max(.002,f[k]))**1.1,1e-5,30))}return new THREE.Color(...c)}
const stufen=(o,u)=>[...Array(8)].map((_,i)=>{const k=i/7;return soll(...[0,1,2].map(j=>lerp(u[j],o[j],k)))});

// Himmel: zwei Farbverlaeufe (Anzeigefarben RGB oben/unten), stufenlos gemischt; nebel = Staerke im ersten
export function himmel(a,b=a,nebel=.3){const o=new THREE.Mesh(new THREE.SphereGeometry(300,48,32),new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,uniforms:{A:{value:stufen(...a)},B:{value:stufen(...b)},k:{value:0},sh:{value:0},ne:{value:nebel}},
  vertexShader:`varying vec3 p;void main(){p=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
  fragmentShader:`varying vec3 p;uniform vec3 A[8],B[8];uniform float k,sh,ne;
  float h(vec3 q){return fract(sin(dot(q,vec3(12.9,78.2,37.7)))*43758.5);}
  float n(vec3 q){vec3 i=floor(q),f=fract(q);f=f*f*(3.-2.*f);return mix(mix(mix(h(i),h(i+vec3(1,0,0)),f.x),mix(h(i+vec3(0,1,0)),h(i+vec3(1,1,0)),f.x),f.y),mix(mix(h(i+vec3(0,0,1)),h(i+vec3(1,0,1)),f.x),mix(h(i+vec3(0,1,1)),h(i+vec3(1,1,1)),f.x),f.y),f.z);}
  void main(){float z=clamp((p.z+.22)/.62,0.,1.)*7.;int i=int(min(6.,floor(z)));float f=z-float(i);vec3 a=vec3(0.),b=a;for(int j=0;j<7;j++)if(j==i){a=mix(A[j],A[j+1],f);b=mix(B[j],B[j+1],f);}
   vec3 q=p+vec3(0,0,sh);float c=n(q*3.)*.6+n(q*7.)*.3+n(q*15.)*.1;a*=1.+ne*(smoothstep(.35,.8,c)*2.-.5);gl_FragColor=vec4(mix(a,b,k),1.);}`}));
  o.stand=(k,schub=0)=>{o.material.uniforms.k.value=k;o.material.uniforms.sh.value=schub};return o}
export function sterne(n=900,seed=11,h=1920){const r=rng(seed),sp=[],sc=[];for(let i=0;i<n;i++){const a=r()*2*PI,z=r()*1.5-.5,q=sqrt(max(0,1-min(1,z*z)));sp.push(150*q*cos(a),150*q*sin(a),150*z);const b=.4+2.2*r()**4;sc.push(b,b*(.9+.1*r()),b*(.9+.3*r()))}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(sp,3));g.setAttribute('color',new THREE.Float32BufferAttribute(sc,3));return new THREE.Points(g,new THREE.PointsMaterial({size:h/480,sizeAttenuation:false,vertexColors:true,transparent:true,depthWrite:false}))}
export function umgebung(kind){ // Spiegelungs- und Umgebungslicht aus Softboxen
  const s=new THREE.Scene(), g=new THREE.SphereGeometry(20,32,16), day=kind=='day';
  s.add(new THREE.Mesh(g,new THREE.ShaderMaterial({side:THREE.BackSide,vertexShader:`varying vec3 p;void main(){p=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
   fragmentShader:`varying vec3 p;void main(){vec3 a=${day?'vec3(.10,.24,.06)':'vec3(.10,.05,.14)'},b=${day?'vec3(.45,.68,1.05)':'vec3(.10,.10,.30)'};gl_FragColor=vec4(mix(a,b,smoothstep(-.15,.25,p.z)),1.);}`})));
  const box=(p,w,h,c,i)=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({color:new THREE.Color(c).multiplyScalar(i),side:2}));m.position.set(...p);m.lookAt(0,0,0);s.add(m)};
  box([-9,-7,7],6,6,'#fff1dc',9);box([8,-6,3],2.5,8,'#8fb0ff',day?3:4.5);box([6,9,3],6,5,'#ff9a55',4);box([0,-3,13],8,3,'#ffffff',3);
  const p=new THREE.PMREMGenerator(R);const t=p.fromScene(s,.02).texture;return t;
}

const BASE=()=>window.BASIS||'';
export const teil=n=>new Promise((r,j)=>{const da=g=>{g.scene.traverse(o=>{if(o.isMesh){o.castShadow=o.receiveShadow=true;if(o.material.emissiveIntensity>3)o.castShadow=false;if(n!='oxi'&&!o.material.satt){o.material.color.copy(satt(o.material.color));o.material.satt=1}}});r(g.scene)},P=window.PAKET&&window.PAKET['teile/'+n+'.glb'];
  if(P)new GLTFLoader().parse(Uint8Array.from(atob(P),c=>c.charCodeAt(0)).buffer,'',da,j);else new GLTFLoader().load(BASE()+'teile/'+n+'.glb',da,0,j)});
export const bild=n=>new Promise(r=>{const l=new THREE.TextureLoader();l.setCrossOrigin('anonymous');l.load(window.PAKET?'data:image/jpeg;base64,'+window.PAKET['bilder/'+n]:BASE()+'bilder/'+n,t=>{t.colorSpace='srgb';t.anisotropy=8;r(t)})});
export async function planet(name,ring=false){const g=new THREE.Group(),so=name=='sun'||name.startsWith('stern_'),t=await bild(name+'.jpg'),m=new THREE.Mesh(new THREE.SphereGeometry(1,64,40).rotateX(PI/2),so?new THREE.MeshBasicMaterial({map:t,color:new THREE.Color(2.3,2.3,.6)}):phys('#fff',{map:t,roughness:.6,clearcoat:.35,clearcoatRoughness:.3}));g.m=m;if(!so)m.castShadow=m.receiveShadow=true;else g.add(schein('#ff9a35',4.2,.35));
  if(ring){const rg=new THREE.RingGeometry(1.35,2.3,96,1),c=document.createElement('canvas');c.width=256;c.height=1;const x=c.getContext('2d'),r=rng(3);for(let k=0;k<256;k++){const a=k>150&&k<165?.05:.55+.45*r();x.fillStyle=`rgba(${225-40*r()},${200-40*r()},${160-40*r()},${a})`;x.fillRect(k,0,1,1)}const uv=rg.attributes.uv,p=rg.attributes.position;for(let k=0;k<p.count;k++)uv.setXY(k,(hypot(p.getX(k),p.getY(k))-1.35)/.95,.5);const ct=new THREE.CanvasTexture(c);ct.colorSpace='srgb';const ri=new THREE.Mesh(rg,new THREE.MeshStandardMaterial({map:ct,transparent:true,side:2,roughness:.7}));ri.castShadow=ri.receiveShadow=true;const k=new THREE.Group();k.rotation.set(.38,.28,0);k.add(m,ri);g.add(k)}else g.add(m);return g}

// ---------- Oxi: Figur aus Blender, Arme und Beine als biegsame Schlaeuche, Gesicht live gezeichnet
export function schlauch(r,mat,n=16,m=20){const g=new THREE.BufferGeometry(),ix=[];g.setAttribute('position',new THREE.BufferAttribute(new Float32Array((n+1)*m*3),3));g.setAttribute('normal',new THREE.BufferAttribute(new Float32Array((n+1)*m*3),3));
  for(let i=0;i<n;i++)for(let k=0;k<m;k++){const a=i*m+k,b=i*m+(k+1)%m;ix.push(a,b,a+m,b,b+m,a+m)}g.setIndex(ix);const o=new THREE.Mesh(g,mat);o.castShadow=o.receiveShadow=true;o.frustumCulled=false;
  o.set=(pts,rad)=>{const c=new THREE.CatmullRomCurve3(pts,false,'centripetal'),P=g.attributes.position,N=g.attributes.normal;let ref=V(0,1,0);
    for(let i=0;i<=n;i++){const u=i/n,p=c.getPoint(u),t=c.getTangent(u);const x=ref.clone().addScaledVector(t,-ref.dot(t)).normalize(),y=t.clone().cross(x);ref=x;const q=r*lerp(rad[0],rad[1],u);
      for(let k=0;k<m;k++){const a=2*PI*k/m,nx=x.x*cos(a)+y.x*sin(a),ny=x.y*cos(a)+y.y*sin(a),nz=x.z*cos(a)+y.z*sin(a);P.setXYZ(i*m+k,p.x+nx*q,p.y+ny*q,p.z+nz*q);N.setXYZ(i*m+k,nx,ny,nz)}}
    P.needsUpdate=N.needsUpdate=true};return o}
export function richte(o,d){const z=d.clone().normalize(),y=V(0,0,1).addScaledVector(z,-z.z);if(y.lengthSq()<1e-4)y.set(0,1,0);y.normalize();const x=y.clone().cross(z);o.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(x,y,z))}

const fc=document.createElement('canvas');fc.width=460;fc.height=346;const fx=fc.getContext('2d');let ftex;
export function gesicht(ex,mo,bl){fx.clearRect(0,0,460,346);fx.strokeStyle=fx.fillStyle='#fff';fx.lineWidth=24;fx.lineCap='round';const E=(x,y,a,b)=>{fx.beginPath();fx.ellipse(x,y,a,b,0,0,7);fx.fill()};
  const ey=149;for(const x of[135,325]){if(ex=='happy'||ex=='joy'){fx.beginPath();fx.ellipse(x,ey+12,40,36*(1-.7*bl),0,PI,2*PI);fx.stroke()}
    else if(ex=='strain'){const s=x<230?1:-1;fx.beginPath();fx.moveTo(x-30*s,ey-26);fx.lineTo(x+22*s,ey);fx.lineTo(x-30*s,ey+26);fx.stroke()}else E(x,ey,22,46*(1-bl)+4)}
  const mx=230,my=214;if(ex=='wow'&&mo<.25)E(mx,my+22,24,30);else if(ex=='strain'&&mo<.12){fx.lineWidth=20;fx.beginPath();for(let i=0;i<=24;i++)fx.lineTo(mx-48+4*i,my+22+9*sin(i*PI/4));fx.stroke()}
  else if(mo>.05||ex=='joy'){const o=max(mo,ex=='joy'?.45:0),w=46-8*o,d=14+56*o;fx.beginPath();fx.moveTo(mx-w,my);fx.ellipse(mx,my,w,d,0,PI,0,true);fx.closePath();fx.fill()}
  else if(ex=='sad'){fx.beginPath();fx.ellipse(mx,my+40,44,18,0,PI,2*PI);fx.stroke()}else{fx.beginPath();fx.ellipse(mx,my+2,42,22,0,0,PI);fx.stroke()}ftex.needsUpdate=true}
function visor(){const RX=.5,RY=.365,RZ=.385,g=new THREE.PlaneGeometry(1,1,28,22),P=g.attributes.position,e=2/.62;for(let i=0;i<P.count;i++){const x=P.getX(i)*2*RX*.92,z=P.getY(i)*2*RZ*.9,q=(abs(x/RX)**e+abs(z/RZ)**e)**(1/e);P.setXYZ(i,x,-.27-RY*sqrt(max(0,1-q**4))-.012,z+.43)}
  ftex=new THREE.CanvasTexture(fc);const m=new THREE.Mesh(g,new THREE.MeshBasicMaterial({map:ftex,transparent:true,color:new THREE.Color('#35b4ff').multiplyScalar(2.3),side:2,depthWrite:false}));return m}


export async function oxi(stirnband=false){const g=await teil('oxi'),q=n=>g.getObjectByName(n),o={g,root:q('oxi'),body:q('body'),head:q('head'),ant:q('ant'),hand:[q('hand0'),q('hand1')],boot:[q('boot0'),q('boot1')]};let or;
  g.traverse(m=>{if(!m.isMesh)return;if(m.material.name=='orange')or=m.material;if(m.material.name=='visor')m.material.color.set('#060a26')});
  if(!stirnband){q('sb').visible=false;o.hand.forEach(h=>h.children.forEach(c=>{if(abs(c.position.z+.16)<.01)c.visible=false}))}
  o.arm=[0,1].map(()=>schlauch(.155,or));o.leg=[0,1].map(()=>schlauch(.175,or));[...o.arm,...o.leg].forEach(m=>o.body.add(m));o.head.add(visor());o.root.scale.setScalar(1.15);
  // arme: [[hand,ellbogen],[hand,ellbogen]] und fuss: [v,v], alles in Koerper-Koordinaten; welt(v) rechnet einen Punkt der Szene um. hocke 0..1
  o.welt=(v,eltern)=>{o.root.parent.updateWorldMatrix(true,true);return o.body.worldToLocal((eltern||o.root.parent).localToWorld(v.clone()))};
  o.glieder=(arme,fuss,hocke=0,kipp=0)=>{for(const i of[0,1]){const s=i?1:-1,[h,e]=arme[i],sd=V(s*.36,0,.3);o.arm[i].set([sd,sd.clone().lerp(e,.55),e,h.clone().addScaledVector(h.clone().sub(e).normalize(),-.06)],[1.05,.85]);o.hand[i].position.copy(h);richte(o.hand[i],h.clone().sub(e));
    const f=fuss[i],hp=V(s*.2,0,-.46),kn=hp.clone().lerp(f,.5).add(V(s*(.04+.13*hocke),-.10-.30*hocke,.02));o.leg[i].set([hp,kn,f],[1.05,.92]);o.boot[i].position.copy(f);o.boot[i].rotation.set(-o.root.rotation.x+kipp,-o.root.rotation.y,s*.18)}};
  return o}
// fertige Armhaltungen [hand, ellbogen] fuer Seite s (-1 links im Bild, 1 rechts), w = kleine Bewegung -1..1
export const ARM={unten:(s,w=0)=>[V(s*.84,-.18,-.36+.03*w),V(s*.70,-.05,0)],jubel:(s,w=0)=>[V(s*(1.0+.1*w),-.18,.92+.06*w),V(s*.82,-.08,.40)],zeigen:(s,w=0)=>[V(s*1.08,.02,.84+.04*w),V(s*.78,.02,.42)],reden:(s,w=0)=>[V(s*.68,-.60,.20+.06*w),V(s*.68,-.24,.02)],schreck:(s,w=0)=>[V(s*.80,-.44,.74+.03*w),V(s*.78,-.16,.30)]};
export const mischArm=(a,b,k)=>[a[0].clone().lerp(b[0],k),a[1].clone().lerp(b[1],k)];

export function schein(c,s,i=1){const k=document.createElement('canvas');k.width=k.height=128;const x=k.getContext('2d'),g=x.createRadialGradient(64,64,0,64,64,64);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.25,'rgba(255,255,255,.35)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,128,128);
  const o=new THREE.Sprite(new THREE.SpriteMaterial({map:new THREE.CanvasTexture(k),color:new THREE.Color(c).multiplyScalar(i),blending:THREE.AdditiveBlending,depthWrite:false,transparent:true}));o.scale.set(s,s,1);return o}
export function wolke(seed,mat){const r=rng(seed),a=[];for(let i=0;i<9;i++){const u=(i/8-.5)*2,q=(1-.55*u*u)*(.75+.35*r());const s=new THREE.SphereGeometry(q,28,20);s.translate(u*2.1,(r()-.5)*.9,q*.35+(r()-.3)*.5*(1-abs(u)));a.push(s)}const o=new THREE.Mesh(mergeGeometries(a),mat);o.castShadow=false;o.receiveShadow=true;return o}
export const ground=(x,y)=>-.42-(x*x+y*y)/75+.10*sin(x*.9+1)*cos(y*.7);

export function wiese(){ // Gras im Wind, Blumen, Wolken; frei bleibt der Platz der Buehne (x +-3.6, y +-1.8)
  const O={},G=new THREE.Group(),r=rng(5);
  const g=new THREE.CircleGeometry(1,96,0,2*PI);const rg=new THREE.RingGeometry(0,34,96,60),P=rg.attributes.position,C=[];const a=satt('#2f7d22'),b=satt('#5aa832'),c=new THREE.Color();
  for(let i=0;i<P.count;i++){const x=P.getX(i),y=P.getY(i);P.setZ(i,ground(x,y));c.copy(a).lerp(b,.5+.5*sin(x*.8+2*sin(y*.5))*cos(y*.6));C.push(c.r,c.g,c.b)}rg.setAttribute('color',new THREE.Float32BufferAttribute(C,3));rg.computeVertexNormals();
  const gm=new THREE.Mesh(rg,new THREE.MeshStandardMaterial({vertexColors:true,roughness:.95,envMapIntensity:.5}));gm.receiveShadow=true;G.add(gm);
  // Gras: gebogene Halme, im Wind
  const bl=new THREE.BufferGeometry(),p=[],n=[],ix=[];const S=4;for(let i=0;i<=S;i++){const u=i/S,w=.045*(1-u*u*.92);p.push(-w,u*u*.16,u,w,u*u*.16,u);n.push(-.35,-.5,.8,.35,-.5,.8);if(i<S){const k=i*2;ix.push(k,k+1,k+2,k+1,k+3,k+2)}}
  bl.setAttribute('position',new THREE.Float32BufferAttribute(p,3));bl.setAttribute('normal',new THREE.Float32BufferAttribute(n,3));bl.setIndex(ix);
  const gmat=new THREE.MeshStandardMaterial({roughness:.6,side:2,envMapIntensity:.5});O.wind={value:0};O.press={value:0};
  const inj=s=>{s.uniforms.wt=O.wind;s.uniforms.pr=O.press;s.vertexShader='uniform float wt,pr;varying float vu;\n'+s.vertexShader.replace('#include <begin_vertex>',`vec3 transformed=position;vu=position.z;vec3 ip=instanceMatrix[3].xyz;float wv=sin(ip.x*.7+ip.y*.5-wt*2.6)+.5*sin(ip.x*1.9-wt*4.1+ip.y);float rr=length(ip.xy/vec2(1.25,1.));
     transformed.y+=.0;vec3 off=vec3(.10*wv,.03*wv,0.)+vec3(normalize(ip.xy+.001)*pr*exp(-pow((rr-3.-pr*3.)/2.5,2.))*.8,0.);transformed.z*=1.;`).replace('#include <project_vertex>',`vec4 mvPosition=instanceMatrix*vec4(transformed,1.);mvPosition.xyz+=off*vu*vu;mvPosition=modelViewMatrix*mvPosition;gl_Position=projectionMatrix*mvPosition;`);
     s.fragmentShader='varying float vu;\n'+s.fragmentShader.replace('#include <color_fragment>','#include <color_fragment>\ndiffuseColor.rgb*=mix(.38,1.25,vu);')};
  gmat.onBeforeCompile=inj;const N=42000,im=new THREE.InstancedMesh(bl,gmat,N),M=new THREE.Matrix4(),q=new THREE.Quaternion(),E=new THREE.Euler();let k=0;
  while(k<N){const R0=sqrt(r())*19,an=r()*2*PI,x=R0*cos(an),y=R0*sin(an);if(abs(x)<3.6&&abs(y)<1.82)continue;const s=(.34+.34*r())*(R0>12?1.25:1)*(abs(x)<4.6&&y<-1.5&&y>-3.4?.6:1);E.set((r()-.5)*.35,(r()-.5)*.35,r()*6.28);q.setFromEuler(E);M.compose(V(x,y,ground(x,y)-.02),q,V(1.15+s*.6,s,s));im.setMatrixAt(k,M);c.copy(a).lerp(b,r()).offsetHSL((r()-.5)*.03,0,.02);im.setColorAt(k,c);k++}
  im.receiveShadow=true;im.castShadow=false;im.frustumCulled=false;G.add(im);
  // Blumen
  const cols=['#ff6f9f','#ffd23e','#ffffff','#ff8a3d'];const fm=cols.map(c=>phys(c,{roughness:.45,clearcoat:.3})),ym=phys('#ffb52e',{roughness:.5}),yw=phys('#8a4a1c',{roughness:.5}),st=phys('#3b8a2c');O.fl=[];
  const pet=new THREE.SphereGeometry(.10,14,10),mid=new THREE.SphereGeometry(.075,14,10),ste=new THREE.CylinderGeometry(.018,.022,1,8);ste.rotateX(PI/2);ste.translate(0,0,.5);
  for(let i=0;i<58;i++){let x,y;do{x=(r()-.5)*17;y=-9+r()*19}while(abs(x)<4&&abs(y)<2.2);const f=new THREE.Group(),h=.5+.35*r(),ci=i%4,hd=new THREE.Group();const s=new THREE.Mesh(ste,st);s.scale.z=h;f.add(s);hd.position.z=h;hd.rotation.set(.85,0,(r()-.5)*1);
    for(let j=0;j<5;j++){const a=2*PI*j/5,m=new THREE.Mesh(pet,fm[ci]);m.position.set(.125*cos(a),.125*sin(a),0);m.scale.set(1,1,.5);m.castShadow=true;hd.add(m)}const m=new THREE.Mesh(mid,ci==1||ci==3?yw:ym);m.position.z=.03;hd.add(m);f.add(hd);f.position.set(x,y,ground(x,y));f.scale.setScalar(1.25);f.ph=r()*6;O.fl.push(f);G.add(f)}
  // Wolken am Himmel
  O.cl=[];const cm=phys('#ffffff',{roughness:.9,emissive:'#9fb8e0',emissiveIntensity:.22});[[-7,26,11,1.5],[6.5,22,13.5,1.7],[1,40,17,2.3],[-13,42,20,2.2],[15,38,9,2.0],[-3,30,22,1.5]].forEach((c,i)=>{const o=wolke(20+i,cm);o.position.set(c[0],c[1],c[2]);o.scale.setScalar(c[3]);o.x0=c[0];O.cl.push(o);G.add(o)});
  G.lebt=(t,druck=0)=>{O.wind.value=t;O.press.value=druck;O.cl.forEach((o,i)=>o.position.x=o.x0+(t%60)*.35*(i%2?-1:1));O.fl.forEach(f=>f.rotation.set(.06*sin(t*2.1+f.ph),.09*sin(t*2.6+f.ph),0))};return G}


// 3D-Wort (Datei aus teile.py): Buchstaben fallen einzeln herein. wort.zeig(t, auf, ab, position, groesse, kamera, schief)
export async function wort(name){const o=await teil(name);let r=o;while(r.children.length<2)r=r.children[0];const L=r.children.filter(c=>/^L\d/.test(c.name)).sort((a,b)=>a.name<b.name?-1:1),P=r.children.filter(c=>!/^L\d/.test(c.name));
  o.zeig=(t,a,b,p,s,cam,rz=0)=>{const out=ss(b,b+.16,t);o.visible=t>a-.02&&out<1;if(!o.visible)return;o.position.copy(p);o.scale.setScalar(s);const d=cam.position.clone().sub(p);o.rotation.set(-.10,rz,Math.atan2(d.x,-d.y)*.75);P.forEach(m=>m.scale.setScalar(max(.001,(1+1.3*exp(-max(0,t-a)*16))*(1-out))));
    L.forEach((l,i)=>{const u=t-a-(P.length?.06:0)-.035*i;l.scale.setScalar(max(.001,back(u/.26)*(1-out)));l.position.z=.9*(1-cl(u/.26))+.06*sin(t*6+i*.9)*(P.length?0:1);l.rotation.y=(P.length?.03:.10)*sin(t*5+i*1.4)})};return o}
export function schild(o){let r=o;while(r.children.length<2)r=r.children[0];r.children.forEach(l=>{if(/^L\d/.test(l.name)){l.position.y=.10;l.position.z=.12}});return o}
export function staub(farbe='#fff3dc',n=40,seed=8){const r=rng(seed),pm=phys(farbe,{roughness:.95,emissive:farbe,emissiveIntensity:.10}),G=new THREE.Group(),L=[];for(let i=0;i<n;i++){const m=new THREE.Mesh(new THREE.SphereGeometry(1,20,14),pm);m.a=2*PI*i/n+r()*.2;m.s=.20+.26*r();m.v=.8+.6*r();m.castShadow=true;L.push(m);G.add(m)}
  G.zeig=u=>L.forEach(m=>{const k=cl(u/.75);m.visible=u>0&&k<1;const d=3.6+2.6*(1-(1-k)**3)*m.v;m.position.set(d*1.1*cos(m.a),d*.72*sin(m.a),-.35+m.s*.7*k);m.scale.setScalar(max(.001,m.s*sin(PI*min(1,k*.92+.08))*1.1))});return G}
// Kamerafahrt: Liste [zeit, x,y,z, blick x,y,z], weich verbunden
export function fahrt(K){return t=>{let i=0;while(i<K.length-2&&t>K[i+1][0])i++;const p=j=>K[max(0,min(K.length-1,j))],a=p(i),b=p(i+1),u=cl((t-a[0])/(b[0]-a[0])),o=[];for(let k=1;k<7;k++){const ma=i>0?(b[k]-p(i-1)[k])/(b[0]-p(i-1)[0]):0,mb=i<K.length-2?(p(i+2)[k]-a[k])/(p(i+2)[0]-a[0]):0,d=b[0]-a[0],u2=u*u,u3=u2*u;o.push((2*u3-3*u2+1)*a[k]+(u3-2*u2+u)*d*ma+(-2*u3+3*u2)*b[k]+(u3-u2)*d*mb)}return o}}

// ---------- Rendern: mehrere Durchgaenge pro Bild (weiche Schatten, Kantenglaettung, Bewegungsunschaerfe)
export function start(SZENE){let rt,acc,b1,b2,quad,qcam,W,H,m={},B={};
  window.init=async(w,h,D)=>{W=w;H=h;R=new THREE.WebGLRenderer({canvas:document.createElement('canvas'),preserveDrawingBuffer:true,antialias:false,powerPreference:'high-performance'});R.setPixelRatio(1);R.setSize(w,h,false);R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFShadowMap;R.toneMapping=THREE.NoToneMapping;R.outputColorSpace=THREE.LinearSRGBColorSpace;
    const scene=new THREE.Scene(),cam=new THREE.PerspectiveCamera(36,w/h,.3,600);const dl=(c,i,sh)=>{const l=new THREE.DirectionalLight(c,i);scene.add(l,l.target);if(sh){l.castShadow=true;l.shadow.mapSize.set(1536,1536);Object.assign(l.shadow.camera,{left:-7,right:7,top:7,bottom:-7,near:1,far:60});l.shadow.bias=-.0006;l.shadow.normalBias=.025}return l};
    Object.assign(B,{scene,cam,W,H,t0:D.t0,t1:D.t1,sonne:dl('#fff1dc',3.6,1),dom:dl('#c9d6ff',1,1),kalt:dl('#5f8dff',1.1),warm:dl('#ff9a55',1.3),domLicht:1,mund:t=>D.mund[max(0,min(D.mund.length-1,Math.round((t-D.t0)*D.fps)))]||0,
      h:(w,n=1)=>{const l=D.worte.filter(x=>x[0].toLowerCase().replace(/[^a-z0-9äöü]/g,'').startsWith(w.toLowerCase()));if(!l[n-1])throw Error('Wort fehlt: '+w);return l[n-1][1]},blinzeln:t=>{const u=(t*.31)%1;return max(0,1-abs(u-.5)/.03)}});B.kalt.position.set(6,9,7);B.warm.position.set(12,5,-1);
    const o={type:THREE.HalfFloatType,depthBuffer:true,minFilter:THREE.LinearFilter},T=(w,h,x)=>new THREE.WebGLRenderTarget(w,h,{...o,...x});rt=T(w,h);acc=T(w,h,{depthBuffer:false});b1=T(w>>2,h>>2,{depthBuffer:false});b2=T(w>>2,h>>2,{depthBuffer:false});
    qcam=new THREE.OrthographicCamera(-1,1,1,-1,0,1);quad=new THREE.Mesh(new THREE.PlaneGeometry(2,2));quad.frustumCulled=false;const SM=(f,un,x={})=>new THREE.ShaderMaterial({vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:'varying vec2 u;'+f,uniforms:un,depthTest:false,depthWrite:false,...x});
    m.add=SM('uniform sampler2D t;uniform float n;void main(){gl_FragColor=vec4(min(texture2D(t,u).rgb,vec3(9.))*n,1.);}',{t:{value:rt.texture},n:{value:1}},{blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneFactor,transparent:true});
    m.br=SM('uniform sampler2D t;void main(){vec3 c=texture2D(t,u).rgb;float l=max(c.r,max(c.g,c.b));gl_FragColor=vec4(c*smoothstep(1.6,3.2,l),1.);}',{t:{value:acc.texture}});
    m.bl=SM('uniform sampler2D t;uniform vec2 d;void main(){vec3 s=vec3(0.);float w=0.;for(int i=-12;i<=12;i++){float g=exp(-float(i*i)/50.);s+=texture2D(t,u+d*float(i)).rgb*g;w+=g;}gl_FragColor=vec4(s/w,1.);}',{t:{value:null},d:{value:new THREE.Vector2()}});
    m.out=SM(`uniform sampler2D t,b;uniform float ex;\n${THREE.ShaderChunk.tonemapping_pars_fragment}
     vec3 neu(vec3 c){float s=.76,x=min(c.r,min(c.g,c.b)),o=x<.08?x-6.25*x*x:.04;c-=o;float p=max(c.r,max(c.g,c.b));if(p<s)return c;float e=1.-s,n=1.-e*e/(p+e-s);return mix(c*n/p,vec3(n),1.-1./(.15*(p-n)+1.));}
     void main(){vec3 c=texture2D(t,u).rgb+texture2D(b,u).rgb*.35;c*=ex;c=mix(pow(max(AgXToneMapping(c),0.),vec3(1./2.2)),pow(clamp(neu(c),0.,1.),vec3(1./2.2)),${NEU});c=mix(1.-.5*pow(2.-2.*c,vec3(${KON.toFixed(3)})),.5*pow(2.*c,vec3(${KON.toFixed(3)})),step(c,vec3(.5)));float g=dot(c,vec3(.21,.72,.07));c=mix(vec3(g),c,${SAT.toFixed(3)});
       c*=1.-.42*(1.-smoothstep(.29,.41,u.y));c+=(fract(sin(dot(u,vec2(127.1,311.7)))*43758.5)-.5)/255.;gl_FragColor=vec4(clamp(c,0.,1.),1.);}`,{t:{value:acc.texture},b:{value:b1.texture},ex:{value:EXP},toneMappingExposure:{value:1}});
    await SZENE.bau(B);return'ok'};
  window.frame=(t,N,lesen=true)=>{const f=(q,tg)=>{quad.material=q;R.setRenderTarget(tg);R.render(quad,qcam)},{scene,cam}=B;if(SZENE.schnell&&SZENE.schnell(t))N=Math.round(N*2.7);
    R.setRenderTarget(acc);R.setClearColor(0,1);R.clear();
    for(let i=0;i<N;i++){SZENE.bild(t+(i/N-.5)*.011,B,i==0);const j=i+1,a=2*PI*hal(j,2),z=sqrt(.12+.88*hal(j,3)),q=sqrt(1-z*z),b=2*PI*hal(j,2),r=.75*sqrt(hal(j,5));B.dom.position.set(22*q*cos(a),22*q*sin(a),22*z);B.dom.intensity=B.domLicht;B.sonne.position.set(-15+r*cos(b)*1.4,-11+r*sin(b)*1.4,12.5+r*sin(b*2));
      cam.setViewOffset(W,H,hal(j,2)-.5,hal(j,3)-.5,W,H);cam.updateProjectionMatrix();scene.updateMatrixWorld(true);R.setRenderTarget(rt);R.clear();R.render(scene,cam);m.add.uniforms.n.value=1/N;R.autoClear=false;f(m.add,acc);R.autoClear=true}
    f(m.br,b1);for(const s of[1,2.2]){m.bl.uniforms.t.value=b1.texture;m.bl.uniforms.d.value.set(s/b1.width,0);f(m.bl,b2);m.bl.uniforms.t.value=b2.texture;m.bl.uniforms.d.value.set(0,s/b1.height);f(m.bl,b1)}
    f(m.out,null);if(lesen)return R.domElement.toDataURL('image/jpeg',.97);const px=new Uint8Array(4);R.getContext().readPixels(0,0,1,1,6408,5121,px);return px[0]};
  window.leinwand=()=>R.domElement;window.bereit=1}
