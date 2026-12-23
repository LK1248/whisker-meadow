# v449: twelve photos for bonded pairs (tools/pair_scenes.js goes in before postcard()); rerun to refresh the scenes
import io, re
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()
js = io.open('tools/pair_scenes.js', encoding='utf-8').read().rstrip() + '\n/* end of pair photos */\n'
A = '// ---- photos of bonded pairs'


def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)


if A in s:
    a = s.index(A); b = s.index('/* end of pair photos */\n', a) + len('/* end of pair photos */\n')
    s = s[:a] + js + s[b:]
else:
    rep("function postcard(cats){ try{", js + "function postcard(cats){ try{")
    rep("pool=Object.keys(CARD_SCENES).filter(k=>k!=='carpet'&&SILLY.has(k)===silly)", "pool=cats.length>1?PAIR_ALL.filter(k=>PAIR_SILLY.has(k)===silly):Object.keys(CARD_SCENES).filter(k=>!PAIR_ALL.includes(k)&&SILLY.has(k)===silly)")
    rep("window.__cardForce||(cats.length>1?'carpet':pick(fresh.length&&Math.random()<0.8?fresh:pool))", "window.__cardForce||pick(fresh.length&&Math.random()<0.8?fresh:pool)")
    rep("  if(scene==='selfie'){ cardPose(a,'idle',true,0);", "  if(PAIR[scene]&&cats[1])rect=pairPose(scene,cats);\n  else if(scene==='selfie'){ cardPose(a,'idle',true,0);")
    rep("  if(!['box','laundry','window'", "  if(!PAIR[scene]&&!['box','laundry','window'")
    rep("  { const F=(window.__cardFoot", "  if(PAIR[scene]){ pCam.aspect=4/3; pCam.updateProjectionMatrix(); } else { const F=(window.__cardFoot")
    rep("  if(scene==='selfie'){ const g=x.createLinearGradient(0,0,320,240);", "  if(PAIR[scene]){ /* the whole room is in the picture already */ }\n  else if(scene==='selfie'){ const g=x.createLinearGradient(0,0,320,240);")
    rep("line=first&&pair?", "line=first&&pair&&scene==='carpet'?")
    rep("window.__wm={", "window.__wm={postcard,PAIR_ALL,PAIR_SILLY,PAIR,PK,")
io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
