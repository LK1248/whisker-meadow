# v336: pick-up demo C (see-through cat only) chosen, switcher removed; carried cats turn to face you; collision reach scales with cat size + more passes; kitten star row shows +10
import io
p='whisker-meadow.html'; s=io.open(p,encoding='utf8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
# demo C is the default (URL ?pt= still works for comparing); the temporary A-D switcher goes
rep("||localStorage.getItem('wmPT')||'ghost';","||'cat';")
rep("$('#ptPick')&&$('#ptPick').remove();","",2)
rep("gh.querySelector('svg').style.visibility=PT_VAR==='cat'?'hidden':''; ptPicker(); return true; }","gh.querySelector('svg').style.visibility=PT_VAR==='cat'?'hidden':''; return true; }")
i=s.index("function ptPicker(){"); j=s.index("document.body.appendChild(d); }",i)+len("document.body.appendChild(d); }\n"); s=s[:i]+s[j:]
i=s.index("\n#ptPick{"); j=s.index("#ptPick button.on{",i); j=s.index("}",j)+1; s=s[:i]+s[j:]
# carried: turn to face the camera, so the face and front paws are toward you (not the back of the head)
rep("hx=-rx+(c.s.aff>=60?0.24:0.12); /* head stays about level, drooping a touch forward, never back */ }",
    "hx=-rx+(c.s.aff>=60?0.24:0.12); /* head stays about level, drooping a touch forward, never back */\n    { const p=c.g.position, want=Math.atan2(camera.position.x-p.x,camera.position.z-p.z); c.heading+=angDiff(c.heading,want)*Math.min(1,dt*5); } /* held up, a cat turns to face you */ }")
# collisions: reach grows with cat size (big cats nose to nose were never tested), more passes for crowds
rep("if(above(a,b)||above(b,a)||dist2(a.g.position,b.g.position)>1.6||","if(above(a,b)||above(b,a)||dist2(a.g.position,b.g.position)>(1.0*(a.g.scale.x+b.g.scale.x))**2||")
rep("for(let iter=0;iter<3;iter++){\n    const air=","for(let iter=0;iter<5;iter++){\n    const air=")
# stars panel: kittens have been worth 10 since v285
rep("[CATF,'A kitten is born',2]","[CATF,'A kitten is born',10]")
io.open(p,'w',encoding='utf8').write(s); print('ok')
