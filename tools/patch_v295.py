"""v295: petting lesson - back to the original path over the nape, but the hand slows down as it reaches the nape and
picks up again on the back, so the change of direction isn't sudden. And when the player strokes too fast during the
lesson, the 'too fast' card on the left pulses with a red glow."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

# ---- back to v293's path, except the hand no longer teleports from the head down onto the back: it drops across the
#      crease over a short distance (a small 7 cm bridge instead of v294's wide smoothing) ----
i = s.index("function demoHs(k,x,z){"); j = s.index("function demoHd(k,x,z){")
s = s[:i] + s[j:]
rep("const R=0.2; let m=-1;", "const R=0.07; let m=-1;")
rep("y=demoHs(k,x,z), e=0.03,", "y=demoHd(k,x,z), e=0.012,", 2)
rep("demoHs(k,x,z-e)-demoHs(k,x,z+e)", "demoHd(k,x,z-e)-demoHd(k,x,z+e)", 2)
rep("demoHs(k,x-e,z)-demoHs(k,x+e,z)", "demoHd(k,x-e,z)-demoHd(k,x+e,z)", 2)

# ---- slow down into the nape (where the head meets the back) and ease out of it ----
rep("function demoGood(D,dt){",
    "/* stroke progress -> position on the back, with the hand slowing to ~25% speed at the nape and picking up again after */\n"
    "function demoWarp(k,s){ if(!k._wu){ const N=400, P=[]; for(let i=0;i<=N;i++)P.push(demoSurf(k,i/N)[0]); /* the hand's real path */\n"
    "    let un=60, lo=9; for(let i=80;i<=240;i++)if(P[i].y<lo){ lo=P[i].y; un=i; } /* the bottom of the drop off the head: where the first arc turns into the second */ const L=[0]; for(let i=1;i<=N;i++)L.push(L[i-1]+P[i].distanceTo(P[i-1])); const Ln=L[un];\n"
    "    const T=[0]; for(let i=1;i<=N;i++){ const x=((L[i]+L[i-1])/2-Ln)/0.1, v=1-0.8*Math.exp(-x*x); T.push(T[i-1]+(L[i]-L[i-1])/v); } k._wu=T.map(x=>x/T[N]); k._un=un/N; } /* even speed along the path, slowing to ~22% through the nape */\n"
    "  const T=k._wu, N=T.length-1; let lo=0, hi=N; while(hi-lo>1){ const m=(lo+hi)>>1; if(T[m]<=s)lo=m; else hi=m; } return (lo+clamp((s-T[lo])/((T[hi]-T[lo])||1),0,1))/N; }\n"
    "function demoGood(D,dt){")
rep("const q=ph/DG_ON, u=dS(q), press=", "const q=ph/DG_ON, u=demoWarp(k,dS(q)), press=")

# ---- stroking too fast during the lesson: the left card pulses red ----
rep("function floatHourglass(x,y,fast){",
    "function demoWarn(){ const b=document.querySelector('#demo:not([hidden]) .bad'); if(!b)return; b.classList.add('warn'); clearTimeout(demoWarn.t); demoWarn.t=setTimeout(()=>b.classList.remove('warn'),1800); }\n"
    "function floatHourglass(x,y,fast){ demoWarn();")
rep("#demo .bad{right:calc(50% + 5px)}",
    "#demo .bad{right:calc(50% + 5px);transform-origin:100% 30%}"
    "#demo .bad.warn{animation:dWarn .6s ease-in-out infinite}"
    "@keyframes dWarn{0%,100%{transform:scale(1);box-shadow:0 10px 26px rgba(30,20,45,.38),inset 0 0 0 3px rgba(255,255,255,.7),0 0 0 3px rgba(235,60,50,.55),0 0 10px 2px rgba(235,60,50,.35)}"
    "50%{transform:scale(1.07);box-shadow:0 10px 26px rgba(30,20,45,.38),inset 0 0 0 3px rgba(255,255,255,.7),0 0 0 6px rgba(235,60,50,.95),0 0 26px 10px rgba(235,60,50,.6)}}")
s = s.replace("window.__wm={", "window.__wm={demoWarp,demoWarn,", 1)
open(P, 'w', encoding='utf-8').write(s)
print('v295 applied')
