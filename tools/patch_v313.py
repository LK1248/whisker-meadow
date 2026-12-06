"""v313: pair lesson hint hand - holds on the first cat longer (the ring fills, then it keeps holding), lifts the cat
slowly up, pauses, and only then glides gently over to the other cat and sets it down."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
old = ("      const cyc=pl.t%4.6; let x=sa.x,y=sa.y,sc=1; const gr=gh.querySelector('.gRing');\n"
"      if(gr){ const rp=cyc<0.3?0:cyc<1.8?(cyc-0.3)/1.5:cyc<3.4?1:0; gr.style.setProperty('--p',rp.toFixed(3)); gr.style.opacity=cyc<0.3||cyc>=3.4?0:1; }\n"
"      if(cyc<2.0){ sc=1-0.12*Math.min(1,cyc/0.3); }\n"
"      else if(cyc<3.4){ const k=(cyc-2.0)/1.4, e=k*k*(3-2*k); x=sa.x+(sb.x-sa.x)*e; y=sa.y+(sb.y-sa.y)*e-Math.sin(e*Math.PI)*50; sc=0.88; }\n"
"      else { x=sb.x; y=sb.y; sc=1; }\n"
"      gh.style.opacity=cyc>4.0?Math.max(0,1-(cyc-4.0)/0.6)*0.9:0.9;")
if s.count(old) != 1: sys.exit('no match')
new = ("      const cyc=pl.t%8; let x=sa.x,y=sa.y,sc=1; const gr=gh.querySelector('.gRing'); /* press, hold (ring fills, keep holding), lift slowly, pause, glide over, set down */\n"
"      if(gr){ const rp=cyc<0.3?0:cyc<1.8?(cyc-0.3)/1.5:cyc<7.3?1:0; gr.style.setProperty('--p',rp.toFixed(3)); gr.style.opacity=cyc<0.3||cyc>=7.3?0:1; }\n"
"      const ss=(a,b)=>{ const k=clamp((cyc-a)/(b-a),0,1); return k*k*(3-2*k); }, lift=ss(3.3,4.2)*(1-ss(6.9,7.3))*55, e=ss(5.1,6.9);\n"
"      if(cyc<7.3){ sc=1-0.12*Math.min(1,cyc/0.3); x=sa.x+(sb.x-sa.x)*e; y=sa.y+(sb.y-sa.y)*e-lift; }\n"
"      else { x=sb.x; y=sb.y; sc=1; }\n"
"      gh.style.opacity=cyc>7.5?Math.max(0,1-(cyc-7.5)/0.5)*0.9:0.9;")
s = s.replace(old, new)
open(P, 'w', encoding='utf-8').write(s)
print('v313 applied')
