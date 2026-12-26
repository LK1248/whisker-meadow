// Going-home walk: adopt singles and bonded pairs, families of 2-4, both gates. How long from the goodbye until everyone is in the car?
window.__car = async (runs = 12, seed = 1, limit = 60, pairs = null) => {
  const w = __wm, W = w.W; if (w.Snd.ac) w.Snd.ac.suspend(); if (!window.__cr) { window.__cr = 1; await new Promise(r => setTimeout(r, 2600)); try { w.endIntro(true); } catch (e) {} }
  { let x = seed * 7919 + 1; Math.random = () => { x ^= x << 13; x >>>= 0; x ^= x >>> 17; x ^= x << 5; x >>>= 0; return x / 4294967296; }; }
  W.started = true; W.hints = false; W.time = Math.max(W.time, 2000); Object.assign(W.stat, { brushTut: 1, brushTutT: 0, good: 9, pairDone: 1, blinkBack: 3, buttTip: 1, shows: 9, fairOwn: 3, fairT: 9e9 });
  if (!W.homes.length) W.homes.push({ name: 'x', coat: '', fam: '', line: '', shown: true });
  const out = [];
  for (let n = 0; n < runs; n++) {
    const pair = pairs == null ? n % 2 === 0 : pairs; W.pickHome = false; let g = 0; while (W.cats.length < 14) { const c = w.makeCat({ age: 1, coat: { base: ['orange', 'black', 'grey'][W.cats.length % 3], pattern: 'solid', eye: 0x8fd14f }, x: Math.random() * 6 - 3, z: Math.random() * 6 - 3 }); if (!W.cats.includes(c)) W.cats.push(c); } for (const c of W.cats) c.age = Math.max(c.age, 1); while (W.family && g++ < 6000) { w.dayAt(0.3); w.tickAll(1 / 30); } if (W.family) { out.push('OLD FAMILY STUCK'); break; }
    for (const c of W.cats) if (c.age >= 1 && !c.leaving) c.g.scale.setScalar([0.9, 1, 1.04, 1.12, 1.2][n % 5]); const cs = W.cats.filter(c => c.age >= 1 && !(c.away > 0) && !c.outside && !c.leaving && !c.carried && ['idle', 'walk', 'watch', 'groom', 'sleep', 'flop'].includes(c.state)).slice(0, 2); if (cs.length < 2) { out.push('no cats'); break; }
    for (const c of cs) { c.s.aff = 95; c.s.health = 95; c.s.groom = 95; c.fleas = false; c.forever = false; c.fairs = 0; c.arrivedAt = W.time - 999; }
    w.spawnFamily(W.stat.gate2 && n % 4 > 1 ? 8 : 0); const f = W.family; if (!f) { out.push('no family'); break; }
    g = 0; while (!f.atGate && g++ < 3000) { w.dayAt(0.3); w.tickAll(1 / 30); }
    if (pair) { w.addBond(cs[0], cs[1], 100); } f.cat = cs[0]; f.mate = pair ? cs[1] : null; const gx = f.gx || 0, h = w.LV().half;
    cs[0].g.position.set(gx + (pair ? -0.6 : [0, -0.2, 0.2, -0.6][n % 8 >> 1]), 0, -h + 0.85); if (pair) cs[1].g.position.set(gx + 0.95, 0, -h + 0.95);
    f.state = 'greet'; f.greetT = 0.01; f.decided = true; f.match = true; w.setCatState(cs[0], 'greet'); if (pair) w.setCatState(cs[1], 'greet');
    let t = 0, touch = 0, at = ''; const ends = []; while (W.family === f && t < limit) { w.dayAt(0.3); W.paused = false; w.tickAll(1 / 30); t += 1 / 30; if (Math.abs(t - 26) < 0.017) at = ' at26: ' + (f.cats || []).filter(c => W.cats.includes(c)).map(c => c.state + '@' + (c.g.position.x - gx).toFixed(1) + ',' + (c.g.position.z + h).toFixed(1) + '>' + (c.path || []).map(q => (q.x - gx).toFixed(1) + ',' + (q.z + h).toFixed(1)).join('>')).join(' | '); for (const c of (f.cats || [])) { if (!W.cats.includes(c)) { if (!ends.includes(c)) { ends.push(c); const q = c.g.position; if (Math.hypot(q.x - gx - (gx ? 3.6 : -3.6), q.z + h + (gx ? 9.2 : 8.2)) > 0.8) ends.bad = ' VANISHED at ' + (q.x - gx).toFixed(1) + ',' + (q.z + h).toFixed(1); ends['t' + ends.length] = t.toFixed(0); } continue; } for (const m of f.members) touch = Math.max(touch, 0.3 - Math.hypot(m.g.position.x - c.g.position.x, m.g.position.z - c.g.position.z)); } }
    const left = (f.cats || []).filter(c => W.cats.includes(c)); out.push(`${pair ? 'pair' : 'one'} sc${cs[0].g.scale.x.toFixed(2)} fam${f.members.length} g${gx ? 2 : 1} ` + (W.family === f ? `STUCK cats left ${left.length} ` + left.map(c => c.state + '@' + (c.g.position.x - gx).toFixed(1) + ',' + (c.g.position.z + h).toFixed(1)).join(' ') : t.toFixed(0) + 's (' + (ends.t1 || '-') + ',' + (ends.t2 || '-') + ')') + (ends.bad || '') + (at.length > 8 ? at : '') + (touch > 0.02 ? ' touch' + touch.toFixed(2) : ''));
    if (W.family === f) { for (const c of left) { c.leaving = false; c.outside = false; w.setCatState(c, 'idle', 1); c.g.position.set(0, 0, 0); } f.cats = []; for (const m of f.members) { m.route = []; m.target.copy(m.g.position); } }
    if (W.cats.length < 6) break;
  }
  return out;
};
