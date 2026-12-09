/* Crowded test scene for clipscan.js: call clipScene(n) after the game starts (fresh save). Seeded so before/after runs match. */
(function(){
  window.clipScene = function(n, seed){
    const w = window.__wm, W = w.W; n = n || 14; let s = seed || 7;
    const R = () => { s = (s * 16807) % 2147483647; return (s - 1) / 2147483646; };
    Math.random = R;
    if (w.intro && w.intro.c && w.endIntro) w.endIntro(true);
    const kinds = ['bed', 'bed', 'perch', 'tree', 'bowl', 'litter'];
    for (const k of kinds) { try { w.addItem(k); } catch (e) {} }
    const bases = ['orange', 'grey', 'white', 'black', 'cream'];
    for (let i = W.cats.length; i < n; i++) w.makeCat({ coat: { base: bases[i % 5], pattern: 'solid', eye: 0x8fd14f }, age: i % 4 === 0 ? 0.5 : 1, x: (R() - 0.5) * 4, z: (R() - 0.5) * 4, s: { aff: 70, health: 80, full: 50, fun: 50, groom: 50 } });
    W.stat.pairDone = 1; if (w.pl) w.pl.done = true;
    return W.cats.length + ' cats, items ' + w.items.map(i => i.kind).join(',');
  };
})();
/* clipDiag(secs, th, minFrames): runs the game and logs overlaps deeper than th that last minFrames+ frames, with the details collide() looks at */
(function(){
  window.clipDiag = function(secs, th, minF){
    const w = window.__wm, W = w.W; th = th || 0.12; minF = minF || 8;
    const run = {}, out = [], seen = new Set();
    const inf = c => ({ n: c.name, st: c.state, y: +c.g.position.y.toFixed(2), sc: +c.g.scale.x.toFixed(2), pin: !!c.pinP, use: c.useItem ? c.useItem.kind : '', hop: +(c.hopT || 0).toFixed(2), leap: !!c.leap, vault: !!c.vault, sit: !!c.sit, sp: +(c.speed || 0).toFixed(2), h: +c.heading.toFixed(2), x: +c.g.position.x.toFixed(2), z: +c.g.position.z.toFixed(2), boopP: c.boopP ? c.boopP.name : '', kind: c.boopKind || '' });
    for (let k = 0; k < secs * 30; k++) {
      w.tickAll(1 / 30);
      const now = new Set();
      for (const h of clipScan(th)) {
        const key = h.a.name + '|' + h.b.name; now.add(key); run[key] = (run[key] || 0) + 1;
        if (run[key] === minF && !seen.has(key + h.a.state + h.b.state)) { seen.add(key + h.a.state + h.b.state);
          out.push({ t: +W.time.toFixed(1), pen: +h.pen.toFixed(2), kind: h.kind, d: +Math.hypot(h.a.g.position.x - h.b.g.position.x, h.a.g.position.z - h.b.g.position.z).toFixed(2), a: inf(h.a), b: inf(h.b), P: w.P && w.P.mode }); }
      }
      for (const key in run) if (!now.has(key)) delete run[key];
    }
    return out;
  };
})();
