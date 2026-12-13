"""v370: families vary: couples, a parent with 1-3 children, two parents and a child, a grandparent with a grandchild, or two grandparents; mums, dads, grey-haired grandparents, kids of different heights"""
p='whisker-meadow.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep("""const n=Math.random()<0.5?2:3; const members=[];
  for(let i=0;i<n;i++){ const kid=i===2||(n===2&&i===1&&Math.random()<0.4); const m=personMesh({scale:kid?0.68:1});""",
"""const kinds=famKinds(), n=kinds.length; const members=[];
  for(let i=0;i<n;i++){ const k=kinds[i], m=personMesh(famLook(k)); m.kind=k;""")
rep("function spawnFamily(){","""/* who comes to adopt: weights for each kind of family */
const FAM_MIX=[[['a','a'],3],[['a','a','k'],3],[['a','k'],2],[['a','k','k'],2],[['a','k','k','k'],1],[['g','k'],2],[['g','g'],1]];
function famKinds(){ let r=Math.random()*FAM_MIX.reduce((a,f)=>a+f[1],0); for(const f of FAM_MIX){ if((r-=f[1])<0)return f[0]; } return ['a','a']; }
function famLook(k){ const woman=Math.random()<0.5; if(k==='k')return {woman,scale:rand(0.6,0.74)};
  if(k==='g')return {woman,scale:0.95,hair:pick([0xdcdcdc,0xbdbdbd,0xf0f0f0,0x9a9a9a]),shirt:pick([0x9fb7d6,0xc9a3c2,0xa7c49a,0xd9b48a])}; return {woman}; }
function spawnFamily(){""")
open(p,'w',encoding='utf-8').write(s); print('patched v370')
