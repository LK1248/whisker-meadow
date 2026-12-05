"""v260: shop economy + star path
- Each extra copy of an item costs more than the last (price x growth^owned): balls x1.15, beds/trees/roofs x1.25,
  bowls/litter boxes x1.2 (care items stay cheap), helpers x1.6. Food, premium food and collars stay flat.
  The last copy of an item at each meadow size costs about a minute of that size's visitor donations.
- Upgrades cost more the more copies they upgrade (+40% per extra copy) and start higher (tier 2 $80, tier 3 $240,
  trees and roofs x1.4), so the top tiers are a goal of a few minutes' saving rather than pocket change.
- A 'star N needed' button in the shop can be tapped: it opens a small sheet with the star progress bar and what
  earns star points (a home +12, a rescue +4, ...), then Back to the shop."""
import sys, re
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

# ---- rising prices ----
rep("const SHOP=[\n",
    "const PRICE_G={ball:1.15,bed:1.25,tree:1.25,shelter:1.25,bowl:1.2,litter:1.2}; // each extra copy costs this much more than the last\n"
    "const grow=(id,base)=>Math.round(base*Math.pow(PRICE_G[id]||1,countItems(id)));\n"
    "const SHOP=[\n")
for k, b in (('ball', 12), ('bed', 15), ('shelter', 40), ('tree', 35), ('bowl', 20), ('litter', 20)):
    pat = re.compile(r"(\{id:'" + k + r"',name:\(\)=>TIERS\." + k + r"\[W\.tier\." + k + r"-1\],desc:'[^']*',cost:\(\)=>)" + str(b) + ",")
    s, n = pat.subn(lambda m: m.group(1) + f"grow('{k}',{b}),", s)
    if n != 1: sys.exit('cost pattern for ' + k)
rep("{id:'helper',name:()=>'Helper',desc:'Feeds, scoops, pets',cost:()=>150,",
    "{id:'helper',name:()=>'Helper',desc:'Feeds, scoops, pets',cost:()=>Math.round(150*Math.pow(1.6,paidN())),")
rep("function upCost(k,n){ return Math.round([0,0,60,160][n]*(k==='tree'||k==='shelter'?1.4:1)); }",
    "function upCost(k,n){ const own=k==='laser'||k==='wand'?1:Math.max(1,countItems(k)); return Math.round([0,0,80,240][n]*(k==='tree'||k==='shelter'?1.4:1)*(1+0.4*(own-1))); } // upgrading more copies costs more")

# ---- star-locked buttons open the star path ----
rep("<button data-buy=\"${it.id}\" ${can?'':'disabled'}>${lbl}</button>",
    "${avail&&have<max&&!starOk?`<button class=\"lock\" data-star=\"${need}\">${lbl}</button>`:`<button data-buy=\"${it.id}\" ${can?'':'disabled'}>${lbl}</button>`}")
rep("<button data-up=\"${k}\" ${can?'':'disabled'}>${sOk?`$${cost}`:`★${starsFor(n)} needed`}</button>",
    "${sOk?`<button data-up=\"${k}\" ${can?'':'disabled'}>$${cost}</button>`:`<button class=\"lock\" data-star=\"${starsFor(n)}\">★${starsFor(n)} needed</button>`}")
rep("  document.querySelectorAll('[data-buy]').forEach(b=>b.onclick=()=>{ const it=SHOP.find(x=>x.id===b.dataset.buy);",
    "  document.querySelectorAll('[data-star]').forEach(b=>b.onclick=()=>openStars(()=>openShop(guide)));\n"
    "  document.querySelectorAll('[data-buy]').forEach(b=>b.onclick=()=>{ const it=SHOP.find(x=>x.id===b.dataset.buy);")
rep("function expand(){",
    "// how to earn the next star: progress bar plus the things that give star points\n"
    "function openStars(back){ const pts=starPts(), a=STAR_AT[W.stars]||0, nx=STAR_AT[W.stars+1], sp=nx?clamp((pts-a)/(nx-a),0,1):1;\n"
    "  const act=active().filter(c=>!c.outside), happy=act.length?act.reduce((s,c)=>s+(c.s.aff+c.s.health)/2,0)/act.length:0, I=(p)=>`<svg viewBox=\"0 0 24 24\">${p}</svg>`;\n"
    "  const rows=[[I('<path d=\"M3 11L12 4l9 7v9H3z\" fill=\"#e07a5f\"/><rect x=\"10\" y=\"14\" width=\"4\" height=\"6\" fill=\"#fff6ea\"/>'),'A cat finds a home',12],\n"
    "    [I('<path d=\"M4 9h16v11H4z\" fill=\"#c48a4c\"/><path d=\"M4 9l3-4h10l3 4z\" fill=\"#dcb27a\"/>'),'A stray moves in',4],\n"
    "    [I(H_LOOK),'A runaway found',3],[I('<path d=\"M8 13l-3 9 4-2 2 3 2-8zM16 13l3 9-4-2-2 3-2-8z\" fill=\"#5b8def\"/><circle cx=\"12\" cy=\"9\" r=\"6.5\" fill=\"#ffcf3f\" stroke=\"#e0a400\" stroke-width=\"1.5\"/>'),'A fair ribbon',2],\n"
    "    [CATF,'A kitten is born',2],[I(IC.expand||IC.tree),'A bigger meadow',6],[I(H_HEART),'Happy cats',happy>=70?'✓ +10':happy>=55?'✓ +5 · +10':'+5 · +10']];\n"
    "  openModal(`<h3>${'★'.repeat(W.stars)}${nx?`<span style=\"opacity:.3\">★</span>`:''}</h3><div class=\"sstat\"><span>${pts}</span><i class=\"bar\"><i style=\"width:${Math.round(sp*100)}%\"></i></i><span>${nx||'★'}</span></div>`+\n"
    "    `<div class=\"starWays\">${rows.map(([ic,t,p])=>`<div class=\"sw\"><i>${ic}</i><span>${t}</span><b>${typeof p==='number'?'+'+p:p}</b></div>`).join('')}</div><button id=\"stBack\" class=\"stBack\">Back</button>`);\n"
    "  $('#stBack').onclick=()=>back?back():closeModal(); }\n"
    "function expand(){")
rep(".item button:disabled{background:#e8d9c6;color:#9c8877;cursor:default}",
    ".item button:disabled{background:#e8d9c6;color:#9c8877;cursor:default}.item button.lock{background:#e8d9c6;color:#8a6f5a}"
    ".starWays{display:grid;gap:6px;margin:12px 0}.starWays .sw{display:flex;align-items:center;gap:10px;background:#fff6ea;border-radius:12px;padding:7px 12px;font:700 15px var(--body)}"
    ".starWays .sw i{width:28px;height:28px;flex:none;color:#f2a35e}.starWays .sw i svg{width:28px;height:28px}.starWays .sw span{flex:1}.starWays .sw b{color:var(--pink);font:800 15px var(--body)}"
    ".stBack{display:block;margin:4px auto 0;min-height:42px;padding:0 26px;border-radius:12px;background:var(--leaf);color:#fff;font:600 16px var(--display)}")
open(P, 'w', encoding='utf-8').write(s)
print('v260 applied')
s = s.replace("window.__wm={", "window.__wm={openStars,openShop,upCost,SHOP,", 1)
open(P, 'w', encoding='utf-8').write(s)
# v142's star-ring, star count, cat-face icon and Sanctuary progress-bar rules were pasted inside the phone-only
# @media (max-width:640px) block, so on laptops the bar, ring and icon sizes were missing. Move them out.
i = s.index("@media (max-width:640px){")
j = s.index("  .hbtn .lbl{display:none}", i)
line_end = s.index("\n", j)
line = s[j:line_end]
k0 = len("  .hbtn .lbl{display:none}")
k1 = line.rindex(".hbtn{")
moved = line[k0:k1]
assert moved.startswith("#bBadges{") and ".sstat .bar i{" in moved, moved[:60]
s = s[:j] + "  .hbtn .lbl{display:none}" + line[k1:] + s[line_end:]
s = s.replace("@media (max-width:640px){", moved + "\n@media (max-width:640px){", 1)
open(P, 'w', encoding='utf-8').write(s)
