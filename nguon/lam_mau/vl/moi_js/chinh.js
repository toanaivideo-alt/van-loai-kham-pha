// Vòng lặp chính: người chơi, camera, quét loài, sổ loài, thư viện mẫu
import * as THREE from 'three';
import {load, loadNguoi, spawn, KIEU} from './core.js';
import {dungTheGioi, cao, vatCan, U} from './thegioi.js';
import {LOAI, sinhVat, thaSinhVat} from './loai.js';
import {NHOM, DONGTAC} from './danhmuc.js';
const $ = i => document.getElementById(i), V = THREE.Vector3, lerp = THREE.MathUtils.lerp, clamp = THREE.MathUtils.clamp;
const nho = {doc(k, d) { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch { return d; } }, ghi(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch {} }};
const r = new THREE.WebGLRenderer({canvas: $('c'), antialias: true, powerPreference: 'high-performance'});
let px = Math.min(devicePixelRatio, 1.75); r.setPixelRatio(px); r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap; r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 1.02;
const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(55, 1, .1, 900);
const kich = () => { r.setSize(innerWidth, innerHeight, false); cam.aspect = innerWidth / innerHeight; cam.fov = cam.aspect < .8 ? 68 : 55; cam.updateProjectionMatrix(); }; addEventListener('resize', kich); kich();
let che = 'mo', W, buoc = 0; const TONG = 34, tick = () => { $('tai').firstElementChild.style.width = Math.min(100, ++buoc / TONG * 100) + '%'; };

/* ---------- Nhân vật ---------- */
const P = {p: new V(0, 0, 14), h: Math.PI, v: 0, vy: 0, dat: true, cui: false, on: 1, m: null};
let yaw = 0, pitch = .22, xa = 5.2, xaT = 5.2, quet = 0, dich = null, dangQuet = false;
const phim = {}, can = {x: 0, y: 0};
const thep = new THREE.MeshStandardMaterial({color: '#e9ede6', roughness: .35, metalness: .35}), cam1 = new THREE.MeshStandardMaterial({color: '#f08a2c', roughness: .5}), den = new THREE.MeshStandardMaterial({color: '#20343a', roughness: .4, metalness: .4}), sang = new THREE.MeshStandardMaterial({color: '#0b3b3a', emissive: '#4ff5dc', emissiveIntensity: 2});
const khoi = (g, m, x = 0, y = 0, z = 0) => { const o = new THREE.Mesh(g, m); o.position.set(x, y, z); o.castShadow = true; return o; };
// Gắn vật vào xương mà vẫn dựng theo mét và theo hướng của cả người
function gan(m, xuong, vat, lech) {
  let b; m.root.traverse(o => { if (o.isBone && o.name === xuong) b ||= o; }); if (!b) return;
  const h = new THREE.Group(); h.add(vat); h.position.copy(m.root.worldToLocal(b.getWorldPosition(new V()))).add(lech); m.root.add(h); m.root.updateMatrixWorld(true); b.attach(h);
}
async function doiNguoi(path, kieu = 0) {
  const g = await loadNguoi(path), m = spawn(g, {size: 1.72, kieu});
  m.root.updateMatrixWorld(true);
  for (const s of [1, -1]) { // giáp vai
    const o = new THREE.Group(), a = khoi(new THREE.SphereGeometry(.105, 14, 8, 0, 6.283, 0, 1.55), thep), v = khoi(new THREE.TorusGeometry(.102, .014, 6, 20), cam1); v.rotation.x = Math.PI / 2; a.scale.y = .8; o.add(a, v); o.rotation.z = -s * .5; gan(m, 'UpperArm' + (s > 0 ? 'L' : 'R'), o, new V(s * .025, .005, 0));
  }
  { const o = new THREE.Group(); o.add(khoi(new THREE.BoxGeometry(.1, .1, .1), den), khoi(new THREE.BoxGeometry(.108, .06, .06), sang)); gan(m, 'HandR', o, new V(0, .05, 0)); }
  if (P.m) scene.remove(P.m.root); P.m = m; m.root.traverse(o => { if (o.isSkinnedMesh) o.frustumCulled = false; }); scene.add(m.root); m.play('dung', 0);
}
const may = new THREE.Group(); { // máy bay quét đi theo
  may.add(khoi(new THREE.SphereGeometry(.13, 20, 14), thep), khoi(new THREE.SphereGeometry(.07, 16, 12), sang, 0, 0, .085)); const v = khoi(new THREE.TorusGeometry(.17, .02, 8, 28), cam1); v.rotation.x = Math.PI / 2; may.add(v);
  for (const s of [1, -1]) { const c = khoi(new THREE.CylinderGeometry(.075, .075, .012, 18), den, s * .23, .05, 0); may.add(c, khoi(new THREE.BoxGeometry(.1, .02, .03), thep, s * .17, .03, 0)); } scene.add(may); }
const tia = new THREE.Mesh(new THREE.ConeGeometry(1, 1, 28, 1, true).translate(0, -.5, 0).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({color: '#4ff5dc', transparent: true, opacity: .2, side: THREE.DoubleSide, depthWrite: false, blending: THREE.AdditiveBlending, fog: false})); tia.visible = false; scene.add(tia);

const t0 = new V(), t1 = new V(), t2 = new V();
function nguoi(dt) {
  let x = (phim.KeyD || phim.ArrowRight ? 1 : 0) - (phim.KeyA || phim.ArrowLeft ? 1 : 0) + can.x, y = (phim.KeyW || phim.ArrowUp ? 1 : 0) - (phim.KeyS || phim.ArrowDown ? 1 : 0) - can.y; const l = Math.hypot(x, y), co = l > .12 && che === 'choi';
  const dat = cao(P.p.x, P.p.z), boi = dat < -1.05 && P.p.y < .1, chay = phim.ShiftLeft || phim.ShiftRight || (l > .93 && can.x * can.x + can.y * can.y > .86);
  const vm = !co || dangQuet ? 0 : boi ? (chay ? 2.3 : 1.6) : P.cui ? 1.15 : (chay ? 5.6 : can.x || can.y ? 1.5 + l * 1.3 : 2.7) * (dat < -.35 ? .55 : 1);
  if (co && !dangQuet) { const a = Math.atan2(x, y) + yaw, d = Math.atan2(Math.sin(-a + Math.PI - P.h), Math.cos(-a + Math.PI - P.h)); P.h += d * Math.min(1, dt * 11); }
  if (dangQuet && dich) { dich.tam3(t0); const d = Math.atan2(t0.x - P.p.x, t0.z - P.p.z) - P.h; P.h += Math.atan2(Math.sin(d), Math.cos(d)) * Math.min(1, dt * 8); }
  P.v += (vm - P.v) * Math.min(1, dt * 9); if (P.v < .04) P.v = 0;
  P.p.x += Math.sin(P.h) * P.v * dt; P.p.z += Math.cos(P.h) * P.v * dt;
  for (const k of vatCan) { const dx = P.p.x - k.x, dz = P.p.z - k.z, m = k.r + .3; if (Math.abs(dx) < m && Math.abs(dz) < m) { const d = Math.hypot(dx, dz); if (d < m && d > .001) { P.p.x += dx / d * (m - d); P.p.z += dz / d * (m - d); } } }
  const rr = Math.hypot(P.p.x, P.p.z); if (rr > 82) { P.p.x *= 82 / rr; P.p.z *= 82 / rr; }
  const nen = Math.max(cao(P.p.x, P.p.z), boi ? -1.38 + Math.sin(U.t.value * 1.8) * .04 : -99);
  if (P.dat) { if (phim.Space && che === 'choi' && !boi && !dangQuet) { P.vy = 5; P.dat = false; } else P.p.y = boi || nen > P.p.y - .5 ? lerp(P.p.y, nen, Math.min(1, dt * (boi ? 5 : 18))) : (P.dat = false, P.p.y); }
  if (!P.dat) { P.vy -= 13.5 * dt; P.p.y += P.vy * dt; if (P.p.y <= nen) { P.p.y = nen; P.vy = 0; P.dat = true; } }
  P.on = P.v < .3 ? .55 : P.cui ? .4 : P.v > 3.6 ? 1.6 : 1;
  const m = P.m; m.root.position.copy(P.p); m.root.rotation.y = P.h;
  if (boi) m.play(P.v > .3 ? 'boi' : 'boidung', .35, P.v > .3 ? .6 + P.v * .3 : 1); else if (!P.dat && Math.abs(P.vy) > 1.2) m.play('nhay', .15); else if (dangQuet) m.play('quet', .2);
  else if (P.cui) m.play(P.v > .2 ? 'khom' : 'khomdung', .25, P.v > .2 ? Math.max(.5, P.v / 1.15) : 1); else if (P.v > 4) m.play('nuocrut', .2, P.v / 5.6); else if (P.v > 1.9) m.play('chay', .22, P.v / 3.1); else if (P.v > .15) m.play('di', .2, Math.max(.6, P.v / 1.35)); else m.play('dung', .3);
  m.mixer.update(dt);
  // máy bay quét lượn cạnh vai
  t0.set(Math.cos(P.h) * -.62, (P.cui || boi ? 1.25 : 1.85) + Math.sin(U.t.value * 2.1) * .06, Math.sin(P.h) * .62).add(P.p); may.position.lerp(t0, Math.min(1, dt * 5));
  if (dich && quet > 0) { dich.tam3(t1); may.lookAt(t1); tia.visible = true; tia.position.copy(may.position); tia.lookAt(t1); const d = t1.distanceTo(may.position), w = Math.max(.16, (dich.L.size || .3) * .34); tia.scale.set(w, w, d); tia.material.opacity = .07 + .035 * Math.sin(U.t.value * 22); }
  else { tia.visible = false; may.rotation.set(0, P.h + Math.sin(U.t.value * .8) * .3, 0); }
}
function mayAnh(dt) {
  xa += (xaT - xa) * Math.min(1, dt * 6); const c = Math.cos(pitch), tam = t1.set(P.p.x, P.p.y + (P.cui ? 1.05 : 1.45), P.p.z), vx = Math.sin(yaw), vz = Math.cos(yaw);
  tam.x += vz * .45; tam.z -= vx * .45; let k = xa; for (let i = 1; i <= 8; i++) { const s = xa * i / 8; if (cao(tam.x + vx * c * s, tam.z + vz * c * s) + .3 > tam.y + Math.sin(pitch) * s) { k = Math.max(1.1, s - xa / 8); break; } }
  t2.set(tam.x + vx * c * k, tam.y + Math.sin(pitch) * k, tam.z + vz * c * k); t2.y = Math.max(t2.y, cao(t2.x, t2.z) + .35, .3); cam.position.lerp(t2, che === 'choi' ? Math.min(1, dt * 14) : 1); cam.lookAt(tam);
}

/* ---------- Quét và sổ loài ---------- */
let so = nho.doc('vanloai-so', []); const daCo = id => so.includes(id), soLoai = Object.keys(LOAI).length;
const veNut = () => $('nSo').textContent = `Sổ loài ${so.length}/${soLoai}`; let hetThe = 0;
function gioiThieu(id, moi) { const L = LOAI[id], e = $('the'); e.innerHTML = `<h2>${L.ten}</h2><i>${L.kh}</i><p>${L.y}</p>${moi && so.length === soLoai ? '<p><b>Bạn đã tìm đủ 12 loài của khu rừng này!</b></p>' : ''}`; e.hidden = true; void e.offsetWidth; e.hidden = false; hetThe = 8; }
function timDich(dt) {
  const giu = phim.KeyE || phim.quet; let tot = 1e9, c = null;
  for (const s of sinhVat) { s.tam3(t0); const d = t0.distanceTo(P.p), max = s.L.chim ? 26 : s.L.buom || s.L.bay ? 9 : 17; if (d > max) continue; t2.copy(t0).project(cam); if (t2.z > 1 || Math.abs(t2.x) > .8 || Math.abs(t2.y) > .85) continue; const q = Math.hypot(t2.x, t2.y) * 9 + d * .45 + (daCo(s.id) ? 9 : 0) - (s === dich ? (quet > 0 ? 99 : 2) : 0); if (q < tot) { tot = q; c = s; } }
  if (c !== dich) { dich = c; quet = 0; } const e = $('ngam'); e.hidden = !dich; dangQuet = !!(giu && dich);
  if (!dich) return; quet = giu ? quet + dt / 1.25 : Math.max(0, quet - dt * 2);
  if (quet >= 1) { const id = dich.id, moi = !daCo(id); if (moi) { so.push(id); nho.ghi('vanloai-so', so); veNut(); } gioiThieu(id, moi); quet = 0; phim.KeyE = phim.quet = false; }
  dich.tam3(t0).project(cam); e.style.transform = `translate(${(t0.x + 1) / 2 * innerWidth}px,${(1 - t0.y) / 2 * innerHeight}px)`; $('vong').style.strokeDashoffset = 157 * (1 - quet); const n = daCo(dich.id) ? LOAI[dich.id].ten : 'Loài chưa biết'; if (e.lastElementChild.textContent !== n) e.lastElementChild.textContent = n;
}
function moSo() { che = 'so'; $('so').hidden = false; $('dsLoai').innerHTML = Object.entries(LOAI).map(([id, L]) => daCo(id) ? `<article><h3>${L.ten}</h3><i>${L.kh}</i><p>${L.y}</p><p><b>Ăn:</b> ${L.an}<br><b>Kẻ thù:</b> ${L.ke}</p></article>` : `<article class="an"><h3>Chưa tìm thấy</h3><p>${L.meo}</p></article>`).join(''); $('dongSo').focus(); }
const veRung = () => { $('so').hidden = $('tv').hidden = true; che = daVao ? 'choi' : 'mo'; $('mo').hidden = daVao; $('hud').hidden = !daVao; if (location.hash === '#thu-vien') history.replaceState(null, '', '#'); for (const k in phim) phim[k] = false; };

/* ---------- Thời tiết, giờ ---------- */
const TT = [['nang', 'Trời nắng'], ['mua', 'Trời mưa'], ['suong', 'Sương mù']], GIO = [[8, 'Buổi sáng'], [12, 'Buổi trưa'], [17.4, 'Hoàng hôn'], [22, 'Ban đêm']];
const tenGio = h => h < 5 || h >= 19 ? 'Ban đêm' : h < 6.8 ? 'Bình minh' : h < 11 ? 'Buổi sáng' : h < 14 ? 'Buổi trưa' : h < 16.8 ? 'Buổi chiều' : 'Hoàng hôn'; let lan = 0;
$('nTroi').textContent = TT[0][1]; $('nTroi').onclick = e => { const i = (TT.findIndex(x => x[0] === W.thoiTiet) + 1) % 3; W.thoiTiet = TT[i][0]; e.target.textContent = TT[i][1]; e.target.blur(); };
$('nGio').onclick = e => { W.gio = GIO.find(g => g[0] > W.gio + .3)?.[0] ?? 8; lan = 0; e.target.blur(); };

/* ---------- Thư viện mẫu ---------- */
const S2 = new THREE.Scene(), c2 = new THREE.PerspectiveCamera(32, 1, .1, 60); S2.background = new THREE.Color('#a9d8c6');
{ const h = new THREE.HemisphereLight('#fff', '#8fae8a', 1.7), s = new THREE.DirectionalLight('#fff3da', 3); s.position.set(3, 6, 5); s.castShadow = true; s.shadow.mapSize.set(1024, 1024); Object.assign(s.shadow.camera, {left: -3, right: 3, top: 3, bottom: -3}); s.shadow.bias = -.0005; s.shadow.normalBias = .02; const b = new THREE.Mesh(new THREE.CylinderGeometry(1.75, 1.9, .16, 56).translate(0, -.08, 0), new THREE.MeshStandardMaterial({color: '#f3ead0', roughness: .9})); b.receiveShadow = true; S2.add(h, s, b); }
const T = {m: null, path: '', kieu: 0, xoay: .6, keo: 0, lan: 0};
$('ben').innerHTML = NHOM.map(([n, d, ds]) => `<h3>${n} (${ds.length})</h3>` + ds.map(([f, t]) => `<button data-p="${(d === 'nguoi' ? '' : d + '/') + f}" data-g="${d}">${t}</button>`).join('')).join('');
$('mau').innerHTML = KIEU.map((k, i) => `<button aria-label="Màu ${k.ten}" title="${k.ten}" data-k="${i}" style="background:${k.css}"></button>`).join('');
async function xem(path, nhom, kieu = 0) {
  const lan = ++T.lan, ng = nhom === 'nguoi'; let g; try { g = await (ng ? loadNguoi(path) : load(path)); } catch (e) { $('ten').textContent = 'Không tải được mẫu này'; return; } if (lan !== T.lan) return;
  if (T.m) S2.remove(T.m.root); const m = spawn(g, {size: ng ? 2.1 : 2.3, by: ng ? 'y' : 'max', kieu}); if (nhom === 'ca') m.root.position.y = .35; S2.add(m.root); Object.assign(T, {m, path, nhom, kieu});
  for (const b of $('ben').querySelectorAll('button')) { const c = b.dataset.p === path; b.setAttribute('aria-pressed', c); if (c) $('ten').textContent = b.textContent; }
  for (const b of $('mau').children) b.setAttribute('aria-pressed', +b.dataset.k === kieu);
  const ds = Object.keys(m.act).map(k => [k, DONGTAC[k] || DONGTAC[k.split('_').slice(1).join('_')] || DONGTAC[k.replace(/\.\d+$/, '')]]).filter(x => x[1]).slice(0, 9);
  $('dt').innerHTML = ds.map(([k, t]) => `<button data-d="${k}">${t}</button>`).join(''); $('dung').hidden = !ng; const d0 = ds.find(x => /^(Đi|Bơi|Bay)$/.test(x[1])) || ds[0]; if (d0) chon(d0[0]);
}
const chon = k => { T.m.play(k, .25); for (const b of $('dt').children) b.setAttribute('aria-pressed', b.dataset.d === k); };
$('ben').onclick = e => { const b = e.target.closest('button'); if (b) xem(b.dataset.p, b.dataset.g, T.kieu); }; $('mau').onclick = e => { const b = e.target.closest('button'); if (b) xem(T.path, T.nhom, +b.dataset.k); }; $('dt').onclick = e => { const b = e.target.closest('button'); if (b) chon(b.dataset.d); };
$('dung').onclick = async () => { nho.ghi('vanloai-nguoi', [T.path, T.kieu]); if (P.m) await doiNguoi(T.path, T.kieu); veRung(); };
function moTV() { che = 'tv'; $('tv').hidden = false; $('mo').hidden = $('hud').hidden = $('so').hidden = true; $('dongTV').textContent = daVao ? 'Về rừng' : 'Trở lại'; if (location.hash !== '#thu-vien') history.replaceState(null, '', '#thu-vien'); if (!T.m) xem('thu/Fox', 'thu'); }

/* ---------- Điều khiển ---------- */
let daVao = false; $('vao').onclick = () => { daVao = true; veRung(); }; $('moTV').onclick = $('nTV').onclick = moTV; $('dongTV').onclick = $('dongSo').onclick = veRung; $('nSo').onclick = moSo; $('xoaSo').onclick = () => { so = []; nho.ghi('vanloai-so', so); veNut(); moSo(); }; addEventListener('hashchange', () => location.hash === '#thu-vien' ? moTV() : che === 'tv' && veRung());
addEventListener('keydown', e => { if (e.ctrlKey || e.metaKey) return; if (e.code === 'Escape' && (che === 'so' || che === 'tv')) return veRung(); if (che !== 'choi') return; if (/^(Space|Arrow)/.test(e.code)) e.preventDefault(); if (e.repeat) return; phim[e.code] = true; if (e.code === 'KeyC') cui(); if (e.code === 'KeyJ') moSo(); }); addEventListener('keyup', e => phim[e.code] = false); addEventListener('blur', () => { for (const k in phim) phim[k] = false; });
function cui() { P.cui = !P.cui; $('cCui').setAttribute('aria-pressed', P.cui); }
let keo = null; const cv = $('c'); cv.onpointerdown = e => { if (keo) return; keo = {id: e.pointerId, x: e.clientX, y: e.clientY}; try { cv.setPointerCapture(e.pointerId); } catch {} }; cv.onpointermove = e => { if (keo?.id !== e.pointerId) return; const dx = e.clientX - keo.x, dy = e.clientY - keo.y; keo.x = e.clientX; keo.y = e.clientY; if (che === 'tv') T.xoay += dx * .01; else if (che === 'choi') { yaw -= dx * .0052; pitch = clamp(pitch + dy * .004, -.35, 1.2); } }; cv.onpointerup = cv.onpointercancel = () => keo = null; cv.addEventListener('wheel', e => { xaT = clamp(xaT * (1 + Math.sign(e.deltaY) * .1), 2.4, 11); }, {passive: true});
{ const c = $('can'); let id = null; const d = e => { const b = c.getBoundingClientRect(); let x = (e.clientX - b.left - 62) / 48, y = (e.clientY - b.top - 62) / 48; const l = Math.max(1, Math.hypot(x, y)); can.x = x / l; can.y = y / l; c.firstElementChild.style.transform = `translate(${can.x * 36}px,${can.y * 36}px)`; }; c.onpointerdown = e => { id = e.pointerId; c.setPointerCapture(id); d(e); }; c.onpointermove = e => { if (e.pointerId === id) d(e); }; c.onpointerup = c.onpointercancel = () => { id = null; can.x = can.y = 0; c.firstElementChild.style.transform = ''; };
  const giu = (b, k) => { $(b).onpointerdown = () => phim[k] = true; $(b).onpointerup = $(b).onpointercancel = $(b).onpointerleave = () => phim[k] = false; }; giu('cQuet', 'quet'); giu('cNhay', 'Space'); $('cCui').onclick = cui; }

/* ---------- Vòng lặp ---------- */
function mot(dt) {
  if (che === 'tv') { c2.aspect = innerWidth / innerHeight; const h = c2.aspect < .9; c2.position.set(0, 1.9, h ? 11 : 7.6); c2.lookAt(0, h ? -.3 : .55, 0); c2.setViewOffset(innerWidth, innerHeight, -Math.min(300, innerWidth * .42) / 2, 0, innerWidth, innerHeight); if (!keo) T.xoay += dt * .35; if (T.m) { T.m.root.rotation.y = T.xoay; T.m.mixer.update(dt); } r.render(S2, c2); return; }
  if (!W || !P.m) return; if (che === 'so') return;
  if (che === 'mo') { yaw = .5 + Math.sin(U.t.value * .07) * .35; pitch = .16; }
  nguoi(dt); mayAnh(dt); W.capNhat(dt, P.p, cam); for (const s of sinhVat) s.capNhat(dt, P);
  if (che === 'choi') timDich(dt); if (hetThe > 0 && (hetThe -= dt) <= 0) $('the').hidden = true; if ((lan -= dt) < 0) { lan = 1; const t = tenGio(W.gio); if ($('nGio').textContent !== t) $('nGio').textContent = t; }
  r.render(scene, cam);
}
let truoc = 0, tb = 16, bac = 0, dem = 0; function lap(t) { if (!window.__dung) requestAnimationFrame(lap); const d = t - truoc; truoc = t; mot(Math.min(.05, d / 1000)); if (d < 200 && che === 'choi') { tb += (d - tb) * .03; if (++dem > 150 && tb > 27 && bac < 3) { bac++; dem = 0; tb = 16; if (bac === 2) W.nhe(); px = [0, 1, .8, .65][bac]; r.setPixelRatio(Math.min(px, devicePixelRatio)); kich(); } } }
window.__test = {mot, P, sinhVat, THREE, cam, r, T, xem, get W() { return W; }, nhin(y, p, x) { yaw = y; pitch = p; xa = xaT = x; }, phim, gioiThieu};
if (location.hash === '#thu-vien') moTV(); veNut(); requestAnimationFrame(lap);
try { const w = await dungTheGioi(scene, tick); P.p.y = cao(0, 14); const [n, k] = nho.doc('vanloai-nguoi', ['nu/Adventurer', 0]); await doiNguoi(n, k).catch(() => doiNguoi('nu/Adventurer')); tick(); may.position.set(1, 3, 14); await thaSinhVat(scene, tick); W = w; $('tai').hidden = true; $('vao').disabled = false; $('vao').textContent = 'Vào rừng'; }
catch (e) { console.error(e); $('vao').textContent = 'Không tải được, hãy mở lại trang'; }
