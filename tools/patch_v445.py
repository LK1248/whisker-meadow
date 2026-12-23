# v445: catnip craziness lasts 5 to 10 s longer: six or seven acts, never the same one twice in a row, still ending on its back
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()
o = "const L=['roll','tail','zoom'].sort(()=>Math.random()-0.5); if(L[2]!=='roll')L.push('roll'); /* always ends on its back */"
assert s.count(o) == 1
s = s.replace(o, "const A=['roll','tail','zoom'], L=['roll'], n=Math.random()<0.5?6:7; while(L.length<n)L.unshift(pick(A.filter(a=>a!==L[0]&&(L.length<2||a!==L[1]||Math.random()<0.3)))||pick(A.filter(a=>a!==L[0]))); /* always ends on its back */")
io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
