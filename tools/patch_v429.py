# v429: cats turn beside the trunk while still in the air; gym side perch higher than a scratching cat;
#       no money lesson while the food is gone (food comes first). Bot: follows the pointing hand in the shop.
import io


def patch(path, pairs):
    s = io.open(path, encoding='utf-8').read()
    for old, new in pairs:
        assert s.count(old) == 1, (s.count(old), old[:90])
        s = s.replace(old, new)
    io.open(path, 'w', encoding='utf-8').write(s)


patch('whisker-meadow.html', [
    ("  if(Math.hypot(dx,dz)>0.05)c.heading=angLerp(c.heading,Math.atan2(dx,dz),Math.min(1,dt*9));\n",
     "  if(up>0&&L.i===L.pts.length-2&&L.t>dur*0.3)perchTurn(c,dt,16); /* swings round beside the trunk before landing */ else if(Math.hypot(dx,dz)>0.05)c.heading=angLerp(c.heading,Math.atan2(dx,dz),Math.min(1,dt*9));\n"),
    ("function perchTurn(c,dt){", "function perchTurn(c,dt,v=4){"),
    ("c.heading=angLerp(c.heading,d,Math.min(1,dt*4)); }", "c.heading=angLerp(c.heading,d,Math.min(1,dt*v)); }"),
    ("[1.13,1.1,0],[0.7,1.95,0]]", "[1.13,1.25,0],[0.7,1.95,0]]"),
    ("||tutQuiet()||W.time<EARN.hold)return false;", "||tutQuiet()||W.time<EARN.hold||outOfFood())return false; /* food first */"),
])
patch('tools/sim/ux_bot.js', [
    ("  const other=all.filter(b=>!b.classList.contains('x'));\n",
     "  { const b=mb.querySelector('.guide [data-buy]:not([disabled])'); if(b&&R()<CFG.follow){ note('modal shop follow hand '+b.dataset.buy); b.click(); yield Fr(rnd(0.5,1.5)); return; } } /* the pointing hand */\n  const other=all.filter(b=>!b.classList.contains('x'));\n"),
])
print('ok')
