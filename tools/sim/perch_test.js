// Cat tree and gym checks: run in the game page (fetch + eval), adds an overlay contact sheet.
// __treeTest('scratch') | ('rest') | ('jump', tier, perch) | ('gym', 1, perch) | ('stats')
window.__treeTest = async (mode, tier = 1, k0 = 0) => {
  const w = __wm, W = w.W; if (w.Snd.ac) w.Snd.ac.suspend();
  await new Promise(r => setTimeout(r, window.__treeReady ? 50 : 2600)); window.__treeReady = 1; try { w.endIntro(true); } catch (e) {}
  Object.assign(W.stat, { brushTut: 1, brushTutT: 0, good: 9, pairDone: 1, blinkBack: 3, buttTip: 1, shows: 9, fairOwn: 3, fairT: W.time }); W.hints = false;
  document.getElementById('sheet')?.remove();
  const sheet = document.createElement('canvas'); sheet.id = 'sheet'; sheet.width = 1000; sheet.height = 750; sheet.style.cssText = 'position:fixed;inset:0;z-index:99999;width:1000px;height:750px;background:#fff';
  const X = sheet.getContext('2d'), cv = w.renderer.domElement, cam = w.camera; let n = 0;
  const shot = (it, ang, lab, D = 5) => { const p = it.pos; cam.position.set(p.x + Math.sin(ang) * D, 2.6, p.z + Math.cos(ang) * D); cam.lookAt(p.x, it.kind === 'gym' ? 1.5 : 1.15, p.z); cam.updateMatrixWorld(); w.scene.updateMatrixWorld(); w.renderer.render(w.scene, cam);
    const s = Math.min(cv.width, cv.height); X.drawImage(cv, (cv.width - s) / 2, (cv.height - s) / 2, s, s, (n % 4) * 250, Math.floor(n / 4) * 250, 250, 250); X.fillStyle = '#000'; X.font = '15px sans-serif'; X.fillText(lab, (n % 4) * 250 + 6, Math.floor(n / 4) * 250 + 18); n++; };
  const c = W.cats.find(k => k.age >= 1); for (const o of W.cats) if (o !== c) { o.g.visible = false; o.away = 9999; }
  const rm = it => { it.pos.x = 99; if (it.mesh) it.mesh.visible = false; it.occupant = {}; it.occ = it.spots.map(() => ({})); };
  for (const i of [...w.items]) if (i.kind === 'tree' || i.kind === 'gym') rm(i);
  const mk = (kind, t) => { W.tier[kind] = t; w.addItem(kind); const it = [...w.items].reverse().find(i => i.kind === kind); it.pos.set(0, 0, 0); return it; };
  // how far the head or body goes into a trunk, in metres (negative = clear)
  const v = new THREE.Vector3(), clash = it => { w.scene.updateMatrixWorld(); const sc = c.g.scale.x; let m = -9; for (const [o, r] of [[c.head, 0.27], [c.bodyM, 0.26]]) { o.getWorldPosition(v); for (const [x, z, h] of w.trunks(it)) if (v.y - r * sc < h) m = Math.max(m, r * sc + 0.1 - Math.hypot(v.x - x, v.z - z)); } return m; };
  const res = [], KINDS = [['tree', 1], ['tree', 2], ['tree', 3], ['gym', 1]];
  if (mode === 'scratch') for (const [kind, t] of KINDS) { const it = mk(kind, t), off = 0.3 + 0.26 * c.g.scale.x, back = kind === 'gym' || t >= 2, q = w.scrPole(it, c.g.position);
    c.g.position.set(q.x + (back ? 0 : off), 0, q.z + (back ? -off : 0)); c.scrQ = q; c.heading = Math.atan2(q.x - c.g.position.x, q.z - c.g.position.z); w.setCatState(c, 'scratch', 99); c.useItem = it; it.occupant = c;
    for (let i = 0; i < 90; i++) w.animateCat(c, 1 / 30, i / 30);
    shot(it, back ? 1.8 : 0.2, 'scratch ' + kind + t); shot(it, back ? 3.9 : 0.9, ''); w.setCatState(c, 'idle', 1); rm(it); }
  else if (mode === 'rest') for (const [kind, t] of KINDS) { const it = mk(kind, t); for (let k = 0; k < it.spots.length; k++) { c.g.position.copy(w.spotW(it, k)); w.setCatState(c, 'perch', 99); c.perchY = it.spots[k][1]; c.useItem = it; it.occ[k] = c; c.climb = null; c.heading = 0.6;
      for (let i = 0; i < 60; i++) w.tickAll(1 / 30); res.push(kind + t + ' perch ' + k + ' into trunk ' + clash(it).toFixed(2)); shot(it, 0.35, kind + t + ' perch ' + k); it.occ[k] = null; c.useItem = null; } w.setCatState(c, 'idle', 1); rm(it); }
  else if (mode === 'stats') for (const [kind, t] of KINDS) { const it = mk(kind, t), D = kind === 'gym' ? 1.75 : 1.2, hit = {}, bad = []; let stuck = 0, runs = 0;
    for (let a = 0; a < 24; a++) { const th = a / 24 * Math.PI * 2; c.g.position.set(Math.sin(th) * D, 0, Math.cos(th) * D); const k = w.perchPick(it, c.g.position); if (k < 0) { hit.none = (hit.none || 0) + 1; continue; } hit[k] = (hit[k] || 0) + 1; runs++;
      w.setCatState(c, 'perch', 1); c.heading = th + Math.PI; c.perchY = it.spots[k][1]; w.climbStart(c, it, k); c.useItem = it; it.occ[k] = c; let worst = -9, at = '', i = 0;
      for (; i < 240 && c.state === 'perch'; i++) { w.tickAll(1 / 30); if (c.state !== 'perch') break; const m = clash(it); if (m > worst) { worst = m; at = c.climb ? (c.climb.down ? 'down' : 'up') + (c.climb.q || 0).toFixed(1) : 'rest'; } }
      if (i >= 240) stuck++; if (worst > 0.06) bad.push(k + ' ' + at + ' ' + worst.toFixed(2)); if (c.state !== 'idle') w.setCatState(c, 'idle', 1); it.occ = it.spots.map(() => null); }
    res.push(kind + t + ' climbs ' + runs + ' perches ' + JSON.stringify(hit) + ' stuck ' + stuck + ' into trunk: ' + (bad.join(', ') || 'none')); rm(it); }
  else { const it = mk(mode === 'gym' ? 'gym' : 'tree', tier); for (let a = 0; a < 40; a++) { const th = 0.4 + a * 0.5, D = mode === 'gym' ? 1.75 : 1.2; c.g.position.set(Math.sin(th) * D, 0, Math.cos(th) * D); if (w.leapClear(it, c.g.position, w.spotW(it, k0))) break; }
    w.setCatState(c, 'perch', 1.2); c.perchY = it.spots[k0][1]; w.climbStart(c, it, k0); c.useItem = it; it.occ[k0] = c; let was = null, end = 0;
    for (let i = 0; i < 400 && n < 12; i++) { w.tickAll(1 / 30); const q = c.climb, key = q ? q.i + (q.down ? 'd' : 'u') + (q.t < -0.4 ? 'look' : q.t < -0.05 ? 'a' : q.t < 0.14 ? 'b' : q.t < 0.3 ? 'c' : q.t < 0.45 ? 'd' : 'e') : c.state === 'perch' ? 'rest' : 'done'; if (key !== was) { was = key; if (tier < 9 && !(mode === 'down' && !/d|done/.test(key))) shot(it, 0.9, key + ' y' + c.g.position.y.toFixed(2)); } if (key === 'done' && ++end > 12) break; } }
  document.body.appendChild(sheet); return res;
};
