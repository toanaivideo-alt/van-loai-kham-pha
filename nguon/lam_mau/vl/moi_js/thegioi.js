// Địa hình, hồ, cỏ, cây, trời, thời tiết
import * as THREE from 'three';
import {loadStatic, matStatic} from './core.js';
export const SIZE = 200, SEG = 160, HO = {x: 20, z: -16};
let seed = 7; export const rnd = () => { seed = seed * 16807 % 2147483647; return seed / 2147483647; };
const hash = (x, y) => { const s = Math.sin(x * 127.1 + y * 311.7) * 43758.5453; return s - Math.floor(s); };
const sm = t => t * t * (3 - 2 * t), clamp = THREE.MathUtils.clamp, lerp = THREE.MathUtils.lerp, ss = THREE.MathUtils.smoothstep;
function noise(x, y) { const i = Math.floor(x), j = Math.floor(y), u = sm(x - i), v = sm(y - j); return lerp(lerp(hash(i, j), hash(i + 1, j), u), lerp(hash(i, j + 1), hash(i + 1, j + 1), u), v); }
const fbm = (x, y) => noise(x, y) * .55 + noise(x * 2.1, y * 2.1) * .3 + noise(x * 4.3, y * 4.3) * .15;
function raw(x, z) {
  const r = Math.hypot(x, z), d = Math.hypot(x - HO.x, (z - HO.z) * 1.25) + (fbm(x * .07 + 9, z * .07) - .5) * 14;
  let h = .9 + Math.pow(fbm(x * .02 + 3, z * .02 + 5), 1.6) * 9 + fbm(x * .11, z * .11) * .7;
  h = lerp(h, 1.6 + fbm(x * .05, z * .05) * .8, 1 - ss(Math.hypot(x, z - 14), 6, 24));
  h = lerp(-3.4, h, ss(d, 5, 25));
  return h + Math.pow(ss(r, 68, 104), 1.5) * 24 * (.6 + fbm(x * .04, z * .04));
}
const N = SEG + 1, H = new Float32Array(N * N), cell = SIZE / SEG;
for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) H[j * N + i] = raw(i * cell - SIZE / 2, j * cell - SIZE / 2);
export function cao(x, z) {
  const u = clamp((x + SIZE / 2) / cell, 0, SEG - .001), v = clamp((z + SIZE / 2) / cell, 0, SEG - .001), i = u | 0, j = v | 0, a = u - i, b = v - j, k = j * N + i;
  return a + b < 1 ? H[k] + (H[k + 1] - H[k]) * a + (H[k + N] - H[k]) * b : H[k + N + 1] + (H[k + N] - H[k + N + 1]) * (1 - a) + (H[k + 1] - H[k + N + 1]) * (1 - b);
}
export const vatCan = [], hoa = [];
export const U = {t: {value: 0}, gio: {value: 1}, nguoi: {value: new THREE.Vector3()}};

export async function dungTheGioi(scene, tick) {
  // Đất
  const g = new THREE.PlaneGeometry(SIZE, SIZE, SEG, SEG).rotateX(-Math.PI / 2), p = g.attributes.position;
  for (let i = 0; i < p.count; i++) p.setY(i, H[i]);
  const f = g.toNonIndexed(), q = f.attributes.position, col = new Float32Array(q.count * 3), c = new THREE.Color(), n = new THREE.Vector3(), a = new THREE.Vector3(), b = new THREE.Vector3(), o = new THREE.Vector3();
  const C = k => new THREE.Color(k), xanh = C('#5f9a3c'), xanh2 = C('#7fb04a'), dam = C('#3f7a35'), cat = C('#d8c48c'), bun = C('#6d6a4a'), da = C('#8a8579');
  for (let i = 0; i < q.count; i += 3) {
    o.fromBufferAttribute(q, i); a.fromBufferAttribute(q, i + 1).sub(o); b.fromBufferAttribute(q, i + 2).sub(o); n.crossVectors(a, b).normalize();
    const x = o.x, z = o.z, y = (q.getY(i) + q.getY(i + 1) + q.getY(i + 2)) / 3, m = fbm(x * .08, z * .08);
    c.copy(xanh).lerp(m > .5 ? xanh2 : dam, Math.abs(m - .5) * 2.2);
    if (y < .75) c.lerp(cat, 1 - ss(y, .25, .75)); if (y < -.1) c.lerp(bun, ss(-y, .1, 1.6));
    c.lerp(da, 1 - ss(n.y, .72, .86)); c.offsetHSL(0, 0, (hash(x, z) - .5) * .025);
    for (let k = 0; k < 3; k++) c.toArray(col, (i + k) * 3);
  }
  f.setAttribute('color', new THREE.BufferAttribute(col, 3)); f.computeVertexNormals();
  const dat = new THREE.Mesh(f, new THREE.MeshStandardMaterial({vertexColors: true, roughness: .95, flatShading: true})); dat.receiveShadow = true; scene.add(dat);

  // Hồ
  const wg = new THREE.PlaneGeometry(76, 76, 95, 95).rotateX(-Math.PI / 2), wp = wg.attributes.position, sau = new Float32Array(wp.count);
  for (let i = 0; i < wp.count; i++) sau[i] = -cao(wp.getX(i) + HO.x, wp.getZ(i) + HO.z);
  wg.setAttribute('sau', new THREE.BufferAttribute(sau, 1));
  const nuoc = new THREE.Mesh(wg, new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, fog: true,
    uniforms: {...THREE.UniformsUtils.clone(THREE.UniformsLib.fog), t: U.t, troi: {value: new THREE.Color()}, nang: {value: new THREE.Color()}, sun: {value: new THREE.Vector3(0, 1, 0)}, sang: {value: 1}, mua: {value: 0}},
    vertexShader: `attribute float sau;varying float d;varying vec3 w;
#include <fog_pars_vertex>
void main(){d=sau;vec4 wp=modelMatrix*vec4(position,1.);w=wp.xyz;vec4 mvPosition=viewMatrix*wp;gl_Position=projectionMatrix*mvPosition;
#include <fog_vertex>
}`,
    fragmentShader: `varying float d;varying vec3 w;uniform float t,sang,mua;uniform vec3 troi,nang,sun;
#include <common>
#include <fog_pars_fragment>
float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float hgt(vec2 p){return ns(p*.9+t*.35)+.5*ns(p*2.3-t*.5)+mua*.7*ns(p*9.+t*5.);}
void main(){if(d<0.)discard;vec2 e=vec2(.12,0);float c=hgt(w.xz);vec3 n=normalize(vec3(c-hgt(w.xz+e.xy),.9,c-hgt(w.xz+e.yx)));
vec3 v=normalize(cameraPosition-w);float fr=.04+.96*pow(1.-max(dot(n,v),0.),4.);
vec3 body=mix(vec3(.13,.45,.42),vec3(.015,.13,.19),smoothstep(0.,2.8,d))*sang;
vec3 r=mix(body,troi,fr);r+=nang*pow(max(dot(reflect(-sun,n),v),0.),160.)*1.6;
float bot=smoothstep(.3,.0,d+.12*sin(t*1.4+w.x*1.3+w.z)-.05)*step(.35,ns(w.xz*3.+t*.2));r=mix(r,vec3(.9,.97,.95)*sang,bot*.75);
gl_FragColor=vec4(r,clamp(.42+.4*smoothstep(0.,2.4,d)+fr*.4+bot*.3,0.,.95)*smoothstep(0.,.08,d));
#include <tonemapping_fragment>
#include <colorspace_fragment>
#include <fog_fragment>
}`}));
  nuoc.position.set(HO.x, 0, HO.z); scene.add(nuoc);

  // Cây và vật nhỏ, gộp theo ô để chỉ vẽ phần nhìn thấy
  const M = new THREE.Object3D(), OK = (x, z, r) => vatCan.every(k => Math.hypot(k.x - x, k.z - z) > k.r + r);
  const lam = matStatic.clone(); lam.onBeforeCompile = s => { s.uniforms.t = U.t; s.uniforms.gio = U.gio; s.vertexShader = 'uniform float t,gio;\n' + s.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>
#ifdef USE_INSTANCING
float k=position.y*position.y*.0035*gio;transformed.x+=sin(t*1.3+instanceMatrix[3].x*.4+position.y*.3)*k;transformed.z+=cos(t*1.1+instanceMatrix[3].z*.4)*k*.6;
#endif`); };
  async function rai(name, h, count, {min = .5, max = 14, rmin = 9, rmax = 88, va = 0, cach = 1, bong = true, chon} = {}) {
    const geo = await loadStatic(name, h), o = new Map(); tick();
    for (let i = 0, t = 0; i < count && t < count * 40; t++) {
      const an = rnd() * 6.283, r = Math.sqrt(rnd()) * rmax, x = Math.cos(an) * r, z = Math.sin(an) * r, y = cao(x, z);
      if (y < min || y > max || Math.hypot(x, z - 14) < rmin || !OK(x, z, cach) || (chon && !chon(x, z, y))) continue;
      const s = .75 + rnd() * .55; M.position.set(x, y - .06, z); M.rotation.set(0, rnd() * 6.283, 0); M.scale.setScalar(s); M.updateMatrix();
      const key = Math.floor(x / 50) + '_' + Math.floor(z / 50); (o.get(key) || o.set(key, []).get(key)).push(M.matrix.clone());
      if (va) vatCan.push({x, z, r: va * s}); if (name === 'Flowers' || name === 'BushBerries_1') hoa.push(new THREE.Vector3(x, y + h * s, z)); i++;
    }
    for (const ms of o.values()) { const im = new THREE.InstancedMesh(geo, lam, ms.length); ms.forEach((m, i) => im.setMatrixAt(i, m)); im.computeBoundingSphere(); im.castShadow = bong; im.receiveShadow = true; scene.add(im); }
  }
  const rung = (x, z) => noise(x * .045 + 20, z * .045) > .42;
  await rai('CommonTree_1', 7.5, 26, {va: .5, cach: 3.2, min: 1, chon: rung}); await rai('CommonTree_3', 9, 26, {va: .5, cach: 3.2, min: 1, chon: rung});
  await rai('PineTree_1', 10, 34, {va: .5, cach: 2.8, min: 2}); await rai('BirchTree_1', 9, 22, {va: .4, cach: 3, min: 1}); 
  await rai('Willow_1', 7.5, 7, {va: .55, cach: 3, min: .6, max: 1.6, chon: (x, z) => Math.hypot(x - HO.x, z - HO.z) < 34});
  await rai('Rock_Moss_4', .9, 18, {va: .8, cach: 1.4}); await rai('Rock_3', 1.1, 14, {va: .8, cach: 1.2, min: .1});
  await rai('WoodLog_Moss', .9, 8, {va: 1, cach: 1.8, min: 1}); await rai('TreeStump_Moss', .9, 8, {va: .6, cach: 1, min: 1});
  await rai('Bush_1', 1.2, 40, {cach: .6, min: 1}); await rai('BushBerries_1', 1.2, 16, {cach: .6, min: 1});
  await rai('Flowers', .55, 120, {cach: .2, min: .9, rmin: 3, bong: false}); await rai('Plant_3', .7, 70, {cach: .2, min: .8, bong: false});
  { const geo = await loadStatic('Lilypad', .16); tick(); const im = new THREE.InstancedMesh(geo, matStatic, 26); let i = 0; while (i < 26) { const an = rnd() * 6.28, r = rnd() * 24, x = HO.x + Math.cos(an) * r, z = HO.z + Math.sin(an) * r, y = cao(x, z); if (y > -.25 || y < -1.7) continue; M.position.set(x, .01, z); M.rotation.set(0, rnd() * 6, 0); M.scale.setScalar(.7 + rnd() * .8); M.updateMatrix(); im.setMatrixAt(i++, M.matrix); } im.receiveShadow = true; scene.add(im); }
  { const leu = new THREE.Mesh(await loadStatic('Tent', 2.1), matStatic); tick(); leu.position.set(-5.5, cao(-5.5, 19) - .05, 19); leu.rotation.y = 2.2; leu.castShadow = leu.receiveShadow = true; scene.add(leu); vatCan.push({x: -5.5, z: 19, r: 1.9}); }

  // Cỏ: một mảng 58 m luôn bao quanh người chơi
  const B = 58, SL = matchMedia('(pointer:coarse)').matches ? 12000 : 30000, bg = new THREE.InstancedBufferGeometry(), vs = [], tip = [];
  for (let k = 0; k < 3; k++) { const an = k * 2.1, cx = Math.cos(an), sx = Math.sin(an), w = .028, l = .1, hh = .24 + k * .06, dx = cx * .07, dz = sx * .07; vs.push(dx - sx * w, 0, dz + cx * w, dx + sx * w, 0, dz - cx * w, dx + cx * l, hh, dz + sx * l); tip.push(0, 0, 1); }
  bg.setAttribute('position', new THREE.Float32BufferAttribute(vs, 3)); bg.setAttribute('normal', new THREE.Float32BufferAttribute(vs.map((_, i) => i % 3 === 1 ? 1 : 0), 3)); bg.setAttribute('tip', new THREE.Float32BufferAttribute(tip, 1));
  const off = new Float32Array(SL * 4); for (let i = 0; i < SL; i++) off.set([rnd() * B, rnd() * B, rnd() * 6.283, rnd()], i * 4);
  bg.setAttribute('off', new THREE.InstancedBufferAttribute(off, 4)); bg.instanceCount = SL;
  const half = new Uint16Array(N * N); for (let i = 0; i < half.length; i++) half[i] = THREE.DataUtils.toHalfFloat(H[i]);
  const ht = new THREE.DataTexture(half, N, N, THREE.RedFormat, THREE.HalfFloatType); ht.minFilter = ht.magFilter = THREE.LinearFilter; ht.needsUpdate = true;
  const gm = new THREE.MeshLambertMaterial({side: THREE.DoubleSide});
  gm.onBeforeCompile = s => {
    Object.assign(s.uniforms, {t: U.t, gio: U.gio, nguoi: U.nguoi, ht: {value: ht}});
    s.vertexShader = `attribute float tip;attribute vec4 off;uniform float t,gio;uniform vec3 nguoi;uniform sampler2D ht;varying vec3 vc;
` + s.vertexShader.replace('#include <begin_vertex>', `vec2 w=nguoi.xz+mod(off.xy-nguoi.xz,${B}.)-${B / 2}.;float gy=texture2D(ht,((w+${SIZE / 2}.)/${cell}+.5)/${N}.).r;
float dd=distance(w,nguoi.xz);float sc=(.65+off.w*.8)*smoothstep(.55,1.05,gy)*(1.-smoothstep(${(B * .36).toFixed(2)},${(B * .5).toFixed(2)},dd));sc*=1.-smoothstep(11.,15.,gy);
float mang=sin(w.x*.35)*sin(w.y*.31+1.);sc*=.72+.45*mang;
float ca=cos(off.z),sa=sin(off.z);vec3 transformed=vec3(ca*position.x-sa*position.z,position.y,sa*position.x+ca*position.z)*max(sc,0.)*1.25;
float gi=(sin(t*1.7+w.x*.35+w.y*.2)+.5*sin(t*3.1+w.y*.7))*.1*gio;transformed.xz+=tip*(vec2(gi,gi*.6)+normalize(w-nguoi.xz+.001)*.3*(1.-smoothstep(.2,.9,dd))*step(abs(nguoi.y-gy),1.2));
transformed+=vec3(w.x,gy-.03,w.y);vc=mix(vec3(.085,.21,.045),mix(vec3(.2,.4,.075),vec3(.34,.47,.1),off.w*.6+mang*.3),tip);`);
    s.fragmentShader = 'varying vec3 vc;\n' + s.fragmentShader.replace('#include <color_fragment>', 'diffuseColor.rgb=vc;').replace('#include <normal_fragment_begin>', 'vec3 normal=normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz);vec3 nonPerturbedNormal=normal;');
  };
  const co = new THREE.Mesh(bg, gm); co.frustumCulled = false; co.receiveShadow = true; scene.add(co);

  // Trời
  const sky = new THREE.Mesh(new THREE.SphereGeometry(400, 32, 20), new THREE.ShaderMaterial({side: THREE.BackSide, depthWrite: false, fog: false,
    uniforms: {tren: {value: new THREE.Color()}, chan: {value: new THREE.Color()}, nang: {value: new THREE.Color()}, sun: {value: new THREE.Vector3()}, dem: {value: 0}, may: {value: .4}, t: U.t},
    vertexShader: 'varying vec3 d;void main(){d=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
    fragmentShader: `varying vec3 d;uniform vec3 tren,chan,nang,sun;uniform float dem,may,t;
float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){return ns(p)*.5+ns(p*2.1)*.28+ns(p*4.3)*.15+ns(p*8.7)*.07;}
void main(){vec3 v=normalize(d);float y=max(v.y,0.);vec3 c=mix(chan,tren,pow(y,.55));float s=max(dot(v,sun),0.);c+=nang*(pow(s,900.)*6.+pow(s,14.)*.22);
vec2 g=floor(v.xz/(v.y+.25)*90.);c+=dem*step(.9975,h(g))*y*1.4;
if(v.y>.015){vec2 p=v.xz/(v.y+.16)*1.5+t*.008;float m=smoothstep(1.-may,1.35-may,fb(p)+.18)*smoothstep(.015,.2,v.y);vec3 mc=mix(chan*.85,chan+nang*.35,fb(p+sun.xz*.25));c=mix(c,mc,m*.85);}
gl_FragColor=vec4(c,1.);
#include <tonemapping_fragment>
#include <colorspace_fragment>
}`})); sky.renderOrder = -1; scene.add(sky);

  const hemi = new THREE.HemisphereLight('#fff', '#93a35c', 1), sun = new THREE.DirectionalLight('#fff', 3);
  sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); Object.assign(sun.shadow.camera, {left: -34, right: 34, top: 34, bottom: -34, near: 1, far: 190}); sun.shadow.bias = -.0006; sun.shadow.normalBias = .06;
  scene.add(hemi, sun, sun.target); scene.fog = new THREE.FogExp2('#cde', .009);

  // Mưa và đom đóm
  const rn = 1400, rp = new Float32Array(rn * 6); for (let i = 0; i < rn; i++) { const x = rnd() * 36 - 18, y = rnd() * 18, z = rnd() * 36 - 18; rp.set([x, y, z, x + .06, y + .55, z], i * 6); }
  const mua = new THREE.LineSegments(new THREE.BufferGeometry().setAttribute('position', new THREE.BufferAttribute(rp, 3)), new THREE.LineBasicMaterial({color: '#cfe6f2', transparent: true, opacity: 0, fog: false})); mua.frustumCulled = false; scene.add(mua);
  const dn = 90, dp = new Float32Array(dn * 3); for (let i = 0; i < dn; i++) { const x = rnd() * 80 - 40, z = rnd() * 80 - 40; dp.set([x, Math.max(cao(x, z), 0) + .5 + rnd() * 1.8, z], i * 3); }
  const dom = new THREE.Points(new THREE.BufferGeometry().setAttribute('position', new THREE.BufferAttribute(dp, 3)), new THREE.PointsMaterial({color: '#e8ff7a', size: .13, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false})); scene.add(dom);

  // Bảng màu theo giờ: [giờ, đỉnh trời, chân trời, nắng, độ nắng, sáng nền]
  const K = [[0, '#0a1530', '#1b2c4a', '#9db8ff', .8, .95], [5, '#13213f', '#3a4866', '#9db8ff', .75, .9], [6.3, '#4f7fb0', '#f3b27a', '#ffb066', 1.7, .9], [8.5, '#3f8fd0', '#cfe6ea', '#fff0d0', 3.1, 1.35], [15.5, '#3787cc', '#cfe6ea', '#fff3da', 3.2, 1.4], [17.7, '#4a6fa8', '#ffa866', '#ff9a4a', 2.2, .95], [19.2, '#1b2a52', '#6a4f70', '#9db8ff', .75, .9], [24, '#0a1530', '#1b2c4a', '#9db8ff', .8, .95]].map(k => k.map((v, i) => i > 0 && i < 4 ? new THREE.Color(v) : v));
  const xam = new THREE.Color('#8d9aa0'), S = {gio: 8.2, thoiTiet: 'nang', am: 0, suong: 0};
  const t1 = new THREE.Color(), t2 = new THREE.Color(), t3 = new THREE.Color();
  S.capNhat = (dt, nguoi, cam) => {
    U.t.value += dt; S.gio = (S.gio + dt * 24 / 780) % 24; U.nguoi.value.copy(nguoi);
    S.am += ((S.thoiTiet === 'mua') - S.am) * Math.min(1, dt * .8); S.suong += ((S.thoiTiet === 'suong') - S.suong) * Math.min(1, dt * .8); U.gio.value = 1 + S.am * 1.3 - S.suong * .6;
    let i = 0; while (S.gio >= K[i + 1][0]) i++; const A = K[i], Z = K[i + 1], u = sm((S.gio - A[0]) / (Z[0] - A[0])), mu = Math.max(S.am, S.suong * .7);
    const I = lerp(A[4], Z[4], u), E = lerp(A[5], Z[5], u), lum = clamp(I / 2.6, .12, 1);
    t3.copy(xam).multiplyScalar(lum); t1.copy(A[1]).lerp(Z[1], u).lerp(t3, mu * .75); t2.copy(A[2]).lerp(Z[2], u).lerp(t3, mu * .55);
    const ng = S.gio > 5.7 && S.gio < 18.6, g2 = ng ? (S.gio - 5.7) / 12.9 * Math.PI : ((S.gio + 24 - 18.6) % 24) / 11.1 * Math.PI, dir = new THREE.Vector3(Math.cos(g2), Math.max(.16, Math.sin(g2) * .95), .42).normalize();
    const fade = ng ? Math.min(1, (S.gio - 5.7) / .4, (18.6 - S.gio) / .4) : Math.min(1, ((S.gio + 24 - 18.6) % 24) / .4, ((5.7 + 24 - S.gio) % 24) / .4);
    sun.color.copy(A[3]).lerp(Z[3], u); sun.intensity = I * fade * (1 - mu * .72); hemi.intensity = E * 1.45 * (1 + mu * .25); hemi.color.copy(t1).lerp(t2, .6).lerp(new THREE.Color('#fff'), .45);
    const px = Math.round(nguoi.x / 2) * 2, pz = Math.round(nguoi.z / 2) * 2; sun.target.position.set(px, nguoi.y, pz); sun.position.copy(sun.target.position).addScaledVector(dir, 90);
    scene.fog.color.copy(t2); scene.fog.density = .0075 + S.am * .009 + S.suong * .034;
    const s = sky.material.uniforms; s.tren.value.copy(t1).lerp(t2, S.suong * .8); s.chan.value.copy(t2); s.nang.value.copy(sun.color).multiplyScalar(fade * (1 - mu)); s.sun.value.copy(dir); s.dem.value = (1 - ss(I, .55, 1.4)) * (1 - mu); s.may.value = .42 + mu * .45; sky.position.copy(cam.position);
    const w = nuoc.material.uniforms; w.troi.value.copy(t2).lerp(t1, .45); w.nang.value.copy(s.nang.value); w.sun.value.copy(dir); w.sang.value = clamp(lum * 1.1, .15, 1); w.mua.value = S.am;
    mua.visible = S.am > .02; mua.material.opacity = S.am * .45 * (.4 + lum * .6); mua.position.set(cam.position.x, cam.position.y - 9 - (U.t.value * 17 % 1.0), cam.position.z);
    if (mua.visible) { for (let k = 0; k < rn; k++) { let y = rp[k * 6 + 1] - dt * 19; if (y < 0) y += 18; rp[k * 6 + 1] = y; rp[k * 6 + 4] = y + .55; } mua.geometry.attributes.position.needsUpdate = true; }
    dom.visible = s.dem.value > .2; dom.material.opacity = s.dem.value * (.55 + .35 * Math.sin(U.t.value * 2)); dom.position.set(Math.sin(U.t.value * .3) * 1.2, Math.sin(U.t.value * .7) * .25, Math.cos(U.t.value * .23) * 1.2);
  };
  S.nhe = () => { sun.shadow.mapSize.set(1024, 1024); sun.shadow.map?.dispose(); sun.shadow.map = null; bg.instanceCount = SL * .5 | 0; };
  return S;
}
