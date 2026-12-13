"""v364: finding a runaway is a reunion: the cat hops up at you, meowing, until you calm it with 5 pets (hearts + rising chimes, softer meows; then a burst of love, +40, and it walks home) or pick it up (love halved if it wasn't calm yet; it stays where you carry it, and walks home through the gate if dropped outside)"""
p='whisker-meadow.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
# found -> reunion instead of walking straight home
rep("floatWorld(c.g.position.clone().setY(1.2),'Found you!'); comeHome(c); }",
    "floatWorld(c.g.position.clone().setY(1.2),'Found you!'); reunionStart(c); }\n"
    "const REU_NOTES=[659,784,880,1047,1319];\n"
    "function reunionStart(c){ clearTrail(); $('#missing').hidden=true; runBlock(false); c.hideC=null; c.reunion={n:0,t:0,hopT:0.35,meowT:0.15}; setState(c,'reunion'); c.speed=0; }\n"
    "function reunionTick(c,dt){ const U=c.reunion; if(!U){ setState(c,'idle',1); return; } U.t+=dt; c.speed=lerp(c.speed,0,Math.min(1,dt*6)); const cp=camera.position; c.heading=angLerp(c.heading,Math.atan2(cp.x-c.g.position.x,cp.z-c.g.position.z),Math.min(1,dt*5)); /* faces you */\n"
    "  const k=U.n/5, held=P.mode==='stroke'&&S.cat===c; U.hopT-=dt; if(!held&&U.hopT<=0&&!(c.hopT>0)){ hop(c,0.36-0.24*k,0.5-0.1*k); U.hopT=lerp(0.75,2.4,k)*rand(0.85,1.15); } /* hops up at you, calmer with every pet */\n"
    "  U.meowT-=dt; if(U.meowT<=0){ U.meowT=lerp(1.2,3.4,k)*rand(0.8,1.2); Snd.meow(1.18+0.12*Math.random()-0.12*k,0.8*(1-0.75*k),0.35*(1-k)); }\n"
    "  if(U.t>75){ c.reunion=null; comeHome(c); } } /* left alone too long: it heads home by itself */\n"
    "function reunionPet(c){ const U=c.reunion; if(!U)return; U.n++; c.purr=Math.max(c.purr,0.3+0.12*U.n); U.hopT=Math.max(U.hopT,1.2); U.meowT=Math.max(U.meowT,1.4);\n"
    "  spawnFx('h',c.g.position.clone().setY(0.9),1+U.n,0.3,0.3); if(Snd.ac)Snd.note(REU_NOTES[Math.min(4,U.n-1)],Snd.ac.currentTime,0.16,0.5,'sine');\n"
    "  if(U.n>=5){ c.reunion=null; c.s.aff=Math.min(100,c.s.aff+40); spawnFx('h',c.g.position.clone().setY(1),16,0.8,0.5); Snd.chime(); c.purr=1; c.slowBlink=1.9; comeHome(c); } } /* calm: a burst of love, then home */\n"
    "function outsideHome(c){ const h=LV().half; c.outside=true; walkPath(c,[new V3(clamp(c.g.position.x*0.5,-0.4,0.4),0,-h-1.0),new V3(0,0,-h+0.6),new V3(rand(-1,1),0,-h+2)],'home',1.0); } /* dropped outside the fence: back in through the gate */")
# state machine
rep("    case 'hiding': {","    case 'reunion': { reunionTick(c,dt); break; }\n    case 'hiding': {")
# petting a reunion cat counts toward calming it
rep("if(c.state==='hiding'){ foundCat(c); return; } if(c.away>0||c.carried||c.leaveT>0||c.outside||",
    "if(c.state==='reunion'){ reunionPet(c); return; } if(c.state==='hiding'){ foundCat(c); return; } if(c.away>0||c.carried||c.leaveT>0||c.outside||")
rep("function petMove(c,len,zone){ c.touchZ=zone; c.touchT=W.time;\n  if(c.state==='hiding'){ foundCat(c); return; }\n  if(c.away>0||c.carried||c.leaveT>0||c.outside||",
    "function petMove(c,len,zone){ c.touchZ=zone; c.touchT=W.time;\n  if(c.state==='hiding'){ foundCat(c); return; }\n  if(c.away>0||c.carried||c.leaveT>0||(c.outside&&c.state!=='reunion')||")
rep("if(!['flop','sleep','pet','eat','litter','perch','shelter'].includes(c.state))setState(c,'pet');",
    "if(!['flop','sleep','pet','eat','litter','perch','shelter','reunion'].includes(c.state))setState(c,'pet');")
rep("function petReact(c){ if(!c||c.carried||c.outside||","function petReact(c){ if(!c||c.carried||c.outside||c.state==='reunion'||")
# picking it up
rep("function startCarry(c){ $('#ring').hidden=true;",
    "function startCarry(c){ $('#ring').hidden=true; if(c.state==='reunion'){ const U=c.reunion; c.reunion=null; if(U&&U.n<5){ c.s.aff*=0.5; showIcon(c,'huff',1.4); } /* grabbed before it calmed down */ c.carryOut=true; c.outside=false; setState(c,'idle',1); if(W.runaway&&W.runaway.c===c){ clearTrail(); W.runaway=null; } }")
rep("else if(P.mode==='carry'){ const p=groundAt(e,tmp); if(p){ P.cat.g.position.x=clampX(p.x,0.35); P.cat.g.position.z=clampZ(p.z,0.35); } }",
    "else if(P.mode==='carry'){ const p=groundAt(e,tmp); if(p){ const o=P.cat.carryOut&&!inB(P.cat.g.position.x,P.cat.g.position.z,0.35); /* picked up outside: no snapping back in */ if(o){ const B=bnd(); P.cat.g.position.x=clamp(p.x,B.x0-12,B.x1+12); P.cat.g.position.z=clamp(p.z,B.z0-12,B.z1+12); } else { if(P.cat.carryOut&&inB(p.x,p.z,0.35))P.cat.carryOut=false; P.cat.g.position.x=clampX(p.x,0.35); P.cat.g.position.z=clampZ(p.z,0.35); } } }")
rep("function dropCat(c){ if(!c.carried)return; c.carried=false; setState(c,'idle',rand(2,4)); W.stat.drops++;",
    "function dropCat(c){ if(!c.carried)return; c.carried=false; setState(c,'idle',rand(2,4)); W.stat.drops++; if(c.carryOut){ c.carryOut=false; if(!inB(c.g.position.x,c.g.position.z,0.3)){ outsideHome(c); if(P.cat===c)P.mode=null; handVis(); return; } }")
rep("function hopFree(c){ c.carried=false; if(P.cat===c&&P.mode==='carry')P.mode='none'; c.s.aff=Math.max(0,c.s.aff-3); hop(c,0.3,0.45); showIcon(c,'huff',1.5);",
    "function hopFree(c){ c.carried=false; if(P.cat===c&&P.mode==='carry')P.mode='none'; c.s.aff=Math.max(0,c.s.aff-3); hop(c,0.3,0.45); showIcon(c,'huff',1.5); if(c.carryOut){ c.carryOut=false; if(!inB(c.g.position.x,c.g.position.z,0.3)){ outsideHome(c); W.stat.drops++; handVis(); return; } }")
open(p,'w',encoding='utf-8').write(s); print('patched v364')
s=open(p,encoding='utf-8').read()
# hopping stops once petting starts; meows keep going, softer with each pet
rep("const k=U.n/5, held=P.mode==='stroke'&&S.cat===c; U.hopT-=dt; if(!held&&U.hopT<=0&&!(c.hopT>0)){",
    "const k=U.n/5, held=P.mode==='stroke'&&S.cat===c; if(held)U.petted=true; U.hopT-=dt; if(!U.petted&&U.hopT<=0&&!(c.hopT>0)){")
rep("if(U.t>75){ c.reunion=null; comeHome(c); } }","if(U.t>75){ c.reunion=null; c.reuHalf=false; W.runaway?comeHome(c):outsideHome(c); } }")
rep("Snd.chime(); c.purr=1; c.slowBlink=1.9; comeHome(c); } }","Snd.chime(); c.purr=1; c.slowBlink=1.9; c.reuHalf=false; W.runaway?comeHome(c):outsideHome(c); } }")
# picked up: love halved (once per runaway), meows at full volume while held; put down outside: the reunion starts again
rep("if(U&&U.n<5){ c.s.aff*=0.5; showIcon(c,'huff',1.4); }","if(U&&U.n<5){ if(!c.reuHalf){ c.s.aff*=0.5; c.reuHalf=true; } showIcon(c,'huff',1.4); c.wildMeow=0.2; }")
rep("if(!inB(c.g.position.x,c.g.position.z,0.3)){ outsideHome(c); if(P.cat===c)P.mode=null; handVis(); return; } }",
    "if(!inB(c.g.position.x,c.g.position.z,0.3)){ c.outside=true; if(c.wildMeow!=null){ c.wildMeow=null; reunionStart(c); } else outsideHome(c); if(P.cat===c)P.mode=null; handVis(); return; } } c.wildMeow=null;")
rep("if(c.carryOut){ c.carryOut=false; if(!inB(c.g.position.x,c.g.position.z,0.3)){ outsideHome(c); W.stat.drops++; handVis(); return; } }",
    "if(c.carryOut){ c.carryOut=false; if(!inB(c.g.position.x,c.g.position.z,0.3)){ c.outside=true; if(c.wildMeow!=null){ c.wildMeow=null; reunionStart(c); } else outsideHome(c); W.stat.drops++; handVis(); return; } } c.wildMeow=null;")
rep("function reunionStart(c){","function wildTick(dt){ for(const c of W.cats){ if(c.wildMeow==null)continue; if(!c.carried){ c.wildMeow=null; continue; } c.wildMeow-=dt; if(c.wildMeow<=0){ c.wildMeow=rand(1.0,1.5); Snd.meow(1.22+0.1*Math.random(),0.8,0.35); } } } /* grabbed before it calmed: loud meows while held */\nfunction reunionStart(c){")
rep("  const R=W.runaway; if(!R&&document.getElementById('runBlock')","  wildTick(dt); const R=W.runaway; if(!R&&document.getElementById('runBlock')")
open(p,'w',encoding='utf-8').write(s); print('meow rules')
