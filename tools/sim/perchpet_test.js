// Pets a cat on a perch with real pointer events and reports where it is on screen and whether it stays. __perchPet('tree',3,40)
window.__perchPet = async (kind = 'tree', tier = 3, secs = 40, off = 0.35) => {
  const w = __wm, W = w.W; if (w.Snd.ac) w.Snd.ac.suspend();
  if (!window.__pp) { window.__pp = 1; await new Promise(r => setTimeout(r, 2600)); try { w.endIntro(true); } catch (e) {} }
  W.started = true; W.hints = false; W.paused = false; W.time = Math.max(W.time, 300);
  Object.assign(W.stat, { brushTut: 1, brushTutT: 0, good: 9, pairDone: 1, blinkBack: 3, buttTip: 1, shows: 9, fairOwn: 3, fairT: 9e9, slowTip: 1 });
  const cv = w.renderer.domElement, c = W.cats.find(k => k.age >= 1), step = n => { for (let i = 0; i < n; i++) { W.paused = false; for (const o of W.cats) if (o !== c) o.away = 9999; c.away = 0; Object.assign(c.s, { full: 90, health: 95, aff: 70 }); w.tickAll(1 / 30); } };
  for (const o of W.cats) if (o !== c) { o.away = 9999; o.g.visible = false; }
  for (const i of w.items) if (['tree', 'gym'].includes(i.kind)) i.pos.x = 99;
  W.tier[kind] = tier; w.addItem(kind); const it = [...w.items].reverse().find(i => i.kind === kind); it.pos.set(0.6, 0, -0.4); const k = it.spots.length - 1;
  c.leaveT = 0; c.petAcc = 0; c.petU = -99; c.over = 0; c.climb = null; w.setTool('hand'); c.g.position.copy(w.spotW(it, k)); w.setCatState(c, 'perch', 5); c.perchY = it.spots[k][1]; c.useItem = it; it.occ[k] = c; step(20);
  const H = innerHeight, WW = innerWidth, scr = () => { const v = c.g.position.clone(); v.y += off; return w.toScreen(v); };
  const ev = (t, x, y) => cv.dispatchEvent(new PointerEvent(t, { bubbles: true, cancelable: true, pointerId: 1, pointerType: 'touch', isPrimary: true, button: t === 'pointermove' ? -1 : 0, buttons: t === 'pointerup' ? 0 : 1, clientX: x, clientY: y }));
  const out = { start: Math.round(scr().y / H * 100) + '%', ys: [], minY: 999, maxY: 0, maxStep: 0, left: null, states: {} }; let last = null, s = scr();
  ev('pointerdown', s.x - 30, s.y); const t0 = performance.now(); let i = 0, el = 0;
  while ((el = (performance.now() - t0) / 1000) < Math.min(secs, 25)) { // real time for the stroke speed; the game runs alongside
    await new Promise(r => setTimeout(r, 30)); step(1); s = scr(); const a = el * 2 * Math.PI / 1.6, amp = Math.min(70, w.catScreenH(c) * 0.3); ev('pointermove', s.x + Math.sin(a) * amp, s.y); i++;
    const y = s.y / H * 100; if (last != null) out.maxStep = Math.max(out.maxStep, Math.abs(y - last)); last = y; out.minY = Math.min(out.minY, y); out.maxY = Math.max(out.maxY, y); if (i % 60 === 0) out.ys.push(Math.round(y));
    out.states[c.state + (c.climb ? '-climb' : '')] = (out.states[c.state + (c.climb ? '-climb' : '')] || 0) + 1; if (c.state !== 'perch' && out.left == null) out.left = (i / 30).toFixed(1) + 's ' + c.state;
  }
  out.gameSecs = (i / 30).toFixed(1); out.dist = +w.cam.dist.toFixed(2); out.purr = +c.purr.toFixed(2); out.petRecent = +(W.time - (c.petU ?? -99)).toFixed(1); ev('pointerup', s.x, s.y);
  out.minY = Math.round(out.minY); out.maxY = Math.round(out.maxY); out.maxStep = +out.maxStep.toFixed(1); window.__pc = c; window.__step = step;
  return out;
};
// afterwards: the finger is up; the cat gets down by itself with a jump, and the camera settles
window.__afterPet = () => { const w = __wm, c = window.__pc, log = []; let was = null, y0 = null; for (let i = 0; i < 30 * 25; i++) { window.__step(1); const st = c.state + (c.climb ? (c.climb.down ? '-down' : '-up') : ''); if (st !== was) { log.push((i / 30).toFixed(1) + ' ' + st + ' y' + c.g.position.y.toFixed(2)); was = st; } if (c.state === 'idle' && y0 == null) y0 = i; } return { log: log.slice(0, 8), lift: +(w.cam.li.y).toFixed(3) }; };
