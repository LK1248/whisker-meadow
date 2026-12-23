// Big meadow checks: trunk scratching, shared cat tree, balls and bushes, runaway with the brush in hand, ball hint.
window.__bigTest = async () => {
  const w = __wm, W = w.W, out = {}; if (w.Snd.ac) w.Snd.ac.suspend(); await new Promise(r => setTimeout(r, 2600)); try { w.endIntro(true); } catch (e) {}
  W.started = true; W.hints = false; W.homes.push(...Array.from({ length: Math.max(0, 5 - W.homes.length) }, () => ({ name: 'x', fam: 'x' })));
  Object.assign(W.stat, { brushTut: 1, brushTutT: 1, good: 9, pairDone: 1, buttTip: 1, blinkBack: 3, shows: 9, fills: 3, cleaned: 3, buys: 3, brush: 9, fairOwn: 3, fairT: 9e9, toyRep: 3, toyT: 1, gift: 1 });
  while (W.level < 4) w.SHOP.find(s => s.id === 'expand').buy(); W.tier.tree = 3; w.addItem('tree'); W.tier.ball = 1; w.addItem('ball'); w.addItem('ball');
  while (W.cats.length < 9) { const n = W.cats.length; (w.addCat || w.arriveStray)(); if (W.cats.length === n) break; }
  const tree = [...w.items].reverse().find(i => i.kind === 'tree'), balls = w.items.filter(i => i.kind === 'ball'); out.trunks = W.trunkIts.length; out.bushes = W.decoObst.filter(o => o[5] === 'bush').length; out.cats = W.cats.length;
  if (out.bushes) { const b = W.decoObst.find(o => o[5] === 'bush'); balls[0].pos.set(b[0] + 0.1, 0, b[1]); out.ballStart = 'in bush'; }
  let trunkScr = 0, treeScr = 0, maxOn = 0, up = 0, shotAt = null, inBush = 0; const prev = new Map(), t0 = performance.now();
  for (let i = 0; i < 30 * 900 && performance.now() - t0 < 38000; i++) {
    W.paused = false; for (const c of W.cats) { Object.assign(c.s, { full: 90, health: 95, aff: 60 }); }
    w.tickAll(1 / 30); const on = tree.occ.filter(Boolean).length; maxOn = Math.max(maxOn, on);
    if (i > 60 && W.decoObst.some(o => o[5] === 'bush' && balls.some(b => Math.hypot(b.pos.x - o[0], b.pos.z - o[1]) < o[2]))) inBush++;
    for (const c of W.cats) { const st = c.state; if (st !== prev.get(c)) { if (st === 'scratch') (c.useItem && c.useItem.kind === 'trunk') ? trunkScr++ : treeScr++; if (st === 'perch') up++; } prev.set(c, st); }
    const c = W.cats.find(c => c.state === 'scratch' && c.useItem && c.useItem.kind === 'trunk' && c.stT < 2.2); if (c && trunkScr >= 3) { shotAt = c; out.simMin = (i / 1800).toFixed(1); if (i > 30 * 300) break; }
    out.simMin = (i / 1800).toFixed(1);
  }
  Object.assign(out, { trunkScr, treeScr, climbs: up, maxOnTree: maxOn, framesBallInBush: inBush });
  // runaway found with the brush in hand
  const c = W.cats.find(c => c.age >= 1 && !c.away); w.setTool('brush'); w.reunionStart(c); out.toolAfterFind = W.tool; c.reunion = null; w.setCatState(c, 'idle', 1);
  if (shotAt) { const s = shotAt, u = W.trunkIts.reduce((a, b) => Math.hypot(a.pos.x - s.g.position.x, a.pos.z - s.g.position.z) < Math.hypot(b.pos.x - s.g.position.x, b.pos.z - s.g.position.z) ? a : b), p = u.pos; s.g.position.set(p.x + 0.56 + (0.18 * u.k - 0.19), 0, p.z); s.heading = -Math.PI / 2; s.scrQ = p.clone(); w.setCatState(s, 'scratch', 9); s.useItem = u; for (let i = 0; i < 60; i++) w.animateCat(s, 1 / 30, W.time + i / 30);
    w.camera.position.set(p.x + 1.2, 1.5, p.z + (p.z > 0 ? -3.4 : 3.4)); w.camera.lookAt(p.x + 0.2, 0.9, p.z); w.camera.updateMatrixWorld(); w.scene.updateMatrixWorld(); w.renderer.render(w.scene, w.camera); const im = new Image(); im.src = w.renderer.domElement.toDataURL(); im.id = 'sheet'; im.style.cssText = 'position:fixed;inset:0;z-index:99999;width:900px'; document.body.appendChild(im); }
  return out;
};
