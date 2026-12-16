"""v386: sharper on phones. The performance governor dropped straight to 1x pixels (then 0.8x) after 1.5 s under 50 fps, and only
recovered above ~90 fps, which a 60 Hz phone never reaches, so zooming out once left the meadow grainy for good.
Now: gentler steps (1.5x, 1.25x, 1x, never below 1x), shadows stay 2048 until the last step, and it tries the next better level
again after 20 s of steady frames (backing off up to ~3 min if that level proves too slow again)."""
p='whisker-meadow.html'
s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(c,a[:80]); s=s.replace(a,b)

rep("""const GOV={ema:16.7,lv:0,slowT:0,fastT:0,last:0,base:Math.min(window.devicePixelRatio||1,2)};""",
"""const GOV={ema:16.7,lv:0,slowT:0,fastT:0,last:0,base:Math.min(window.devicePixelRatio||1,2),retry:20000,upAt:-1e9};""")
rep("""const pr=[GOV.base,Math.min(GOV.base,1),Math.min(GOV.base,1),Math.min(GOV.base,0.8)][GOV.lv], sm=GOV.lv>=2?1024:2048;""",
"""const pr=[GOV.base,Math.min(GOV.base,1.5),Math.min(GOV.base,1.25),Math.min(GOV.base,1)][GOV.lv], sm=GOV.lv>=3?1024:2048; /* never below 1x: that looks grainy */""")
rep("""  if(GOV.ema>20){ GOV.slowT+=d; GOV.fastT=0; if(GOV.slowT>1500&&GOV.lv<3){ GOV.lv++; GOV.slowT=0; GOV.ema=16.7; govApply(); } }
  else { GOV.slowT=Math.max(0,GOV.slowT-d); if(GOV.ema<11&&GOV.lv>0){ GOV.fastT+=d; if(GOV.fastT>8000){ GOV.lv--; GOV.fastT=0; govApply(); } } else GOV.fastT=0; } }""",
"""  if(GOV.ema>20){ GOV.slowT+=d; GOV.fastT=0; if(GOV.slowT>1500&&GOV.lv<3){ if(now-GOV.upAt<12000)GOV.retry=Math.min(160000,GOV.retry*2); /* the better level was too slow: wait longer before trying it again */ GOV.lv++; GOV.slowT=0; GOV.ema=16.7; govApply(); } }
  else { GOV.slowT=Math.max(0,GOV.slowT-d); if(GOV.ema<17.8&&GOV.lv>0){ GOV.fastT+=d; if(GOV.fastT>(GOV.ema<12?6000:GOV.retry)){ GOV.lv--; GOV.fastT=0; GOV.upAt=now; GOV.ema=16.7; govApply(); } } else GOV.fastT=0; } } /* steady 60 fps (or better): try sharper again */""")
open(p,'w',encoding='utf-8').write(s)
print('ok')
