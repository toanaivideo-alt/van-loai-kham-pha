// Danh sách loài trong khu rừng và cách chúng sống
import * as THREE from 'three';
import {load, spawn} from './core.js';
import {cao, vatCan, hoa, rnd, HO, U} from './thegioi.js';

// size: mét · di/chay: tốc độ m/s khi clip chạy ở nhịp 1 · so: khoảng cách bắt đầu sợ người
export const LOAI = {
  huou: {ten: 'Hươu đỏ', kh: 'Cervus elaphus', mau: 'thu/Stag', n: 2, size: 2.1, di: 1.5, chay: 8.5, so: 15, an: 'Cỏ, lá, chồi non', ke: 'Chó sói', y: 'Chỉ con đực có gạc. Gạc rụng vào cuối đông rồi mọc lại mỗi năm.', meo: 'Cúi người khi lại gần, hươu nghe tiếng chạy từ rất xa.'},
  hoang: {ten: 'Hoẵng', kh: 'Capreolus capreolus', mau: 'thu/Deer', n: 4, size: 1.35, di: 1.2, chay: 7.5, so: 13, an: 'Chồi, lá, quả mọng', ke: 'Chó sói, cáo (bắt con non)', y: 'Khi giật mình, hoẵng kêu một tiếng ngắn giống tiếng chó sủa.', meo: 'Thường gặm cỏ theo nhóm nhỏ ở bãi trống.'},
  soi: {ten: 'Sói xám', kh: 'Canis lupus', mau: 'thu/Wolf', n: 2, size: 1.05, di: 1.5, chay: 7.8, so: 6, an: 'Hươu, hoẵng, thú nhỏ', ke: 'Gần như không có', y: 'Sói sống theo gia đình. Nhờ săn hươu, chúng giữ cho cây non kịp lớn.', meo: 'Đi theo đàn hoẵng, sói hay rình quanh đó.'},
  cao: {ten: 'Cáo đỏ', kh: 'Vulpes vulpes', mau: 'thu/Fox', n: 2, size: .72, di: 1.1, chay: 6.5, so: 10, an: 'Chuột, côn trùng, quả', ke: 'Chó sói, đại bàng', y: 'Cáo nghe được tiếng chuột chạy dưới tuyết rồi nhảy chúi đầu xuống bắt.', meo: 'Tìm bộ lông cam gần các bụi cây.'},
  chuot: {ten: 'Chuột nâu', kh: 'Rattus norvegicus', mau: 'khac/Rat', n: 4, size: .26, di: .8, chay: 3.6, so: 6, an: 'Hạt, quả, gần như mọi thứ', ke: 'Cáo, rắn, chim săn mồi', y: 'Răng cửa của chuột mọc dài suốt đời nên chúng phải gặm liên tục.', meo: 'Rất nhỏ, hãy nhìn sát mặt đất.'},
  ran: {ten: 'Rắn cỏ', kh: 'Natrix natrix', mau: 'khac/Snake', n: 2, size: .42, di: .7, chay: 1.6, so: 4, gan: 1, an: 'Ếch, cá nhỏ', ke: 'Cáo, chim săn mồi', y: 'Rắn cỏ không có nọc nguy hiểm cho người. Khi bị dọa, nó có thể giả chết.', meo: 'Hay ở ven hồ, nơi có ếch.'},
  ech: {ten: 'Ếch xanh', kh: 'Pelophylax esculentus', mau: 'khac/Frog', n: 5, size: .24, di: .9, chay: 1.7, so: 3.5, gan: 1, an: 'Ruồi, muỗi, bọ', ke: 'Rắn cỏ, cò, cáo', y: 'Ếch lấy một phần oxy qua lớp da ẩm, vì vậy chúng không rời xa nước.', meo: 'Đi men theo mép hồ.'},
  ong: {ten: 'Ong mật', kh: 'Apis mellifera', mau: 'khac/Bee', n: 5, size: .3, bay: 1, an: 'Mật hoa, phấn hoa', ke: 'Chim, nhện', y: 'Ong báo cho nhau hướng có hoa bằng một điệu "múa" trong tổ.', meo: 'Dừng lại bên các khóm hoa.'},
  chep: {ten: 'Cá chép Koi', kh: 'Cyprinus rubrofuscus', mau: 'ca/Koi', n: 6, size: .75, ca: 1, an: 'Rong, ốc, ấu trùng', ke: 'Diệc, rái cá', y: 'Koi là cá chép được chọn giống để lấy màu, có con sống nhiều chục năm.', meo: 'Đứng trên bờ nhìn xuống, hoặc bơi ra giữa hồ.'},
  vang: {ten: 'Cá vàng', kh: 'Carassius auratus', mau: 'ca/Goldfish', n: 7, size: .4, ca: 1, an: 'Rong, bọ nước', ke: 'Diệc, cá lớn', y: 'Cá vàng nhớ được nhiều tháng, không phải chỉ vài giây như lời đồn.', meo: 'Bơi gần những lá súng.'},
  en: {ten: 'Nhạn nhà', kh: 'Hirundo rustica', n: 9, chim: 1, an: 'Côn trùng đang bay', ke: 'Chim cắt', y: 'Nhạn vừa bay vừa bắt mồi, và di cư hàng nghìn kilômét mỗi năm.', meo: 'Ngẩng nhìn phía trên hồ.'},
  buom: {ten: 'Bướm phượng', kh: 'Papilio machaon', n: 14, buom: 1, an: 'Mật hoa', ke: 'Chim, nhện', y: 'Bướm nếm bằng chân: đậu lên lá là biết lá đó có hợp để đẻ trứng không.', meo: 'Bay chập chờn quanh hoa vào ban ngày.'}
};
export const sinhVat = [];
const V = THREE.Vector3, goc = a => Math.atan2(Math.sin(a), Math.cos(a)), lerp = THREE.MathUtils.lerp;
const quanhHo = (a, r) => [HO.x + Math.cos(a) * r, HO.z + Math.sin(a) * r];
function choDat(L) {
  for (let i = 0; i < 400; i++) {
    let x, z; if (L.gan) [x, z] = quanhHo(rnd() * 6.283, 10 + rnd() * 18); else { const a = rnd() * 6.283, r = 16 + rnd() * 48; x = Math.cos(a) * r; z = Math.sin(a) * r; }
    const y = cao(x, z); if (y > (L.gan ? .15 : .9) && y < (L.gan ? 1.1 : 9) && vatCan.every(k => Math.hypot(k.x - x, k.z - z) > k.r + 1)) return [x, z];
  }
  return [0, 0];
}
class Thu {
  constructor(id, L, m, home) { Object.assign(this, {id, L, m, home, p: m.root.position, h: rnd() * 6.283, v: 0, tt: 'nghi', dem: rnd() * 5, tam: L.size * (L.size > .8 ? .55 : .5), nghieng: 0, k: 0});
    this.p.set(home[0], cao(...home), home[1]); this.clipDi = m.act.Walk ? 'Walk' : id === 'ech' ? 'Frog_Jump' : id === 'chuot' ? 'Rat_Walk' : 'Snake_Walk'; this.clipChay = m.act.Gallop ? 'Gallop' : id === 'chuot' ? 'Rat_Run' : this.clipDi; this.clipNghi = m.act.Idle ? 'Idle' : id === 'ech' ? 'Frog_Idle' : id === 'chuot' ? 'Rat_Idle' : 'Snake_Idle'; }
  tam3(o) { return o.copy(this.p).setY(this.p.y + this.tam); }
  capNhat(dt, ng) {
    const L = this.L, dx = this.p.x - ng.p.x, dz = this.p.z - ng.p.z, d = Math.hypot(dx, dz);
    this.dem -= dt;
    if (d < L.so * ng.on && this.tt !== 'chay') { this.tt = 'chay'; this.dem = 2.5 + rnd() * 2; this.sau = ng.p; for (const s of sinhVat) if (s.id === this.id && s !== this && s.tt && s.p.distanceTo(this.p) < 14) { s.tt = 'chay'; s.dem = 2 + rnd() * 2; s.sau = ng.p; } }
    let muon = 0, vm = 0;
    if (this.tt === 'chay') { vm = L.chay; muon = Math.atan2(this.p.x - this.sau.x, this.p.z - this.sau.z); if (this.dem < 0) { if (Math.hypot(this.p.x - this.sau.x, this.p.z - this.sau.z) > L.so * 1.3) { this.tt = 'nghi'; this.dem = 2 + rnd() * 3; } else this.dem = 1; } }
    else if (this.tt === 'san') { const c = this.moi; vm = L.chay * .93; muon = Math.atan2(c.p.x - this.p.x, c.p.z - this.p.z); if (this.dem < 0 || c.p.distanceTo(this.p) < 2.2) { this.tt = 'nghi'; this.dem = 6; this.no = 30 + rnd() * 30; } else if (c.p.distanceTo(this.p) < 13) { c.tt = 'chay'; c.sau = this.p; c.dem = Math.max(c.dem, 1.2); } }
    else if (this.tt === 'di') { vm = L.di; muon = Math.atan2(this.dx - this.p.x, this.dz - this.p.z); if (this.dem < 0 || Math.hypot(this.dx - this.p.x, this.dz - this.p.z) < 1) { this.tt = rnd() < .6 ? 'an' : 'nghi'; this.dem = 4 + rnd() * 7; } }
    else {
      muon = this.h; this.no = (this.no ?? 12 + rnd() * 20) - dt;
      if (this.no < 0 && (this.id === 'soi' || this.id === 'cao')) { const q = this.id === 'soi' ? 'hoang' : 'chuot'; const c = sinhVat.filter(s => s.id === q).sort((a, b) => a.p.distanceTo(this.p) - b.p.distanceTo(this.p))[0]; this.no = 25; if (c && c.p.distanceTo(this.p) < 45) { this.tt = 'san'; this.moi = c; this.dem = 9; } }
      else if (this.dem < 0) { const a = rnd() * 6.283, r = 3 + rnd() * (L.size > .8 ? 14 : 5); this.dx = this.home[0] + Math.cos(a) * r; this.dz = this.home[1] + Math.sin(a) * r; this.tt = 'di'; this.dem = 9; }
    }
    // Tránh nước, vách và cây: thử lệch dần sang hai bên
    if (vm > 0) {
      const nhin = 1.2 + vm * .45, min = L.gan ? .06 : .55, ok = a => { const x = this.p.x + Math.sin(a) * nhin, z = this.p.z + Math.cos(a) * nhin, y = cao(x, z); if (y < min || Math.hypot(x, z) > 84 || (L.gan && y > 1.6) || Math.abs(y - this.p.y) > nhin * .8) return false; for (const k of vatCan) if (Math.abs(k.x - x) < 3 && Math.hypot(k.x - x, k.z - z) < k.r + L.size * .35) return false; return true; };
      this.ben ??= 1; if (!ok(muon)) { let i = 1; for (; i < 8; i++) { if (ok(muon + this.ben * i * .4)) { muon += this.ben * i * .4; break; } if (ok(muon - this.ben * i * .4)) { this.ben *= -1; muon += this.ben * i * .4; break; } } if (i === 8) muon = Math.atan2(this.home[0] - this.p.x, this.home[1] - this.p.z); }
    }
    const lech = goc(muon - this.h), xoay = THREE.MathUtils.clamp(lech * 3.2, -3.4, 3.4); if (vm > 0) this.h += xoay * dt;
    this.v += (vm * (1 - Math.min(.65, Math.abs(lech) * .35)) - this.v) * Math.min(1, dt * (vm > this.v ? 2.6 : 3.5));
    if (this.v < .03) this.v = 0;
    let buoc = this.v; if (this.id === 'ech' && this.v) buoc *= 1 + Math.sin(U.t.value * 7);
    this.p.x += Math.sin(this.h) * buoc * dt; this.p.z += Math.cos(this.h) * buoc * dt;
    this.p.y = lerp(this.p.y, cao(this.p.x, this.p.z), Math.min(1, dt * 14));
    const l = L.size * .5, sx = Math.sin(this.h) * l, sz = Math.cos(this.h) * l, ng2 = Math.atan2(cao(this.p.x + sx, this.p.z + sz) - cao(this.p.x - sx, this.p.z - sz), 2 * l);
    this.nghieng += (ng2 - this.nghieng) * Math.min(1, dt * 7); this.m.root.rotation.set(-this.nghieng * .85, this.h, vm > 0 ? -xoay * .035 * Math.min(1, this.v / 4) : 0, 'YXZ');
    // Nhịp chân bám theo tốc độ thật để không trượt
    const nguong = L.di * 1.9;
    if (this.v > nguong && this.clipChay !== this.clipDi) this.m.play(this.clipChay, .3, Math.max(.65, this.v / L.chay * 1.05)); else if (this.v > .12) this.m.play(this.clipDi, .35, Math.max(.6, Math.min(1.9, this.v / L.di)));
    else this.m.play(this.tt === 'an' && this.m.act.Eating ? 'Eating' : this.clipNghi, .5, 1);
    this.k += dt; if (d < 45 || this.k > .12) { this.m.mixer.update(this.k); this.k = 0; } this.m.root.visible = d < 95;
  }
}
class Ca {
  constructor(id, L, m) { Object.assign(this, {id, L, m, p: m.root.position, h: rnd() * 6.283, v: .5}); this.moi(); this.p.set(this.dx, this.sau, this.dz); this.moi(); }
  moi() { for (let i = 0; i < 80; i++) { const [x, z] = quanhHo(rnd() * 6.283, rnd() * 17), y = cao(x, z); if (y < -.9) { this.dx = x; this.dz = z; this.sau = -.28 - rnd() * Math.min(1.1, -y - .75) ; return; } } }
  tam3(o) { return o.copy(this.p); }
  capNhat(dt, ng) {
    const d = Math.hypot(this.p.x - ng.p.x, this.p.z - ng.p.z), so = d < 3 && ng.p.y < 0; let m = Math.atan2(this.dx - this.p.x, this.dz - this.p.z);
    if (so) m = Math.atan2(this.p.x - ng.p.x, this.p.z - ng.p.z); else if (Math.hypot(this.dx - this.p.x, this.dz - this.p.z) < 1) this.moi();
    if (cao(this.p.x + Math.sin(this.h) * 1.2, this.p.z + Math.cos(this.h) * 1.2) > -.7) m = Math.atan2(HO.x - this.p.x, HO.z - this.p.z);
    this.h += THREE.MathUtils.clamp(goc(m - this.h) * 1.8, -2, 2) * dt; this.v += ((so ? 2.6 : .55 + .25 * Math.sin(U.t.value * .7 + this.dx)) - this.v) * dt * 2;
    this.p.x += Math.sin(this.h) * this.v * dt; this.p.z += Math.cos(this.h) * this.v * dt; this.p.y += (Math.max(this.sau, cao(this.p.x, this.p.z) + .3) - this.p.y) * dt; this.p.y = Math.min(this.p.y, -.2);
    this.m.root.rotation.y = this.h; this.m.play(so ? 'Swimming_Fast' : 'Swimming_Normal', .4, .7 + this.v * .5); this.m.mixer.update(dt); this.m.root.visible = d < 60;
  }
}
class Ong {
  constructor(id, L, m) { Object.assign(this, {id, L, m, p: m.root.position, s: rnd() * 99, dem: 0}); this.hoa = hoa[rnd() * hoa.length | 0]; this.p.copy(this.hoa); this.d = this.p.clone(); }
  tam3(o) { return o.copy(this.p).setY(this.p.y + .12); }
  capNhat(dt, ng) {
    if ((this.dem -= dt) < 0) { this.dem = 4 + rnd() * 6; const g = hoa.filter(h => h.distanceTo(this.p) < 14); this.hoa = g[rnd() * g.length | 0] || this.hoa; }
    const t = U.t.value + this.s; this.d.copy(this.hoa); this.d.x += Math.sin(t * 1.3) * .5; this.d.z += Math.cos(t * 1.7) * .5; this.d.y += .35 + Math.sin(t * 2.3) * .2;
    this.d.sub(this.p); const l = this.d.length(), q = Math.min(l, 2.2) * dt * 1.6; if (l > .05) { this.m.root.rotation.y += goc(Math.atan2(this.d.x, this.d.z) - this.m.root.rotation.y) * Math.min(1, dt * 4); this.p.addScaledVector(this.d, q / l); }
    this.p.y = Math.max(this.p.y, cao(this.p.x, this.p.z) + .3); this.m.mixer.update(dt * 1.4);
  }
}
// Chim và bướm: một hình cho cả đàn, cánh vỗ bằng shader
function dan(scene, L, id, geo, vo, buoc) {
  const mat = new THREE.MeshLambertMaterial({vertexColors: true, side: THREE.DoubleSide}), ph = new Float32Array(L.n);
  mat.onBeforeCompile = s => { s.uniforms.t = U.t; s.vertexShader = 'uniform float t;attribute float ph;\n' + s.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>\nfloat wa=${vo};float ax=abs(transformed.x);if(ax>.02*${L.chim ? '1.6' : '.3'}){transformed.y+=ax*sin(wa);transformed.x*=cos(wa);}`); };
  for (let i = 0; i < L.n; i++) ph[i] = rnd() * 50;
  geo.setAttribute('ph', new THREE.InstancedBufferAttribute(ph, 1));
  const im = new THREE.InstancedMesh(geo, mat, L.n); im.frustumCulled = false; im.castShadow = true; scene.add(im);
  const O = new THREE.Object3D(); O.rotation.order = 'YXZ';
  for (let i = 0; i < L.n; i++) { const e = {id, L, i, p: new V(), h: rnd() * 6, s: ph[i], tam3: o => o.copy(e.p), capNhat(dt, ng) { buoc(e, dt, O, ng); O.updateMatrix(); im.setMatrixAt(i, O.matrix); if (i === L.n - 1) im.instanceMatrix.needsUpdate = true; }}; sinhVat.push(e); }
}
function hinh(tris) { const p = [], c = [], k = new THREE.Color(); for (const [m, ...v] of tris) { k.set(m); for (const q of v) { p.push(...q); c.push(k.r, k.g, k.b); } } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(c, 3)); g.computeVertexNormals(); return g; }
const doi = (m, ...v) => [[m, ...v], [m, ...v.map(q => [-q[0], q[1], q[2]])]];

export async function thaSinhVat(scene, tick) {
  for (const [id, L] of Object.entries(LOAI)) {
    if (!L.mau) continue;
    const g = await load(L.mau); tick(); const nha = [choDat(L), choDat(L)];
    for (let i = 0; i < L.n; i++) {
      const m = spawn(g, {size: L.size * (.9 + rnd() * .2), by: L.ca ? 'z' : 'y'}); scene.add(m.root);
      if (L.ca) { m.inner.position.y -= m.cao / 2; sinhVat.push(new Ca(id, L, m)); }
      else if (L.bay) sinhVat.push(new Ong(id, L, m));
      else { const h = L.gan || id === 'cao' || id === 'chuot' ? choDat(L) : nha[id === 'hoang' ? i >> 1 : 0]; const t = new Thu(id, L, m, h); t.p.x += rnd() * 3 - 1.5; t.p.z += rnd() * 3 - 1.5; sinhVat.push(t); }
    }
  }
  const nv = '#1d2f55', nv2 = '#2c4678', tr = '#f3ead8', dc = '#b5532e';
  const chim = hinh([[nv, [0, .04, .2], [.032, 0, 0], [-.032, 0, 0]], [dc, [0, -.02, .2], [.032, 0, .02], [-.032, 0, .02]], [nv2, [0, .04, .2], [-.032, 0, 0], [0, .02, -.22]], [nv2, [0, .04, .2], [0, .02, -.22], [.032, 0, 0]], [tr, [.032, -.005, .02], [-.032, -.005, .02], [0, 0, -.2]], ...doi(nv, [.03, .015, .1], [.2, .02, .06], [.03, .015, -.06]), ...doi(nv2, [.2, .02, .06], [.44, .02, -.14], [.1, .017, -.03]), ...doi(nv, [0, .015, -.18], [.02, .012, -.2], [.07, .01, -.42])]);
  dan(scene, LOAI.en, 'en', chim, 'sin(t*15.+ph*3.)*.75*smoothstep(-.35,.25,sin(t*.8+ph))+.12', (e, dt, O) => {
    const t = U.t.value * .32 + e.s * .2, k = e.s * .37, x = HO.x - 6 + Math.sin(t + k) * (20 + e.i) + Math.sin(t * 2.3 + k) * 5, z = HO.z + 6 + Math.cos(t * .9 + k) * (17 + e.i) + Math.cos(t * 1.9) * 4, y = Math.max(cao(x, z), 0) + 5.5 + Math.sin(t * 1.7 + k * 2) * 3;
    const vx = x - e.p.x, vy = y - e.p.y, vz = z - e.p.z, h = Math.atan2(vx, vz), r = goc(h - e.h); e.h = h; e.p.set(x, y, z); O.position.copy(e.p); O.rotation.set(-Math.atan2(vy, Math.hypot(vx, vz) + 1e-5) * .7, h, THREE.MathUtils.clamp(-r / Math.max(dt, .005) * .5, -.8, .8)); O.scale.setScalar(1.5); });
  const vg = '#f6cf45', dn = '#2a2320', xb = '#3f7fc4';
  const buom = hinh([[dn, [0, .004, .05], [.006, 0, -.05], [-.006, 0, -.05]], ...doi(vg, [.004, 0, .03], [.1, 0, .085], [.075, 0, 0]), ...doi(dn, [.1, 0, .085], [.112, 0, .05], [.075, 0, 0]), ...doi(vg, [.004, 0, .02], [.075, 0, 0], [.02, 0, -.055]), ...doi(xb, [.075, 0, 0], [.068, 0, -.045], [.02, 0, -.055]), ...doi(dn, [.03, 0, -.052], [.045, 0, -.05], [.045, 0, -.09])]);
  dan(scene, LOAI.buom, 'buom', buom, 'sin(t*11.+ph*5.)*.95+.35', (e, dt, O) => {
    if (!e.nha || (e.dem -= dt) < 0) { const g = e.nha ? hoa.filter(h => h.distanceTo(e.nha) < 16) : hoa; e.nha = g[rnd() * g.length | 0]; e.dem = 5 + rnd() * 7; if (!e.p.y) e.p.copy(e.nha); }
    const t = U.t.value + e.s, x = e.nha.x + Math.sin(t * .9) * 1.3 + Math.sin(t * 3.7) * .18, z = e.nha.z + Math.cos(t * .7) * 1.3, y = e.nha.y + .45 + Math.sin(t * 1.9) * .3 + Math.sin(t * 6) * .07, a = Math.min(1, dt * .9), vx = (x - e.p.x) * a, vz = (z - e.p.z) * a;
    e.p.x += vx; e.p.z += vz; e.p.y += (y - e.p.y) * Math.min(1, dt * 2.5); e.h += goc(Math.atan2(vx, vz) - e.h) * Math.min(1, dt * 4); O.position.copy(e.p); O.rotation.set(-.25, e.h, 0); O.scale.setScalar(1.35); });
}
