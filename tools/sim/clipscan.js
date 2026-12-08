/* Clip scanner for Whisker Meadow (paste into the page console / javascript_tool after the game is running).
   Approximates each cat by 3D spheres (3 along the body, 1 for the head, from the real mesh world matrices)
   and reports pairs whose spheres overlap by more than TH (in world units), with both cats' states. */
(function(){
  const w = window.__wm, W = w.W, T = window.THREE;
  const v = new T.Vector3();
  function spheres(c){
    const s = c.g.scale.x, out = [];
    c.g.updateMatrixWorld(true);
    for (const z of [-0.28, 0, 0.28]) { v.set(0, 0, z); c.core.localToWorld(v); out.push([v.x, v.y, v.z, 0.30 * s, 'body']); }
    const hs = c.head.scale.x; v.set(0, 0, 0.02); c.head.localToWorld(v); out.push([v.x, v.y, v.z, 0.25 * s * hs, 'head']);
    return out;
  }
  function tag(c){
    const t = [c.state];
    if (c.state === 'boop') t.push(c.boopKind + (c.licker ? ':licker' : '') + (c.lickPart ? ':' + c.lickPart : ''));
    if (c.hopT > 0) t.push(c.leap ? 'leap' : 'hop');
    if ((c.jump || 0) >= 0.15) t.push('jump');
    if (c.vault) t.push('vault');
    if (c.path) t.push('path:' + (c.pathEnd || ''));
    if (c.back0 != null && W.time - c.back0 < 6) t.push('fairBack');
    if (c.age < 1) t.push('kit');
    if (c.useItem) t.push('item:' + c.useItem.kind);
    return t.join(' ');
  }
  window.clipScan = function(TH){
    TH = TH || 0.05;
    const cs = W.cats.filter(c => c.away <= 0 && !c.carried && c.g.visible && !c.leaving);
    const hits = [];
    const S = cs.map(spheres);
    for (let i = 0; i < cs.length; i++) for (let j = i + 1; j < cs.length; j++) {
      let best = 0, kind = '';
      for (const a of S[i]) for (const b of S[j]) {
        const d = Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]), pen = a[3] + b[3] - d;
        if (pen > best) { best = pen; kind = a[4] + '-' + b[4]; }
      }
      if (best > TH) hits.push({ a: cs[i], b: cs[j], pen: best, kind });
    }
    return hits;
  };
  window.clipRun = function(secs, opts){
    opts = opts || {};
    const dt = 1 / 30, log = {}, ex = {};
    let frames = 0, clipFrames = 0;
    for (let k = 0; k < secs / dt; k++) {
      if (opts.each) opts.each(k * dt);
      w.tickAll(dt); frames++;
      const hits = clipScan(opts.th);
      if (hits.length) clipFrames++;
      for (const h of hits) {
        const key = [tag(h.a).split(' ').slice(0, 3).join(' '), tag(h.b).split(' ').slice(0, 3).join(' ')].sort().join('  |  ') + '  [' + h.kind + ']';
        log[key] = (log[key] || 0) + 1;
        if (!ex[key] || h.pen > ex[key].pen) ex[key] = { pen: +h.pen.toFixed(3), t: +W.time.toFixed(1), a: h.a.name, b: h.b.name };
      }
    }
    const rows = Object.entries(log).sort((a, b) => b[1] - a[1]).map(([k, n]) => [n, k, ex[k]]);
    return { frames, clipFrames, rows };
  };
})();
