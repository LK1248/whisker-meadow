// Rain roofs keep clear of the gate at every meadow size: buys the full set of roofs, with other items around. __roofs(runs)
window.__roofs = runs => { const w = __wm, W = w.W, items = w.items, out = []; const kinds = ['shelter', 'tree', 'bed', 'bowl', 'litter', 'ball', 'nip', 'gym'];
  for (let l = 1; l <= 8; l++) { W.level = l; w.buildDecor(); const r = { l, roofs: 0, atGate: 0, close: 0, moved: 0, stayed: 0, water: 0 };
    for (let k = 0; k < runs; k++) { const keep = items.slice(); const add = (q, p) => { const it = w.addItem(q, p); return it; };
      for (const q of ['tree', 'bed', 'bowl', 'litter']) add(q); const n = Math.max(1, Math.round(w.LV().cap / 7)), S = []; for (let i = 0; i < n; i++) S.push(add('shelter'));
      for (const s of S) { r.roofs++; if (w.roofAtGate(s.pos.x, s.pos.z)) r.atGate++; for (const o of items) if (o !== s && Math.hypot(o.pos.x - s.pos.x, o.pos.z - s.pos.z) < 1.1) { r.close++; break; } }
      S[0].pos.set(0.3, 0, -w.LV().half + 2); w.roofsOffGate(); if (w.roofAtGate(S[0].pos.x, S[0].pos.z)) r.stayed++; else r.moved++;
      for (const it of items.slice()) if (!keep.includes(it)) { it.pos.y = -99; (it.mesh || {}).visible = false; if (it.mesh && it.mesh.parent) it.mesh.parent.remove(it.mesh); items.splice(items.indexOf(it), 1); } }
    out.push(JSON.stringify(r)); } return out; };
