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
