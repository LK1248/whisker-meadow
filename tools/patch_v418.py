# v418: family photos, round 5: the sofa cat loafs in the middle of the seat; the door cat further right; the sink cat
# turned a little so its tail tip stays inside the sink
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new, n=1):
    global s
    c = s.count(old)
    assert c == n, (c, old[:80])
    s = s.replace(old, new)


rep("door:[164,206,1,0],", "door:[186,206,1,0],", n=s.count("door:[164,206,1,0],"))
rep("cardPose(a,'flop',false,1.75); cam([0.2,2.2,2.2],[0,0.5,0]);", "a.loafPet={y:0}; cardPose(a,'pet',false,1.2); a.loafPet=null; cam([0.9,1.5,2.4],[0,0.55,0]);")
rep("sofa:[175,126,0.9],", "sofa:[165,150,0.85],")
rep("E('rgba(40,30,40,.13)',170,148,82,7); } },", "E('rgba(40,30,40,.13)',165,152,56,6); } },")
rep("sink:[150,186,1.2]}", "sink:[140,186,1.2]}")
rep("a.loafPet={y:0}; cardPose(a,'pet',false,1.57); a.loafPet=null;", "a.loafPet={y:0}; cardPose(a,'pet',false,1.9); a.loafPet=null;")
io.open(P, 'w', encoding='utf-8').write(s)
print('ok')

# ---- tuned ----
s = io.open(P, encoding='utf-8').read()
rep("a.loafPet={y:0}; cardPose(a,'pet',false,1.2); a.loafPet=null; cam(", "a.loafPet={y:0}; cardPose(a,'pet',false,1.57); a.loafPet=null; cam(")
rep("sofa:[165,150,0.85],", "sofa:[155,150,0.85],")
rep("E('rgba(40,30,40,.13)',165,152,56,6); } },", "E('rgba(40,30,40,.13)',160,152,62,6); } },")
rep("sink:[140,186,1.2]}", "sink:[150,186,1.2]}")
io.open(P, 'w', encoding='utf-8').write(s)
print('ok2')

# ---- sink: the tail curls round the far side (inside the sink); undone after the photo ----
s = io.open(P, encoding='utf-8').read()
rep("const CARD_ROOM=1.1;", "const CARD_UNDO=[]; /* pose tweaks a scene makes to the cat, undone after the photo */\nconst CARD_ROOM=1.1;")
rep("a.loafPet={y:0}; cardPose(a,'pet',false,1.9); a.loafPet=null;",
    "a.loafPet={y:0}; cardPose(a,'pet',false,1.9); a.loafPet=null; { const tg=a.tail[0].parent, ry=tg.rotation.y; tg.rotation.y=ry-1.3; CARD_UNDO.push(()=>{ tg.rotation.y=ry; }); }")
rep("  unClean.forEach(f=>f());\n", "  unClean.forEach(f=>f()); CARD_UNDO.splice(0).forEach(f=>f());\n")
io.open(P, 'w', encoding='utf-8').write(s)
print('ok3')
