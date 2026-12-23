# v440: every upgrade tier has its own shop icon, drawn after its 3D model
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)


POLE = lambda x, y, h, w=2.4: f'<rect x="{x-w/2:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="#c8a27a"/>'
PLAT = lambda x, y, r: f'<ellipse cx="{x:g}" cy="{y:g}" rx="{r:g}" ry="{r*0.34:.2g}" fill="#9a86cf"/><ellipse cx="{x:g}" cy="{y-0.5:g}" rx="{r-1.2:g}" ry="{r*0.2:.2g}" fill="#b6a5e3"/>'
FOOT = lambda x, w: f'<rect x="{x:g}" y="20" width="{w:g}" height="2.2" rx="1" fill="#d9c3a3"/>'
HAM = '<path d="M3.2 15.2v5M9.4 15.2v5" stroke="#a98058" stroke-width="1.1"/><path d="M2.4 14.6q3.9 4.4 7.8 0z" fill="#f4a6b8"/>'
BOWL = lambda y, x0=3, w=18: (f'<path d="M{x0} {y}h{w}l-2.5 6h-{w-5}z" fill="#5aa9e6"/><ellipse cx="{x0+w/2:g}" cy="{y}" rx="{w/2-1:g}" ry="1.9" fill="#b5743c"/>')
T = {
 'tree': [
  POLE(11, 5, 15.5) + POLE(18, 12.5, 8, 1.8) + FOOT(4, 18) + HAM + PLAT(18, 12.5, 4) + PLAT(11, 5, 6),
  POLE(12, 4, 16.5) + POLE(4.8, 14, 6.5, 1.7) + POLE(19.2, 9.5, 11, 1.7) + FOOT(1.5, 21) + PLAT(4.8, 14, 3.8) + PLAT(19.2, 9.5, 3.8) + PLAT(12, 4, 5.4)
  + '<path d="M16 5v4" stroke="#8c7666" stroke-width=".6"/><circle cx="16" cy="9.6" r="1.2" fill="#ffd84d"/><rect x="8" y="14" width="8" height="7" rx="1" fill="#e0b98c"/><circle cx="12" cy="17.6" r="2.1" fill="#5a4033"/>'],
 'bed': [
  '<ellipse cx="11" cy="16" rx="9.5" ry="4.8" fill="#f2a35e"/><ellipse cx="11" cy="15" rx="6.6" ry="2.8" fill="#ffd9b0"/><rect x="19.4" y="16.6" width="3.2" height="2.6" rx=".7" fill="#e2574c"/>'
  '<path d="M7 10.5q-1.4-1.6 0-3.2t0-3.2M11 10.5q-1.4-1.6 0-3.2t0-3.2M15 10.5q-1.4-1.6 0-3.2t0-3.2" fill="none" stroke="#e2574c" stroke-width="1.5" stroke-linecap="round"/>',
  '<path d="M6 6v9M18 6v9" stroke="#c99a6b" stroke-width="1.4"/><ellipse cx="12" cy="17.5" rx="9" ry="4.2" fill="#f2a35e"/><ellipse cx="12" cy="16.7" rx="6.4" ry="2.5" fill="#ffd9b0"/><path d="M3 5v15M21 5v15" stroke="#c99a6b" stroke-width="1.7"/>'
  '<path d="M2 6.5L5 2.5h14l3 4z" fill="#fff1dc" stroke="#d9b48a" stroke-width=".9" stroke-linejoin="round"/><path d="M2 6.5q1.7 2.6 3.4 0 1.6 2.6 3.3 0 1.6 2.6 3.3 0 1.7 2.6 3.3 0 1.7 2.6 3.3 0 1.7 2.6 3.4 0z" fill="#ff8fb1"/>'],
 'ball': [
  '<ellipse cx="12" cy="14" rx="8.6" ry="4.4" fill="none" stroke="#ffb347" stroke-width="3.4"/><circle cx="18" cy="15.6" r="3.2" fill="#ff6f91"/><path d="M15.3 14.6c1.8.9 3.6.9 5.4 0" stroke="#fff" stroke-width="1" fill="none"/>',
  '<path d="M7 3.5h9.5a5 5 0 0 1 0 10H7z" fill="#8fd0a0"/><path d="M11 3.5q-2.5 5 0 10M15 3.5q-2.5 5 0 10" stroke="#6bb380" stroke-width="1" fill="none"/><ellipse cx="7" cy="8.5" rx="3.6" ry="5" fill="#8fd0a0"/><ellipse cx="7" cy="8.5" rx="2.5" ry="3.8" fill="#3f6b4c"/>'
  '<ellipse cx="13" cy="17.6" rx="7.6" ry="3" fill="none" stroke="#ffb347" stroke-width="2.6"/><circle cx="18.4" cy="18.6" r="2.5" fill="#ff6f91"/>'],
 'bowl': [
  '<rect x="8" y="14" width="8" height="6.5" fill="#c99a6b"/><rect x="6" y="19" width="12" height="2.4" rx="1" fill="#b08356"/>' + BOWL(8),
  '<path d="M17.5 5v9" stroke="#7fb2e5" stroke-width="1.8"/><path d="M17.5 5.4q-3.6-2.4-4.2 3M17.5 5.4q3.6-2.4 4.2 3" fill="none" stroke="#7cc6ff" stroke-width="1.5" stroke-linecap="round"/><circle cx="17.5" cy="4.6" r="1.4" fill="#bfe8f7"/>'
  '<path d="M12.6 13h9.8v5.4a4.9 1.8 0 0 1-9.8 0z" fill="#9fd0ea"/><ellipse cx="17.5" cy="13" rx="4.9" ry="1.8" fill="#dff4fd"/>' + BOWL(14, 1, 11)],
 'litter': [
  '<rect x="1" y="9.5" width="22" height="10" rx="2" fill="#7ec8c8"/><rect x="3" y="9.5" width="18" height="3" fill="#eadcb4"/><path d="M12.5 11l5-7.5" stroke="#5b9be6" stroke-width="1.8" stroke-linecap="round"/><path d="M8.5 11.6l1.6-3.4 4.6 2.4-1.2 1.6z" fill="#5b9be6"/>',
  '<path d="M3 14a9 9.5 0 0 1 18 0z" fill="#9fd8d8"/><rect x="2" y="13.5" width="20" height="7" rx="2" fill="#7ec8c8"/><circle cx="12" cy="13" r="4.2" fill="#3d6b6b"/><path d="M8.2 14.8h7.6a4.2 4.2 0 0 1-7.6 0z" fill="#eadcb4"/>'],
 'shelter': [
  '<path d="M4.5 10v10M19.5 10v10" stroke="#b98a5c" stroke-width="2"/><path d="M1.5 10.5L12 3l10.5 7.5z" fill="#c8553d"/><rect x="2.5" y="19" width="19" height="2.4" rx="1" fill="#d9b48a"/><ellipse cx="8" cy="18" rx="2.8" ry="1.5" fill="#f4a6b8"/><ellipse cx="12.6" cy="17" rx="2.6" ry="1.4" fill="#ffd84d"/><ellipse cx="16" cy="18.2" rx="2.6" ry="1.4" fill="#7cc6ff"/>',
  '<rect x="4" y="10" width="16" height="10" fill="#cfeefc"/><path d="M6.5 18l5-7M11 18.4l4-5.6" stroke="#fff" stroke-width="1.5" stroke-linecap="round"/><path d="M4 10v10M12 10v10M20 10v10" stroke="#b98a5c" stroke-width="1.6"/><path d="M1.5 10.5L12 3l10.5 7.5z" fill="#c8553d"/><rect x="2.5" y="19" width="19" height="2.4" rx="1" fill="#d9b48a"/><circle cx="19.6" cy="4.4" r="2.6" fill="#ffd23f"/>'],
}
js = ',\n  '.join(f"{k}:[" + ',\n    '.join("'" + v + "'" for v in a) + ']' for k, a in T.items())
rep("const TIERS={tree:[", """const IC_T={ /* what each upgrade looks like: tier 2, tier 3 */
  """ + js + """,
  laser:[IC.laser+'<path d="M12.6 18.6c1.6-1.9 4.4-1.9 6 0-1.6 1.9-4.4 1.9-6 0zM18.6 18.6l2.6-1.7v3.4z" fill="#e8a25a" stroke="#a5672e" stroke-width=".9" stroke-linejoin="round"/>']};
function icT(k,n){ return n>1&&IC_T[k]&&IC_T[k][n-2]||IC[k]; }
const TIERS={tree:[""")
rep('<div class="ico"><svg viewBox="0 0 24 24">${IC[it.id]}</svg></div>', '<div class="ico"><svg viewBox="0 0 24 24">${icT(it.id,TIERS[it.id]?W.tier[it.id]:1)}</svg></div>')
rep('<div class="ico"><svg viewBox="0 0 24 24">${IC[k]}</svg></div><b>${TIERS[k][n-1]}</b>', '<div class="ico"><svg viewBox="0 0 24 24">${icT(k,n)}</svg></div><b>${TIERS[k][n-1]}</b>')
rep("setCatState:setState,treeTap,buttTap,", "setCatState:setState,icT,openShop,treeTap,buttTap,")
io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
