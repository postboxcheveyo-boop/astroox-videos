// Beispiel und Vorlage: «Oxi wettet» aus gewicht-3d als eine durchgehende Aufnahme (Weltall -> Sturz durch die Wolken -> Wiese).
// Zeiten hier fest eingetragen; in neuen Szenen B.h('wort') nehmen (Zeit, zu der das Wort gesprochen wird).
import {THREE,V,cl,ss,back,rng,phys,himmel,sterne,umgebung,teil,planet,oxi,gesicht,schlauch,ARM,mischArm,schein,wolke,wiese,wort,schild,staub,fahrt,start} from '../buehne.js';
const {sin,cos,PI,max,min,abs,exp}=Math,limb=schlauch,O={},FALL=10.05,LAND=10.86;let X;
const kam=fahrt([ // Kamerafahrt: t, Position, Blickpunkt
 [4.35,-6.4,-8.2,.9,-.9,-.3,2.75],[5.05,-3.6,-14.5,1.5,0,0,2.3],[6.2,-1.0,-18.5,2.4,0,0,3.3],[7.7,2.6,-18.0,3.0,0,0,3.2],[8.5,3.4,-13.2,2.3,0,0,2.1],[9.3,1.6,-14.0,2.2,0,0,2.3],[9.72,.4,-17.2,2.5,0,0,2.9],[10.05,-1.5,-18,3.2,0,0,2.8],[10.55,-4.2,-17.5,5.6,0,0,1.6],[10.95,-5.4,-12.2,1.2,0,0,1.9],[11.8,-3.7,-10.6,1.5,0,-.2,1.9],[12.35,-.6,-15.6,2.4,0,0,2.6],[13.7,4.9,-14.2,2.6,0,0,2.5]]);
const SZENE={
  schnell:t=>t>10.1&&t<11.0,      // hier mehr Durchgaenge pro Bild (keine Doppelkonturen)
  async bau(B){const scene=B.scene;scene.add(O.sky=himmel([[12,8,40],[62,32,104]],[[54,132,224],[196,228,250]]));scene.add(O.stars=sterne(900,11,B.H));O.eS=umgebung('space');O.eD=umgebung('day');
  const S=O.stage=new THREE.Group();scene.add(S);let ha,bu;[X,ha,bu,O.kg,O.we,O.wo,O.kl]=await Promise.all([oxi(true),teil('hantel'),teil('hebebuehne'),teil('w_kg'),wort('w_wette'),wort('w_wo'),wort('w_klebt')]);O.ha=ha;schild(O.kg);[X.g,ha,bu,O.kg].forEach(o=>S.add(o));bu.position.z=-.07;scene.add(O.we,O.wo,O.kl);
  ha.updateMatrixWorld(true);let rig=ha;while(rig.children.length<3)rig=rig.children[0];O.bar=[];O.pl=[];rig.children.forEach(o=>{const m=[];o.traverse(x=>x.isMesh&&m.push(x));if(abs(o.position.x)>1){O.pl.push(o);o.x0=o.position.x}else m.forEach(x=>{x.base=x.geometry.attributes.position.array.slice();O.bar.push(x)})});
  O.P=[];for(const c of[['mars',.85,-3.5,7,4.5],['saturn',.95,-3.2,12,7.7],['sun',1.5,.1,20,9.6],['jupiter',1.45,3.9,13,7.9],['moon',.7,3.5,6,4.6]]){const g=await planet(c[0],c[0]=='saturn');g.c=c;scene.add(g);O.P.push(g)}
  const r=rng(11);O.dust=[];for(let i=0;i<46;i++){const g=schein('#b59cff',.13+.16*r(),.6);g.b=[(r()-.5)*11,(r()-.5)*8,r()*8,r()*6];O.dust.push(g);scene.add(g)}
  scene.add(O.mea=wiese());const fm=phys('#ffffff',{roughness:.95,emissive:'#a9c0ea',emissiveIntensity:.35});O.fc=[];[[-4.6,2],[4.4,3],[-2.5,7],[3.2,8.5],[-5.2,-1.5],[5,-2.5],[0,10],[-3.6,4],[3.8,0]].forEach((p,i)=>{const o=wolke(50+i,fm);o.b=[p[0],p[1],-16-13*i];o.scale.setScalar(1.05+.25*(i%3));O.fc.push(o);scene.add(o)});scene.add(O.puff=staub());
  const sw=phys('#7fdcff',{roughness:.08,clearcoat:1,emissive:'#2aa8e8',emissiveIntensity:.5});O.sw=[];for(let i=0;i<16;i++){const m=new THREE.Mesh(new THREE.SphereGeometry(.058,16,12),sw);m.t0=11.0+i*.155;m.v=[(i%2?1:-1)*(1.2+1.3*r()),-.6-r(),2.0+1.2*r()];O.sw.push(m);scene.add(m)}
  const gm=phys('#ffc933',{roughness:.12,clearcoat:1,emissive:'#a85a00',emissiveIntensity:.35});O.glue=[];for(const s of[-1,1])for(let j=0;j<5;j++){const o=limb(.05,gm,10,12);o.s=s;o.j=j;scene.add(o);O.stage.add(o);O.glue.push(o)}for(const s of[-1,1]){const m=new THREE.Mesh(new THREE.SphereGeometry(1,40,16),gm);m.scale.set(.95,.55,.06);m.position.set(s*1.78,-.75,.02);m.receiveShadow=true;O.stage.add(m);O.glue.push(m);m.pud=1}
  },
  bild(t,B,erst){const {cam}=B;const day=ss(10.22,10.5,t),ft=cl((t-FALL)/(LAND-FALL)),la=t-LAND,hit=la>0?exp(-la*6):0;
  O.sky.stand(day,ft*.8);O.stars.material.opacity=1-day;O.stars.visible=day<.98;
  // Wiese kommt von unten, Planeten ziehen nach oben weg
  const drop=90*(1-ft**1.35);O.mea.position.z=t<FALL+.05?-400:-drop;O.mea.visible=ft>.3;O.mea.lebt(t,la>0?la*2.2*exp(-la*2.2)*2:0);
  O.P.forEach((g,i)=>{const c=g.c,q=back((t-5.87-.16*i)/.42),hop=i!=2&&t>9.5?.5*max(0,sin((t-9.5)*9-i*.9)):0;g.visible=q>.01&&day<.9;g.position.set(c[2],c[3],c[4]+hop+.12*sin(t*2+i)+70*ft**1.6);g.scale.setScalar(max(.001,c[1]*q));g.m.rotation.z=t*.45+i});
  O.fc.forEach(o=>{const z=o.b[2]*.5+72*ft**1.35;o.visible=ft>0&&ft<1&&z>-40&&z<40;o.position.set(o.b[0],o.b[1],z)});
  O.dust.forEach((g,i)=>{const b=g.b;g.visible=day<.5;g.position.set(b[0]+.5*sin(t*.5+b[3]),b[1],(b[2]+t*.25)%8+40*ft**1.5);g.material.opacity=.4+.4*sin(t*2+b[3])});
  // Aufprall
  const q=1-.0*hit;O.stage.position.z=-.16*hit*cos(la*22)*(la>0);O.stage.scale.set(1+.03*hit*cos(la*22),1,1-.05*hit*cos(la*22));
  O.puff.zeig(la);
  // --- Oxi
  const fl=ss(FALL+.02,FALL+.25,t)*(1-ss(LAND-.10,LAND,t)), cheer=max(0,ss(5.55,5.85,t)*(1-ss(6.95,7.25,t))), g1=ss(7.0,7.3,t)*(1-ss(FALL-.05,FALL+.2,t)), g2=ss(LAND+.02,LAND+.16,t), g=max(g1,g2), pose0=(1-cheer)*(1-g)*(1-fl);
  const str1=ss(7.25,7.45,t)*(1-ss(8.0,8.3,t))*(.5+.5*abs(sin((t-7.2)*6))), pulls=la>0?ss(.08,.25,la)*(.62+.38*sin(la*7.2-1)):0, str=max(str1*.55,pulls);
  const jmp=cheer*.42*abs(sin((t-5.55)*7)), sh=pulls*.016*sin(t*95), cr=max(.35*g*(1-str),hit*.9*(la>0));
  const ux=sh, uz=1.50-.34*cr+jmp+fl*.75+.02*sin(t*3);X.root.position.set(ux,.25+.28*str,uz);X.root.rotation.set(.10*g*(1-str)-.17*str+.1*fl,0.05*sin(t*2.2)*(1-g)+(la>0?.05*sin(la*3.6):0),cheer*.12*sin(t*6)+fl*.25*sin(t*9));
  X.body.scale.setScalar(1);X.body.scale.z=1+.05*str-.10*hit*cos(la*22)*(la>0);const wob=sin(t*40)*pulls*.02;
  const nur=ss(9.55,9.7,t)*(1-ss(FALL,FALL+.15,t));X.head.rotation.set(.16*g*(1-str)-.22*str-.28*nur-.1*cheer+.35*fl,.07*sin(t*2.6)+wob+.10*sin(t*7)*cheer,.22*sin(t*1.3)*(1-str)+nur*.4*sin((t-9.5)*7));
  X.ant.rotation.set(.18*sin(t*9)-.5*hit,.16*sin(t*8)+.6*fl*sin(t*30),0);O.stage.updateMatrixWorld(true);
  // Hantel
  const bend=.34*str*(la>0?1:.45)+.0, bz=fl*.42-.0, bx=pulls*.012*sin(t*88);O.ha.position.set(bx,-.75,.985+bz);O.ha.rotation.set(0,fl*.07*sin(t*13),0);O.bar.forEach(m=>{const P=m.geometry.attributes.position,b=m.base;for(let i=0;i<b.length;i+=3){const x=b[i]+m.position.x;P.array[i+2]=b[i+2]+bend*(1.77**2-x*x)/7.5*1.9}P.needsUpdate=true});O.pl.forEach(o=>{o.position.z=bend*(1.77**2-o.x0**2)/7.5*1.9;o.rotation.y=bend*2*o.x0/7.5*1.9});
  const gz=bend*(1.77**2-.62**2)/7.5*1.9+.985+bz;O.ha.updateMatrixWorld(true);
  const toB=v=>X.body.worldToLocal(O.stage.localToWorld(v));
  const arme=[],fuss=[];for(const i of[0,1]){const s=i?1:-1,w=sin(t*9+i*1.3),gp=toB(V(s*.62+bx,-.75,gz+.02)),el=V(s*.36,0,.3).lerp(gp,.5).add(V(s*.10*(1-str*.8),.06,-.02));arme.push(mischArm(mischArm(ARM.unten(s),ARM.jubel(s,w),max(cheer,fl)),[gp,el],g));
    const f=toB(V(s*(.33+.16*g),.30,.245+jmp+fl*.75));if(fl>0)f.lerp(V(s*(.3+.1*sin(t*16)),.18*sin(t*16+i*3),-1.02),fl);fuss.push(f)}X.glieder(arme,fuss,cr,.4*fl);
  // Leim
  const gl=la>0?ss(1.05,1.3,la):0;O.glue.forEach(o=>{o.visible=gl>.01;if(o.pud){o.scale.set(.95*gl,.55*gl,.07);return}const x=o.s*(1.5+.14*o.j),yy=-.75+(o.j%2?-.28:-.44),top=.17+.05*(o.j%3)+.12*str;o.set([V(x+o.s*.12*(o.j-2),yy-.12,.02),V(x+o.s*.05*(o.j-2),yy-.05,top*.5),V(x,yy+.05,top)],[1.5*gl,.55*gl])});
  O.sw.forEach(m=>{const u=t-m.t0;m.visible=u>0&&u<.9;m.position.set(.5*Math.sign(m.v[0])+m.v[0]*u,-.1+m.v[1]*u,3.3+m.v[2]*u-4.6*u*u);m.scale.set(1,1,1.5)});
  // Kamera
  const c=kam(t),s=.28*hit+.02*pulls;cam.position.set(c[0]+s*sin(t*71),c[1],c[2]+s*cos(t*83));cam.up.set(.02*sin(t*1.1)+.05*hit*sin(t*60),0,1);cam.fov=36+6*fl;cam.userData.l=V(c[3],c[4],c[5]-1.55+.35*fl);cam.lookAt(cam.userData.l);
  // Schilder und 3D-Schrift
  const k=back((t-7.98)/.35)*(1-ss(FALL-.1,FALL+.1,t)), k2=back((t-11.0)/.3)*0;O.kg.visible=k>.01;O.kg.scale.setScalar(max(.001,.66*k*(1+.10*exp(-abs(t-8.1)*5))));O.kg.position.set(0,-1.75,.95);O.kg.rotation.set(-.16+.05*sin(t*3),0,.10*sin(t*2.2));
  O.we.zeig(t,4.98,5.88,V(0,1.2,5.5),1.15,cam,.10);O.wo.zeig(t,9.56,FALL,V(0,1,5),1.75,cam,-.05);O.kl.zeig(t,12.0,99,V(0,1.1,5.35),1.62,cam);
  const tag=t>10.36;B.scene.environment=tag?O.eD:O.eS;B.scene.environmentIntensity=tag?.55:.7;B.sonne.intensity=tag?4.2:4.0;B.domLicht=tag?1.7:1.1;B.dom.color.set(tag?'#dfeaff':'#b8b0ff');B.kalt.intensity=tag?.5:1.5;B.warm.intensity=tag?.7:1.5;
  if(erst)gesicht(t<5.5?'happy':t<7.1?'joy':t<8.15?'strain':t<9.55?'happy':t<FALL?'open':t<LAND+.1?'wow':t<12.0?'strain':t<12.7?'wow':'strain',B.mund(t),B.blinzeln(t));
}};
start(SZENE);
