# v422: (1) meows 1 and 5 dropped (user: rooster-like), 2 3 4 stay
# (2) the money loop keeps being taught: when no cat has been to the fair for a while, a wordless hint walks the player
#     through whatever is missing (food, litter, love, brushing) for the cat closest to ready, then to the fair, ending in a coin.
#     Sending cats without help spaces the hints out (75 s -> 200 s -> 8 min).
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)


# 1. meows
i = s.index('const MEOWS=['); j = s.index('];\n', i)
clips = s[i + len('const MEOWS=['):j].split(',\n')
assert len(clips) == 5
s = s[:i] + 'const MEOWS=[' + ',\n'.join(clips[1:4]) + s[j:]
rep('/* real cat meows: 5 short clips', '/* real cat meows: 3 short clips')

# 2. the money hints
rep("const HINTS=[\n", r"""/* ---- how money works, again and again until it sticks: brush -> fair -> coin ---- */
const COIN_I='<circle cx="12" cy="12" r="9.5" fill="#f6c443" stroke="#d99a1e" stroke-width="2"/><text x="12" y="16.6" font-size="13" text-anchor="middle" fill="#8a5a00" font-weight="800" font-family="Nunito,sans-serif">$</text>';
const HARR='<svg viewBox="0 0 24 24" width="18" height="22" style="vertical-align:middle;margin:0 2px"><path d="M3 12h15m-6-6l6 6-6 6" fill="none" stroke="#b9a89a" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>';
const FAIR_COIN=()=>fairBadge(0,30)+HARR+hIco(COIN_I,26);
const EARN={hot:0,hold:0,miss:0,c:null,at:-1,step:null};
function earnDue(){ const st=W.stat; if(!W.started||!st.brushTut||st.aday||(W.night||0)>=0.5||tutQuiet()||W.time<EARN.hold)return false;
  if(st.fairOwn==null){ st.fairOwn=(st.shows||0)>=6?3:0; if(st.fairT==null)st.fairT=st.shows>1?W.time:0; } /* saves from before this */
  return W.time-Math.max(st.fairT||0,st.brushTutT||0)>(st.fairOwn>=3?480:st.fairOwn?200:75); }
function earnStep(){ if(EARN.at===W.time)return EARN.step; EARN.at=W.time; /* what the cat closest to the fair still needs */
  const cs=W.cats.filter(c=>c.age>=1&&c.away<=0&&!c.carried&&!c.outside&&!c.leaving&&c.showCD<=0&&!(W.family&&W.family.cat===c)), gap=c=>Math.max(0,GROOM_FAIR-c.s.groom)+1.5*Math.max(0,55-c.s.aff)+3*Math.max(0,60-c.s.health)-(c===EARN.c?25:0);
  const r=cs.filter(showReady).sort((a,b)=>b.s.groom-a.s.groom)[0]; if(r){ EARN.c=r; return EARN.step={k:'show',c:r}; }
  for(const c of cs.sort((a,b)=>gap(a)-gap(b))){ let k=null, it=null;
    if(c.s.health<60||c.s.full<25){ if((W.food||0)+(W.premium||0)>0&&c.s.full<60)it=items.find(i=>i.kind==='bowl'&&!i.portions); if(it)k='feed'; else { it=items.find(i=>i.kind==='litter'&&i.dirt>=2); if(it)k='litter'; } if(!k&&c.s.health<60)continue; }
    if(!k)k=c.s.aff<55?'pet':c.s.groom<GROOM_FAIR||c.fleas?'brush':null;
    if(k){ EARN.c=c; return EARN.step={k,c,it}; } }
  return EARN.step=null; }
function earnIs(k){ if(!earnDue())return false; const e=earnStep(); return !!e&&e.k===k; }
const earnAt=(k,f)=>()=>{ const e=earnStep(); return e&&e.k===k?f(e):null; };
const HINTS=[
""")
rep("  {id:'belly',when:()=>false&&", r"""  {id:'earnHand',earn:true,redo:true,when:()=>W.tool!=='hand'&&(earnIs('show')||earnIs('pet')),el:'[data-tool=hand]',g:'tap',label:()=>toolIco('hand')+HARR+(earnIs('pet')?hIco(H_HEART,26)+HARR:'')+FAIR_COIN(),done:()=>W.tool==='hand'},
  {id:'earnShow',earn:true,redo:true,get el(){ return tag.c&&showReady(tag.c)&&!$('#tShow').hidden?'#tShow':null; },when:()=>W.tool==='hand'&&W.stat.shows>0&&earnIs('show'),at:earnAt('show',e=>headOf(e.c)),g:'tap',label:FAIR_COIN,done:()=>!earnDue()},
  {id:'earnFeed',earn:true,redo:true,when:()=>earnIs('feed'),at:earnAt('feed',e=>e.it.pos.clone().setY(0.2)),g:'tap',label:()=>hIco(IC.food),done:()=>!earnIs('feed')},
  {id:'earnLitter',earn:true,redo:true,when:()=>earnIs('litter'),at:earnAt('litter',e=>e.it.pos.clone().setY(0.3)),g:'tap',label:()=>hIco(IC.litter),done:()=>!earnIs('litter')},
  {id:'earnPet',earn:true,redo:true,when:()=>W.tool==='hand'&&earnIs('pet'),at:earnAt('pet',e=>bodyOf(e.c)),g:'stroke',label:()=>hIco(H_HEART,26)+HARR+FAIR_COIN(),done:()=>!earnIs('pet')},
  {id:'earnBrush0',earn:true,redo:true,when:()=>W.tool!=='brush'&&earnIs('brush'),el:'[data-tool=brush]',g:'tap',label:()=>BRUSH_HINT+HARR+FAIR_COIN(),done:()=>W.tool==='brush'},
  {id:'earnBrush',earn:true,redo:true,when:()=>W.tool==='brush'&&earnIs('brush'),at:earnAt('brush',e=>bodyOf(e.c)),g:'stroke',label:()=>BRUSH_HINT+HARR+FAIR_COIN(),done:()=>!earnIs('brush')},
  {id:'belly',when:()=>false&&""")
# the first fair lesson ends in a coin too
rep("stroke-linejoin=\"round\"/></svg>'+fairBadge(0,30),done:()=>W.tool==='hand',redo:true}", "stroke-linejoin=\"round\"/></svg>'+FAIR_COIN(),done:()=>W.tool==='hand',redo:true}")
rep("g:'tap',label:()=>fairBadge(0,30),done:()=>W.stat.shows>0}", "g:'tap',label:FAIR_COIN,done:()=>W.stat.shows>0}")
# running them: steps follow each other at once; ignored ones back off
rep("if(h.id==='show0'){ W.show0T=W.time; hintGap=0.4; } return; }", "if(h.id==='show0'){ W.show0T=W.time; hintGap=0.4; } if(h.earn){ EARN.hot=W.time+6; EARN.miss=0; hintGap=0.4; } return; }")
rep("    if(hintT>22&&h.id!=='calm'", "    if(h.earn){ if(petRecent())hintT=Math.min(hintT,8); if(hintT>20){ EARN.miss++; EARN.hold=W.time+Math.min(300,75*EARN.miss); hideHint('ignored'); return; } }\n    if(hintT>22&&h.id!=='calm'")
rep("if(!s.ok){ hintEl.hidden=true; return; } x=s.x; y=s.y; }", "if(h.earn&&!camUser()&&(!s.ok||s.x<40||s.x>innerWidth-40||s.y<110||s.y>innerHeight-150)){ cam.focus={g:{position:v.clone()}}; cam.focusT=0.6; } /* bring it into view */ if(!s.ok){ hintEl.hidden=true; return; } x=s.x; y=s.y; }")
rep("  if(hintGap>0||!W.hints||!W.started||W.paused||tips.cur||!(gapOk||fairNext)", "  const earnNext=W.time<EARN.hot; /* the next step of the money lesson */\n  if(hintGap>0||!W.hints||!W.started||W.paused||tips.cur||!(gapOk||fairNext||(earnNext&&!uiUp()))")
rep("if(petting&&h.id!=='pet'&&h.id!=='belly')continue;", "if(earnNext&&!h.earn)continue; if(petting&&h.id!=='pet'&&h.id!=='belly'&&!(earnNext&&h.earn))continue;")
rep("if(!(fairNext&&h.id==='show')){", "if(!(fairNext&&h.id==='show')&&!(earnNext&&h.earn)){")
rep("c.away=25; c.g.visible=false; W.stat.shows++;", "c.away=25; c.g.visible=false; W.stat.shows++; if(W.stat.shows>1&&!(curHint&&curHint.earn)&&W.time>EARN.hot)W.stat.fairOwn=(W.stat.fairOwn||0)+1; W.stat.fairT=W.time;")
rep("window.__wm={RealMeow,", "window.__wm={RealMeow,EARN,earnDue,earnStep,")
io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
