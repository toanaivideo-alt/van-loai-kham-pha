// Tải mẫu .glb, gộp vật liệu thành màu đỉnh (1 mẫu = 1 lần vẽ), đổi màu biến thể, ghép động tác người.
import * as THREE from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {clone as cloneSkinned} from 'three/addons/utils/SkeletonUtils.js';
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';

const loader = new GLTFLoader(), cache = new Map();
export const matSkin = new THREE.MeshStandardMaterial({vertexColors: true, roughness: .82, metalness: 0});
export const matStatic = matSkin.clone();

// Bốn kiểu màu dùng chung cho mọi mẫu
export const KIEU = [
  {ten: 'Gốc', css: 'linear-gradient(135deg,#c98b4e,#6fae5a)', f: c => c},
  {ten: 'Tuyết', css: 'linear-gradient(135deg,#fff,#cfe0ea)', f: (c, h) => c.setHSL(h.h, h.s * .18, Math.min(.93, h.l * .45 + .52), THREE.LinearSRGBColorSpace)},
  {ten: 'Bóng đêm', css: 'linear-gradient(135deg,#3b4a6b,#12182a)', f: (c, h) => c.setHSL(.62, .35 + h.s * .2, h.l * .32 + .012, THREE.LinearSRGBColorSpace)},
  {ten: 'Hành tinh lạ', css: 'linear-gradient(135deg,#2fd0c0,#a45be0)', f: (c, h) => c.setHSL(.46 + h.h * .42, Math.min(1, h.s * .8 + .3), Math.min(.8, h.l * 1.1 + .02), THREE.LinearSRGBColorSpace)}
];
const giuMau = /eye|teeth|skin|white|pupil/i;

function paint(geo, parts, kieu) {
  const n = geo.attributes.position.count, a = new Float32Array(n * 3), c = new THREE.Color(), h = {};
  let o = 0;
  for (const p of parts) {
    c.copy(p.color);
    if (kieu && !giuMau.test(p.name)) { c.getHSL(h, THREE.LinearSRGBColorSpace); KIEU[kieu].f(c, h); }
    for (let i = 0; i < p.n; i++, o += 3) { a[o] = c.r; a[o + 1] = c.g; a[o + 2] = c.b; }
  }
  geo.setAttribute('color', new THREE.BufferAttribute(a, 3));
}
function strip(g) {
  g = g.clone();
  for (const k of Object.keys(g.attributes)) if (!['position', 'normal', 'skinIndex', 'skinWeight'].includes(k)) g.deleteAttribute(k);
  g.morphAttributes = {};
  return g;
}
export function load(path) {
  if (!cache.has(path)) cache.set(path, loader.loadAsync('glb/' + path + '.glb').then(g => {
    const groups = new Map();
    g.scene.traverse(o => { if (o.isSkinnedMesh) { const k = o.skeleton; (groups.get(k) || groups.set(k, []).get(k)).push(o); } });
    const vo = [];
    for (const [sk, ms] of groups) {
      const geo = mergeGeometries(ms.map(m => strip(m.geometry)));
      const parts = ms.map(m => ({n: m.geometry.attributes.position.count, color: m.material.color, name: m.material.name}));
      paint(geo, parts, 0);
      const src = ms[0].parent.isBone || ms.length === 1 ? ms[0] : ms[0].parent;
      const nm = new THREE.SkinnedMesh(geo, matSkin);
      nm.position.copy(src.position); nm.quaternion.copy(src.quaternion); nm.scale.copy(src.scale);
      src.parent.add(nm); nm.updateMatrixWorld(true);
      nm.bind(sk, ms[0].bindMatrix);
      nm.userData.parts = vo.push(parts) - 1; nm.castShadow = true;
      ms.forEach(m => m.removeFromParent());
    }
    g.parts = vo; g.colors = {}; g.path = path;
    return g;
  }));
  return cache.get(path);
}
// Tạo một cá thể: cao/dài đúng số mét, chân chạm đất, có bộ trộn động tác
export function spawn(g, {size = 1, by = 'y', kieu = 0} = {}) {
  const inner = cloneSkinned(g.scene), root = new THREE.Group(); root.add(inner);
  inner.traverse(o => {
    if (!o.isSkinnedMesh) return;
    const i = o.userData.parts;
    if (kieu) {
      const key = i + '_' + kieu;
      if (!g.colors[key]) { const x = new THREE.BufferGeometry(); x.index = o.geometry.index; Object.assign(x.attributes, o.geometry.attributes); paint(x, g.parts[i], kieu); g.colors[key] = x; }
      o.geometry = g.colors[key];
    }
  });
  const mixer = new THREE.AnimationMixer(inner), act = {};
  for (const c of g.animations) act[c.name.split('|').pop()] = mixer.clipAction(c);
  const first = act.Idle || Object.entries(act).find(([k]) => /idle|fly|swim|dung/i.test(k))?.[1] || Object.values(act)[0];
  if (first) { first.play(); mixer.update(.01); }
  root.updateMatrixWorld(true);
  const b = new THREE.Box3().setFromObject(inner, true), s = b.getSize(new THREE.Vector3());
  const k = size / (by === 'max' ? Math.max(s.x, s.y, s.z) : s[by]);
  inner.scale.multiplyScalar(k);
  inner.position.y = -b.min.y * k;
  if (by === 'max' || by === 'z') inner.position.set(-(b.min.x + b.max.x) / 2 * k, inner.position.y, -(b.min.z + b.max.z) / 2 * k);
  inner.traverse(o => { if (o.isSkinnedMesh) { o.computeBoundingSphere(); o.boundingSphere.radius *= 1.6; } });
  let cur = first;
  return {
    root, inner, mixer, act, cao: s.y * k, dai: s.z * k,
    play(name, fade = .25, speed = 1) {
      const a = act[name] || Object.entries(act).find(([q]) => q.toLowerCase().endsWith(name.toLowerCase()))?.[1];
      if (!a) return;
      a.timeScale = speed;
      if (a === cur) return;
      a.reset().setEffectiveWeight(1).play();
      if (cur) a.crossFadeFrom(cur, fade, false);
      cur = a;
    }
  };
}
const LA = {Green: '#55883a', DarkGreen: '#3a6f38', Wood: '#7a5336', White: '#e9e5d8'}, tuoi = m => LA[m.name] ? new THREE.Color(LA[m.name]) : m.color;
// Mẫu tĩnh (cây, đá…): gộp thành một hình, cao đúng số mét
export async function loadStatic(name, cao) {
  const g = await loader.loadAsync('glb/cay/' + name + '.glb'); g.scene.updateMatrixWorld(true);
  const gs = [], parts = [];
  g.scene.traverse(o => { if (o.isMesh) { const x = strip(o.geometry).applyMatrix4(o.matrixWorld); gs.push(x); parts.push({n: x.attributes.position.count, color: tuoi(o.material), name: ''}); } });
  const geo = mergeGeometries(gs); paint(geo, parts, 0); geo.computeBoundingBox();
  const b = geo.boundingBox, k = cao / (b.max.y - b.min.y);
  geo.translate(-(b.min.x + b.max.x) / 2, -b.min.y, -(b.min.z + b.max.z) / 2); geo.scale(k, k, k);
  geo.computeBoundingSphere();
  return geo;
}

// Ghép thư viện động tác vào bất kỳ mẫu người nào trong bộ
let DT;
const san = s => s.replace(/\./g, '');
export async function loadNguoi(path) {
  const g = await load(path);
  DT ||= await (await fetch('js/dongtac.json')).json();
  if (g.animations.length) return g;
  const V = THREE.Vector3, Q = THREE.Quaternion, bones = {};
  g.scene.updateMatrixWorld(true);
  g.scene.traverse(o => { if (o.isBone && !bones[o.name]) bones[o.name] = o; });
  const names = DT.bones.map(san), R = {};
  for (const n of names) { const b = bones[n]; R[n] = {p: b.getWorldPosition(new V()), q: b.getWorldQuaternion(new Q()), b}; }
  const kid = {UpperArm: 'LowerArm', LowerArm: 'Hand', UpperLeg: 'LowerLeg', LowerLeg: 'Foot'}, A = {};
  for (const s of 'LR') {
    for (const k in kid) A[k + s] = new Q().setFromUnitVectors(R[kid[k] + s].p.clone().sub(R[k + s].p).normalize(), new V(...DT.dirs[k + '.' + s]));
    A['Hand' + s] = A['LowerArm' + s];
  }
  const rootB = bones[names[0]].parent, rq = rootB.getWorldQuaternion(new Q()), rqi = rq.clone().invert(), rs = rootB.getWorldScale(new V()).y;
  const kH = R.Hips.p.y / DT.hipY;
  for (const [ten, c] of Object.entries(DT.clips)) {
    const times = Array.from({length: c.n}, (_, i) => c.d * i / (c.n - 1)), qs = names.map(() => new Float32Array(c.n * 4));
    const ps = {Hips: [], UpperLegL: [], UpperLegR: []}, W = {}, d = new Q(), dh = new V(), v = new V();
    for (let f = 0; f < c.n; f++) {
      dh.fromArray(c.h, f * 3).multiplyScalar(kH);
      names.forEach((n, i) => {
        d.fromArray(c.q, (f * names.length + i) * 4).normalize();
        const w = d.clone(); if (A[n]) w.multiply(A[n]); w.multiply(R[n].q); W[n] = w;
        const p = R[n].b.parent, pw = p === rootB ? rq : W[p.name] || p.getWorldQuaternion(new Q());
        pw.clone().invert().multiply(w).toArray(qs[i], f * 4);
        if (ps[n]) {
          v.copy(dh);
          if (n !== 'Hips') { const o = R[n].p.clone().sub(R.Hips.p), hd = new Q().fromArray(c.q, f * names.length * 4).normalize(); v.add(o.clone().applyQuaternion(hd).sub(o)); }
          v.applyQuaternion(rqi).divideScalar(rs).add(R[n].b.position); ps[n].push(v.x, v.y, v.z);
        }
      });
    }
    const tr = names.map((n, i) => new THREE.QuaternionKeyframeTrack(R[n].b.name + '.quaternion', times, qs[i]));
    for (const n in ps) tr.push(new THREE.VectorKeyframeTrack(R[n].b.name + '.position', times, ps[n]));
    g.animations.push(new THREE.AnimationClip(ten, c.d, tr));
  }
  return g;
}
