# v398: Grand Adoption Day, a $6000 once-only upgrade
import io
p='whisker-meadow.html'; s=io.open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:70]); s=s.replace(a,b)
rep("""const ADAY_LEN=420, ADAY_GOAL=4, ADAY_COST=1000;""","""const ADAY_LEN=420, ADAY_GOAL=4, ADAY_COST=1000, GRAND_COST=6000;
function grandOn(){ return !!W.stat.grand; } function adayGoal(){ return grandOn()?8:ADAY_GOAL; } function adayPrize(){ return grandOn()?1500:500; }""")
# goal / floor / length
rep("""function startAday(){ const len=Math.max(120,Math.min(ADAY_LEN,dayLeft())); W.stat.aday={t:len,len,n:0,goal:ADAY_GOAL,""",
"""function startAday(){ const len=Math.max(120,grandOn()?Math.min(1200,dayLeft()):Math.min(ADAY_LEN,dayLeft())); W.stat.aday={t:len,len,n:0,goal:adayGoal(),""")
rep("""return Math.max(3,Math.min(c0-ADAY_GOAL,Math.ceil(c0*0.4))); }""","""return Math.max(3,Math.min(c0-(A&&A.goal||ADAY_GOAL),Math.ceil(c0*(grandOn()?0.3:0.4)))); }""")
# prize + fireworks
rep("""A.won=true; W.money+=500; W.earned+=500;""","""A.won=true; const pz=adayPrize(); W.money+=pz; W.earned+=pz; if(grandOn())A.fw={t:0,k:0};""")
rep("""toast(`${hIco(IC.aday,24)} Adoption Day goal! +$500`,'badge',4200);""","""toast(`${hIco(IC.aday,24)} ${grandOn()?T('Grand Adoption Day')+'!':T('Adoption Day goal!')} +$${pz}`,'badge',4200);""")
rep("""  for(const f of adayAnims)f(tt,dt); }""","""  for(const f of adayAnims)f(tt,dt);
  if(A&&A.fw){ const F=A.fw; F.t+=dt; if(F.t>=F.k*0.42&&F.k<16){ F.k++; const B=bnd(); const p=new V3(rand(B.x0+2,B.x1-2),rand(5.5,8.5),rand(B.z0-1,(B.z0+B.z1)/2)); spawnFx('spark',p,22,1.3); spawnFx('h',p,6,1.0,0.35); Snd.pop(); } if(F.k>=16)A.fw=null; } } /* fireworks for a Grand goal */""")
# families choose on their own (Grand only): after a few seconds at the gate they take a cat of the kind they hoped for
rep("""  else { f.t+=dt;
""","""  else { f.t+=dt;
    if(grandOn()&&W.stat.aday&&f.atGate&&['arrive','wait'].includes(f.state)&&!f.cat&&!W.pickHome&&!cardUp()&&$('#modal').hidden){ f.selfT=(f.selfT||0)+dt; if(f.selfT>6){ f.selfT=0; const c=W.cats.find(k=>readyHome(k)&&famWish(k)&&(k.fairs||0)<2&&!k.carried&&k.state!=='path'); if(c){ rec('family','self-pick '+c.name); pickForHome(c); } } } else f.selfT=0;
""")
# shop
rep("""{id:'aday',name:()=>'Adoption Day',desc:'Families all day · 4 homes: +$500',""","""{id:'aday',name:()=>grandOn()?'Grand Adoption Day':'Adoption Day',get desc(){ return grandOn()?'Families all day · 8 homes: +$1500':'Families all day · 4 homes: +$500'; },""")
rep("""  {id:'aday',""","""  {id:'grand',lv:5,name:()=>'Grand Adoption Day',desc:'8 homes: +$1500 · all day · families choose',cost:()=>GRAND_COST,avail:()=>!W.stat.grand&&!!W.stat.gate2&&(W.stat.adayWins||0)>=1,need:()=>5,buy(){ W.stat.grand=1; const A=W.stat.aday; if(A){ A.goal=Math.max(A.goal,8); A.won=A.n>=A.goal; adayDecor(true); } Snd.chime(); spawnFx('spark',new V3(0,3,-LV().half-2),30,2.2); toast(`${hIco(IC.grand,24)} ${T('Grand Adoption Day')}!`,'badge',4200); saveGame(); }},
  {id:'aday',""")
rep("""const IC={gate2:""","""const IC={grand:'<path d="M12 2.5l2.8 5.7 6.2.9-4.5 4.4 1.1 6.2L12 16.8l-5.6 2.9 1.1-6.2L3 9.1l6.2-.9z" fill="#ffd23f" stroke="#c99a1e" stroke-width="1.2" stroke-linejoin="round"/><path d="M12 14.6c-2-1.4-3.2-2.5-3.2-3.7 0-.9.7-1.6 1.6-1.6.7 0 1.2.4 1.6.9.4-.5.9-.9 1.6-.9.9 0 1.6.7 1.6 1.6 0 1.2-1.2 2.3-3.2 3.7z" fill="#ff6f91"/>',gate2:""")
# billboard: a gold star and "Grand" ribbon once owned
rep("""    balloonBunch(bb,-3.4,0.1,3.6,5,1); balloonBunch(bb,3.4,0.1,3.6,5,4);""","""    if(grandOn()){ const rb=new THREE.Mesh(new THREE.PlaneGeometry(2.8,0.7),new THREE.MeshBasicMaterial({map:signTex(512,128,(x,w,h)=>{ x.fillStyle='#f6c443'; x.beginPath(); x.moveTo(0,0); x.lineTo(w,0); x.lineTo(w-28,h/2); x.lineTo(w,h); x.lineTo(0,h); x.lineTo(28,h/2); x.closePath(); x.fill(); x.fillStyle='#7a4e12'; x.textAlign='center'; x.textBaseline='middle'; x.font='700 84px Fredoka, sans-serif'; x.fillText(T('Grand'),w/2,h/2+4,420); }),transparent:true,side:THREE.DoubleSide})); rb.position.set(0,5.72,0.1); bb.add(rb);
      const sh=new THREE.Shape(); for(let i=0;i<10;i++){ const a=Math.PI/2+i*Math.PI/5, r=i%2?0.42:1; i?sh.lineTo(Math.cos(a)*r,Math.sin(a)*r):sh.moveTo(Math.cos(a)*r,Math.sin(a)*r); } const st=new THREE.Mesh(new THREE.ShapeGeometry(sh),new THREE.MeshBasicMaterial({color:0xffd23f,side:THREE.DoubleSide})); st.position.set(0,6.75,0.1); st.scale.setScalar(0.62); bb.add(st);
      const sg2=new THREE.Sprite(new THREE.SpriteMaterial({map:iconTexture('glowY'),transparent:true,depthWrite:false,opacity:0.5,blending:THREE.AdditiveBlending})); sg2.position.set(0,6.75,0.15); sg2.scale.setScalar(2.2); bb.add(sg2);
      adayAnims.push(t=>{ st.rotation.y=t*1.4; sg2.material.opacity=0.35+0.2*Math.sin(t*3); }); }
    balloonBunch(bb,-3.4,0.1,3.6,5,1); balloonBunch(bb,3.4,0.1,3.6,5,4);""")
# translations
rep("""const I18N={""","""const I18N={"Grand Adoption Day": ["יום אימוץ חגיגי", "Grande journée d'adoption", "Большой день усыновления", "Grande giornata delle adozioni", "그랜드 입양의 날", "グランド譲渡会"], "Grand": ["חגיגי", "Grand", "Большой", "Grande", "그랜드", "グランド"], "8 homes: +$1500 · all day · families choose": ["8 בתים: ‎+$1500 · כל היום · משפחות בוחרות", "8 foyers : +1500 $ · toute la journée · les familles choisissent", "8 домов: +$1500 · весь день · семьи выбирают сами", "8 case: +$1500 · tutto il giorno · le famiglie scelgono", "8가정: +$1500 · 하루 종일 · 가족이 직접 골라요", "8家族: +$1500 · 一日中 · 家族が選びます"], "Families all day · 8 homes: +$1500": ["משפחות כל היום · 8 בתים: ‎+$1500", "Des familles toute la journée · 8 foyers : +1500 $", "Семьи весь день · 8 домов: +$1500", "Famiglie tutto il giorno · 8 case: +$1500", "하루 종일 가족 방문 · 8가정: +$1500", "一日中家族が来ます · 8家族: +$1500"], "Adoption Day goal!": ["יעד יום האימוץ!", "Objectif de la journée d'adoption !", "Цель дня усыновления!", "Obiettivo della giornata!", "입양의 날 목표 달성!", "譲渡会の目標達成!"], """)
io.open(p,'w',encoding='utf-8').write(s); print('ok')
