// Runaways and the pond outside the fence: real runs out, hiding, and home again at one meadow size. __pondRuns(level, n)
window.__pondPrep = async () => { const w = __wm, W = w.W; if (w.Snd.ac) w.Snd.ac.suspend(); await new Promise(r => setTimeout(r, 2600)); try { w.endIntro(true); } catch (e) {} W.hints = false; W.started = true; W.homes = [{}]; W.stat.runLesson = 1; };
window.__pondLevel = l => { const w = __wm, W = w.W; W.level = l; w.buildDecor(); };
window.__pondRuns = (level, n) => { const w = __wm, W = w.W; __pondLevel(level); const c = W.cats.find(k => k.age >= 1), o = w.outPond();
  const out = { level, runs: 0, rawCross: 0, minOut: 99, minHide: 99, minHome: 99, wet: 0, notHidden: 0, notHome: 0 };
  const seg = (a, b) => { let m = 99; for (let i = 0; i <= 40; i++) m = Math.min(m, w.outPondD(a.x + (b.x - a.x) * i / 40, a.z + (b.z - a.z) * i / 40)); return m; };
  const tick = () => { W.paused = false; for (const k of W.cats) if (k !== c) k.away = 9999; c.away = 0; Object.assign(c.s, { full: 80, fun: 80, aff: 60, health: 90 }); w.tickAll(1 / 20); };
  for (let r = 0; r < n; r++) { c.outside = false; c.path = null; c.pathEnd = null; w.setCatState(c, 'idle', 1); c.g.position.set((Math.random() - 0.5) * 4, 0, (Math.random() - 0.5) * 4); w.runaway(c); out.runs++; const P = W.runaway.pts; let m = 99; for (let i = 1; i < P.length; i++) m = Math.min(m, seg(P[i - 1], P[i])); if (m < 2.1) out.rawCross++;
    let k = 0, lo = 99; const see = key => { const d = w.outPondD(c.g.position.x, c.g.position.z); out[key] = Math.min(out[key], d); lo = Math.min(lo, d); };
    while (c.state !== 'hiding' && k++ < 1600) { tick(); see('minOut'); } if (c.state !== 'hiding') out.notHidden++;
    c.hideMode = 'circle'; for (let i = 0; i < 260; i++) { tick(); c.hideMode = 'circle'; see('minHide'); }
    w.comeHome(c); k = 0; while (c.outside && k++ < 2000) { tick(); see('minHome'); } if (c.outside) out.notHome++; if (lo < 2.1) out.wet++; W.runaway = null; }
  for (const q of ['minOut', 'minHide', 'minHome']) out[q] = +out[q].toFixed(2); return out; };
// planned routes only, many random starts and ends around the pond: any that cross it?
window.__pondRoutes = (n = 4000) => { const w = __wm, o = w.outPond(), V = w.W.cats[0].g.position.constructor, R = () => new V(o.x + (Math.random() - 0.5) * 14, 0, o.z + (Math.random() - 0.5) * 12); let bad = 0, longest = 0;
  for (let i = 0; i < n; i++) { let a = R(); if (w.outPondD(a.x, a.z) < 2.5) continue; const b = R(), p = w.pondDetour(a, [b]); longest = Math.max(longest, p.length); let c = a, m = 99; for (const q of p) { for (let k = 0; k <= 30; k++) m = Math.min(m, w.outPondD(c.x + (q.x - c.x) * k / 30, c.z + (q.z - c.z) * k / 30)); c = q; } if (m < 2.4) bad++; } return { bad, longest }; };
