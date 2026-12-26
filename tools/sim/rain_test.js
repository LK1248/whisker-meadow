// Rain at several zooms and places, drawn into a 2x2 sheet: await __rain([[zoom,x,z],...]). Rain starts the game's own way.
window.__rain = async views => { const w = __wm, W = w.W; if (w.Snd.ac) w.Snd.ac.suspend(); try { w.endIntro(true); } catch (e) {} W.started = true; W.hints = false; document.querySelectorAll('.zz').forEach(e => e.remove());
  const box = document.createElement('div'); box.className = 'zz'; box.style.cssText = 'position:fixed;inset:0;z-index:99999;background:#fff;display:grid;grid-template-columns:1fr 1fr;gap:4px'; document.body.appendChild(box); const inf = [];
  let g = 0; while (!w.weather.raining && g++ < 4000) { for (const t of ['endPairTut', 'endBrushTut']) try { w[t](true); } catch (e) {} if (w.tips.cur) w.endTip(); W.paused = false; w.weather.t = 0; w.tickAll(1 / 30); }
  for (const [d, x, z] of views) { for (let i = 0; i < 90; i++) { W.paused = false; w.dayAt(0.3); w.weather.rainT = 26; w.cam.want = w.cam.dist = d; w.cam.target.set(x, 0.3, z); w.step(1 / 30); }
    const im = new Image(); im.src = w.renderer.domElement.toDataURL('image/jpeg'); im.style.cssText = 'width:100%;height:100%;object-fit:contain;min-height:0'; box.appendChild(im); await im.decode(); inf.push(d + ' raining ' + w.weather.raining); }
  return inf + ' after ' + g; };
