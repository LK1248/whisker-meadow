"""v381: scratching posts (a shop toy; each one comes in the next size: medium, short, tall) where cats rear up and scratch;
cats rub against a helper's legs, and the helper stops, kneels and pets them, then goes back to the job
(only one rub-pet per helper every 45 s, never on the way to an empty bowl, the wait is capped)"""
p='whisker-meadow.html'
s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(c,a[:80]); s=s.replace(a,b)

# ---------- scratching post: item, size, shop, icon, save ----------
rep("const FOODS=['food','premium'], TOYS=['ball','tree','bed','nip','gym'];","const FOODS=['food','premium'], TOYS=['ball','tree','bed','nip','gym','post'];")
rep("function itemR(it){ const T=it.tier||1; return ({",
    "const POST_H=[0.5,0.88,1.3], POST_B=[0.5,0.6,0.72]; /* short, medium, tall */\nfunction itemR(it){ const T=it.tier||1; if(it.kind==='post')return POST_B[it.size||0]*0.55; return ({")
rep("""function addItem(kind,pos){
  pos=pos||""","""function addItem(kind,pos,o){
  if(kind==='post'&&!(o&&o.size!=null))o={size:[1,0,2][countItems('post')%3]}; /* each new post is the next size */
  pos=pos||""")
rep("const it={kind,mesh:g,pos:g.position,occupant:null,occ:[]}; scene.add(g);","const it=Object.assign({kind,mesh:g,pos:g.position,occupant:null,occ:[]},o||{}); scene.add(g);")
rep("  else if(kind==='nip'){ g.add(mesh(G.box,0xb07a4f,",
"""  else if(kind==='post'){ const z=it.size||0, H=POST_H[z], B=POST_B[z], pr=[0.15,0.17,0.19][z];
    g.add(mesh(G.box,0xd9c3a3,{p:[0,0.035,0],s:[B,0.07,B]})); g.add(mesh(G.box,0xc9b08e,{p:[0,0.072,0],s:[B-0.06,0.008,B-0.06],cast:false}));
    g.add(mesh(G.cyl,0xc8a27a,{p:[0,H/2+0.07,0],s:[pr,H,pr]}));
    for(let i=0;i<Math.round(H/0.075);i++) g.add(mesh(new THREE.TorusGeometry(pr/2+0.006,0.013,5,14),i%2?0xb8915f:0xa98058,{p:[0,0.12+i*0.075,0],r:[Math.PI/2,0,0],cast:false})); /* sisal rope */
    const top=H+0.07; if(z===0) g.add(mesh(G.cyl,0xf4a6b8,{p:[0,top+0.02,0],s:[pr+0.06,0.04,pr+0.06]}));
    else { const r=z===2?0.46:0.34; g.add(mesh(G.cyl,0x9a86cf,{p:[0,top+0.03,0],s:[r,0.06,r]})); g.add(mesh(G.sph,0xb6a5e3,{p:[0,top+0.07,0],s:[r-0.06,0.04,r-0.06],cast:false}));
      g.add(mesh(G.cyl,0xffffff,{p:[r*0.42,top-0.15,0],s:[0.006,0.3,0.006],cast:false})); it.toy=mesh(G.sph,z===2?0xffd84d:0xff8fb1,{p:[r*0.42,top-0.31,0],s:[0.055,0.055,0.055]}); g.add(it.toy); } }
  else if(kind==='nip'){ g.add(mesh(G.box,0xb07a4f,""")
rep("  {id:'laser',name:()=>'Laser pointer',",
    "  {id:'post',name:()=>'Scratching post',desc:'Scratch & stretch',cost:()=>grow('post',18),max:()=>2+W.level,buy(){addItem('post');}},\n  {id:'laser',name:()=>'Laser pointer',")
rep("const PRICE_G={nip:1.5,","const PRICE_G={post:1.2,nip:1.5,")
rep("const IC={nip:'","const IC={post:'<rect x=\"5\" y=\"19\" width=\"14\" height=\"3\" rx=\"1\" fill=\"#d9c3a3\"/><rect x=\"10\" y=\"6\" width=\"4\" height=\"13\" fill=\"#c8a27a\"/><path d=\"M10 9h4M10 12h4M10 15h4\" stroke=\"#a98058\" stroke-width=\"1.3\"/><ellipse cx=\"12\" cy=\"5.5\" rx=\"6\" ry=\"1.8\" fill=\"#9a86cf\"/>',nip:'")
rep("items:items.map(i=>({kind:i.kind,x:i.pos.x,z:i.pos.z,portions:i.portions,prem:i.prem||0,dirt:i.dirt}))",
    "items:items.map(i=>({kind:i.kind,x:i.pos.x,z:i.pos.z,portions:i.portions,prem:i.prem||0,dirt:i.dirt,sz:i.size}))")
rep("for(const i of d.items){ const it=addItem(i.kind,new V3(i.x,0,i.z));","for(const i of d.items){ const it=addItem(i.kind,new V3(i.x,0,i.z),i.sz!=null?{size:i.sz}:null);")
rep('"Cozy naps": [','"Scratching post": ["עמוד גירוד", "Griffoir", "Когтеточка", "Tiragraffi", "스크래처", "爪とぎポール"], "Scratch & stretch": ["לשרוט ולהתמתח", "Griffer et s\'étirer", "Поточить и потянуться", "Graffiare e stiracchiarsi", "긁고 기지개", "ガリガリ、のびのび"], "Cozy naps": [')
# tall posts are walked around like trees; the short one is hopped like a cushion
rep("L.push(it.kind==='tree'||it.kind==='gym'?[it.pos.x,it.pos.z,r,'big',0,it.kind]:[it.pos.x,it.pos.z,r,'low',({nip:0.3,",
    "L.push(it.kind==='tree'||it.kind==='gym'||(it.kind==='post'&&it.size>0)?[it.pos.x,it.pos.z,r,'big',0,it.kind]:[it.pos.x,it.pos.z,r,'low',({post:0.62,nip:0.3,")

# ---------- cats: go scratch, and go rub a helper ----------
rep("  if(s.fun<85&&c.age>0.3&&Math.random()<0.07){ const n=nearest(items.filter(i=>i.kind==='nip'),c);",
"""  if(c.age>0.3&&W.time>(c.scrCD??(c.scrCD=W.time+rand(8,45)))&&Math.random()<0.15){ const n=nearest(items.filter(i=>i.kind==='post'&&!i.occupant),c); if(n&&dist2(n.pos,p)<8){ const [x,z]=approach(c,n,0.2+0.24*c.g.scale.x); goTo(c,x,z,'scratch',n); return; } } /* scratching post: a habit, not just for fun */
  if(helpers.length&&c.age>0.3&&s.aff>35&&W.time>(c.rubCD||0)&&Math.random()<0.08){ const hp=helpers.find(h=>h.g.visible&&!h.rubBy&&W.time>(h.rubCD||0)&&(h.state==='walk'||h.state==='idle')&&!(h.task&&(h.task.kind==='fill'||h.task.cat===c))&&dist2(h.g.position,p)<7);
    if(hp){ hp.rubBy=c; c.rubHp=hp; goTo(c,hp.g.position.x,hp.g.position.z,'rub',hp); c.run=true; return; } } /* trot over and rub a helper's legs */
  if(s.fun<85&&c.age>0.3&&Math.random()<0.07){ const n=nearest(items.filter(i=>i.kind==='nip'),c);""")
rep("    case 'walk': if(c.after==='play'&&c.afterData)c.target.copy(c.afterData.pos);",
    "    case 'walk': if(c.after==='play'&&c.afterData)c.target.copy(c.afterData.pos); if(c.after==='rub'&&c.afterData){ const hq=c.afterData.g.position, p=c.g.position, dx=p.x-hq.x, dz=p.z-hq.z, d=Math.hypot(dx,dz)||1; c.target.set(hq.x+dx/d*0.4,0,hq.z+dz/d*0.4); }")
rep("c.after==='play'?(c.afterData.tier>1?0.95:0.55):0.15)||c.stT<=0)arrive(c);","c.after==='play'?(c.afterData.tier>1?0.95:0.55):c.after==='rub'?0.25:0.15)||c.stT<=0)arrive(c);")
rep("  if(a==='nip'&&it){ c.heading=",
"""  if(a==='scratch'&&it&&items.includes(it)&&!it.occupant){ c.heading=Math.atan2(it.pos.x-c.g.position.x,it.pos.z-c.g.position.z); setState(c,'scratch',rand(3.5,5.5)); c.useItem=it; it.occupant=c; c.scrH=it.size||0; return; }
  if(a==='rub'&&it){ const hq=it.g.position, p=c.g.position; if(it.rubBy===c&&it.g.visible&&dist2(hq,p)<1.1&&(it.state==='walk'||it.state==='idle')){ helperHold(it,c); setState(c,'rub',rand(2.4,3.4)); c.rubA=Math.atan2(p.x-hq.x,p.z-hq.z); c.rubDir=Math.random()<0.5?1:-1; Snd.chirp(); return; }
    if(it.rubBy===c)it.rubBy=null; c.rubCD=W.time+20; }
  if(a==='nip'&&it){ c.heading=""")
rep("    case 'perch': s.fun=Math.min(100,",
"""    case 'scratch': s.fun=Math.min(100,s.fun+dt*2.2); s.aff=Math.min(100,s.aff+dt*0.05); if(c.useItem)c.heading=angLerp(c.heading,Math.atan2(c.useItem.pos.x-c.g.position.x,c.useItem.pos.z-c.g.position.z),dt*4);
      if(c.stT<=0){ c.scrCD=W.time+rand(40,80); setState(c,'idle',2.4); c.stretch=1.8; c.stretchKind='bow'; } break;
    case 'rub': { const hp=c.rubHp; if(!hp||hp.rubBy!==c||!helpers.includes(hp)){ setState(c,'idle',1); break; } const hq=hp.g.position, p=c.g.position, R=0.2+0.2*c.g.scale.x;
      c.rubA+=dt*1.1*c.rubDir; const tx=hq.x+Math.sin(c.rubA)*R, tz=hq.z+Math.cos(c.rubA)*R, k=Math.min(1,dt*5); p.x+=(tx-p.x)*k; p.z+=(tz-p.z)*k; /* a slow lap around the legs, flank pressed in */
      c.heading=angLerp(c.heading,Math.atan2(Math.cos(c.rubA)*c.rubDir,-Math.sin(c.rubA)*c.rubDir),dt*6); c.speed=0.28; s.aff=Math.min(100,s.aff+dt*0.3); c.purr=Math.max(c.purr,0.5);
      if(Math.random()<dt*0.8)spawnFx('h',p.clone().setY(0.8),1);
      if(c.stT<=0){ if(hp.state==='hold')helperRubPet(hp,c); else { hp.rubBy=null; c.rubCD=W.time+rand(50,90); setState(c,'idle',1.5); } } break; }
    case 'perch': s.fun=Math.min(100,""")
# poses
rep("  else if(st==='greet'||st==='bye'){ rx=-0.45;",
"""  else if(st==='scratch'){ const z=c.scrH||0, on=Math.sin(t*1.4+c.id)>-0.35, ph=t*11+c.id, a=on?0.38:0.04; /* rear up against the post, paws raking in turns, a pause now and then */
    rx=[-0.4,-0.78,-1.05][z]; const F=[-1.0,-1.4,-1.65][z]; legA=[F+Math.sin(ph)*a,F+Math.sin(ph+Math.PI)*a,0.25,0.25]; hx=-rx*0.55-0.1; eye=on?0.5:0.8; earOut=0.25; tailUp=0.35; swish=on?0.3:0.12; swSpd=5; }
  else if(st==='rub'){ const p=c.g.position, hp=c.rubHp, hq=hp?hp.g.position:p, rel=angDiff(c.heading,Math.atan2(hq.x-p.x,hq.z-p.z)), side=Math.sign(rel)||1;
    rz=-side*0.17; hy=clamp(rel,-0.9,0.9)*0.7; hz=-side*0.2+Math.sin(t*3)*0.1; hx=-0.1; tailUp=1.3; swish=0.07; swSpd=3; eye=0.45; coreY=0.47; }
  else if(st==='greet'||st==='bye'){ rx=-0.45;""")

# ---------- helpers: stop for a rubbing cat, pet it, then back to work ----------
rep("function helperArrive(hp){",
"""function helperHold(hp,c){ hp.saved={task:hp.task,target:hp.target.clone(),state:hp.state}; hp.state='hold'; hp.t=5; hp.route=null; } /* stop and look down: someone's at my feet */
function helperResume(hp){ const sv=hp.saved; hp.saved=null; hp.rubBy=null; hp.rubCD=W.time+45;
  if(sv&&sv.task&&(sv.task.kind!=='pet'||sv.task.cat.helped===hp)){ hp.task=sv.task; hp.target.copy(sv.target); hp.state='walk'; hp.t=15; } else { if(sv&&sv.task&&sv.task.cat&&sv.task.cat.helped===hp)sv.task.cat.helped=null; hp.task=null; hp.state='idle'; hp.t=rand(0.8,1.6); } }
function helperRubPet(hp,c){ const p=hp.g.position, cp=c.g.position; hp.heading=Math.atan2(cp.x-p.x,cp.z-p.z); hp.task={kind:'pet',cat:c,rub:true}; c.helped=hp; setState(c,'pet'); c.petT=2; c.heading=hp.heading+Math.PI; c.rubCD=W.time+rand(50,90);
  hp.state='kneel'; hp.t=rand(3,4.5); hp.tick=0.4; }
function helperArrive(hp){""")
rep("  if(hp.state==='idle'){ hp.speed=0; if(hp.t<=0)helperDecide(hp); }",
"""  if(hp.rubBy){ const rb=hp.rubBy; if(rb.carried||rb.away>0||rb.outside||rb.leaving||!(rb.state==='rub'&&rb.rubHp===hp||rb.state==='walk'&&rb.after==='rub'&&rb.afterData===hp||hp.task&&hp.task.rub&&hp.task.cat===rb)){ hp.rubBy=null; if(hp.state==='hold')helperResume(hp); } }
  if(hp.state==='hold'){ hp.speed=lerp(hp.speed,0,Math.min(1,dt*6)); const rb=hp.rubBy; if(rb)hp.heading=angLerp(hp.heading,Math.atan2(rb.g.position.x-p.x,rb.g.position.z-p.z),dt*2.5); if(!rb||hp.t<=0)helperResume(hp); } /* never stuck: 5 s at most */
  if(hp.state==='idle'){ hp.speed=0; if(hp.t<=0)helperDecide(hp); }""")
rep("""        else if(tk.kind==='pet')tk.cat.helped=null; }
      hp.task=null; hp.state='idle'; hp.t=hp.vol?rand(16,26):rand(1.5,3); }""",
"""        else if(tk.kind==='pet')tk.cat.helped=null; }
      if(tk&&tk.rub){ helperResume(hp); } else { hp.task=null; hp.state='idle'; hp.t=hp.vol?rand(16,26):rand(1.5,3); } }""")
# the rub-pet: the helper eases back to arm's length
rep("    if(tk&&tk.kind==='pet'){ const c=tk.cat; hp.tick-=dt;",
    "    if(tk&&tk.kind==='pet'){ const c=tk.cat; hp.tick-=dt; if(tk.rub){ const cp=c.g.position, dx=p.x-cp.x, dz=p.z-cp.z, d=Math.hypot(dx,dz)||1; if(d<0.7){ const k=Math.min(1,dt*3)*(0.72-d); p.x+=dx/d*k; p.z+=dz/d*k; } }")
# a rubbing cat doesn't shove the helper away
rep("for(const hp of helpers){ if(c.vault)break; const hpp=hp.g.position;","for(const hp of helpers){ if(c.vault)break; if(hp.rubBy===c)continue; const hpp=hp.g.position;")
open(p,'w',encoding='utf-8').write(s); print('patched v381')
