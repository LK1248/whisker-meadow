# v411: the off-screen marker is a cute face in that cat's own colours (round ears, big shiny eyes, pink nose, blush),
# with a little badge for what's happening (a family, brushing, the fair, love), a ripple, and a nudge toward the spot
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new, n=1):
    global s
    c = s.count(old)
    assert c == n, (c, old[:70])
    s = s.replace(old, new)


# --- styles ---
rep("#lessonRim .bb{position:absolute;left:-25px;top:-25px;width:50px;height:50px;border-radius:50%;background:var(--cream);color:var(--pink);display:grid;place-items:center;pointer-events:auto;cursor:pointer;box-shadow:0 3px 0 rgba(74,52,38,.12),0 6px 16px rgba(74,52,38,.28);animation:rimPulse 1.3s ease-in-out infinite}\n"
    "#lessonRim .bb svg{width:30px;height:30px}\n",
    "#lessonRim .bb{position:absolute;left:-28px;top:-28px;width:56px;height:56px;border-radius:50%;background:var(--cream);border:3px solid var(--pink);display:grid;place-items:center;pointer-events:auto;cursor:pointer;padding:0;box-shadow:0 3px 0 rgba(74,52,38,.12),0 6px 16px rgba(74,52,38,.28);animation:rimNudge 1.4s ease-in-out infinite}\n"
    "#lessonRim .bb>svg.face{width:44px;height:44px}\n"
    "#lessonRim .bb::before{content:'';position:absolute;inset:-3px;border-radius:50%;border:3px solid var(--pink);animation:rimRipple 1.4s ease-out infinite;pointer-events:none}\n"
    "#lessonRim .bg{position:absolute;right:-7px;bottom:-5px;width:24px;height:24px;border-radius:50%;background:#fff;display:grid;place-items:center;box-shadow:0 2px 5px rgba(74,52,38,.3)}\n"
    "#lessonRim .bg svg{width:16px;height:16px}\n"
    "@keyframes rimNudge{0%,100%{transform:translate(0,0) scale(1)}45%{transform:translate(var(--nx,0px),var(--ny,0px)) scale(1.07)}}\n"
    "@keyframes rimRipple{0%{transform:scale(1);opacity:.75}100%{transform:scale(1.7);opacity:0}}\n")
rep("#lessonRim .ar::after{content:'';position:absolute;left:27px;top:-8px;border:8px solid transparent;border-left:11px solid var(--pink)}",
    "#lessonRim .ar::after{content:'';position:absolute;left:33px;top:-10px;border:10px solid transparent;border-left:14px solid var(--pink);filter:drop-shadow(0 2px 2px rgba(74,52,38,.25))}")

# --- the face, the badge, and the nudge direction ---
rep("// edge marker pointing at the lesson's cat while it is out of view\nfunction rimTick(L){",
    "// edge marker pointing at the lesson's cat while it is out of view: a cute face in the cat's own colours, a badge for what's going on\n"
    "const hexC=n=>'#'+(n>>>0).toString(16).padStart(6,'0');\n"
    "function cuteFace(c){ const co=(c&&c.coat&&COATS[c.coat.base])||COATS.orange, body=hexC(co.body), belly=hexC(co.belly), dark=c&&c.coat&&c.coat.base==='black', ln='stroke=\"rgba(74,52,38,.22)\" stroke-width=\".8\"';\n"
    "  const eye=x=>dark?`<circle cx=\"${x}\" cy=\"21\" r=\"3.3\" fill=\"#f2c14e\"/><circle cx=\"${x}\" cy=\"21.2\" r=\"2.1\" fill=\"#2a201c\"/><circle cx=\"${x+1}\" cy=\"19.9\" r=\"1\" fill=\"#fff\"/>`:`<circle cx=\"${x}\" cy=\"21\" r=\"3.2\" fill=\"#3a2a22\"/><circle cx=\"${x+1.1}\" cy=\"19.8\" r=\"1.15\" fill=\"#fff\"/><circle cx=\"${x-0.9}\" cy=\"22.3\" r=\".5\" fill=\"#fff\" opacity=\".8\"/>`;\n"
    "  return `<svg class=\"face\" viewBox=\"0 0 40 40\"><path d=\"M7 18Q5.5 5 10 4Q14 5 17.5 11Z\" fill=\"${body}\" ${ln}/><path d=\"M33 18Q34.5 5 30 4Q26 5 22.5 11Z\" fill=\"${body}\" ${ln}/>`+\n"
    "    `<path d=\"M9.3 13.5Q9 7.5 10.6 6.6Q13 8 14.6 11Z\" fill=\"#f7a8b8\"/><path d=\"M30.7 13.5Q31 7.5 29.4 6.6Q27 8 25.4 11Z\" fill=\"#f7a8b8\"/>`+\n"
    "    `<ellipse cx=\"20\" cy=\"22.5\" rx=\"14\" ry=\"11.8\" fill=\"${body}\" ${ln}/><ellipse cx=\"20\" cy=\"27.3\" rx=\"6.6\" ry=\"4.6\" fill=\"${belly}\"/>`+\n"
    "    `<ellipse cx=\"10.6\" cy=\"26.3\" rx=\"2.3\" ry=\"1.3\" fill=\"#ff9fb3\" opacity=\".6\"/><ellipse cx=\"29.4\" cy=\"26.3\" rx=\"2.3\" ry=\"1.3\" fill=\"#ff9fb3\" opacity=\".6\"/>`+\n"
    "    eye(14)+eye(26)+`<path d=\"M18.6 25.1h2.8l-1.4 1.6z\" fill=\"#f08aa0\"/><path d=\"M20 26.7q-1.2 1.7-2.7.6M20 26.7q1.2 1.7 2.7.6\" stroke=\"#6b4a3a\" stroke-width=\".9\" fill=\"none\" stroke-linecap=\"round\"/>`+\n"
    "    `<path d=\"M3.5 24.2l5.5.8M3.5 27.8l5.5-.5M36.5 24.2l-5.5.8M36.5 27.8l-5.5-.5\" stroke=\"rgba(107,74,58,.45)\" stroke-width=\".7\" stroke-linecap=\"round\"/></svg>`; }\n"
    "const RIM_BADGE={house:'<svg viewBox=\"0 0 24 24\"><path d=\"M3 11.5L12 4l9 7.5V20a1 1 0 0 1-1 1h-5v-6h-6v6H4a1 1 0 0 1-1-1z\" fill=\"#ff7aa2\"/></svg>',\n"
    "  brush:'<svg viewBox=\"0 0 24 24\"><g transform=\"rotate(-35 12 12)\" fill=\"#8a6a52\"><rect x=\"2.5\" y=\"6.5\" width=\"12.5\" height=\"6.2\" rx=\"2.6\"/><rect x=\"15\" y=\"8\" width=\"7\" height=\"3.2\" rx=\"1.6\"/><path d=\"M4.6 13.6v3.4M7.3 13.6v3.4M10 13.6v3.4M12.7 13.6v3.4\" stroke=\"#8a6a52\" stroke-width=\"1.8\" stroke-linecap=\"round\"/></g></svg>',\n"
    "  star:'<svg viewBox=\"0 0 24 24\"><path d=\"M12 2.8l2.8 5.8 6.3.9-4.6 4.4 1.1 6.3L12 17.2l-5.6 3 1.1-6.3L2.9 9.5l6.3-.9z\" fill=\"#ffc23d\"/></svg>',\n"
    "  heart:'<svg viewBox=\"0 0 24 24\"><path d=\"M12 21s-8-5.2-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 10c0 5.8-8 11-8 11z\" fill=\"#ff7aa2\"/></svg>'};\n"
    "const rimKind=k=>/^adopt/.test(k)?'house':k==='brush'?'brush':k==='fair'?'star':'heart';\n"
    "function rimTick(L){")
rep("el.innerHTML=`<div class=\"ar\"></div><button class=\"bb\" aria-label=\"Back to the cat\">${CATF}</button>`;",
    "el.innerHTML=`<div class=\"ar\"></div><button class=\"bb\" aria-label=\"Back to the cat\"></button>`;")
rep("  el.hidden=false; el.style.transform=`translate(${cx+dx*k}px,${cy+dy*k}px)`; el.querySelector('.ar').style.transform=`rotate(${Math.atan2(dy,dx)}rad)`; }",
    "  const c0=L[1].find(o=>o&&o.coat)||null, fk=(c0?c0.id+':'+c0.coat.base:'-')+'|'+rimKind(L[0]);\n"
    "  if(el.dataset.k!==fk){ el.dataset.k=fk; el.querySelector('.bb').innerHTML=cuteFace(c0)+`<span class=\"bg\">${RIM_BADGE[rimKind(L[0])]}</span>`; }\n"
    "  const a=Math.atan2(dy,dx); el.style.setProperty('--nx',(Math.cos(a)*7).toFixed(1)+'px'); el.style.setProperty('--ny',(Math.sin(a)*7).toFixed(1)+'px');\n"
    "  el.hidden=false; el.style.transform=`translate(${cx+dx*k}px,${cy+dy*k}px)`; el.querySelector('.ar').style.transform=`rotate(${a}rad)`; }")

io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
