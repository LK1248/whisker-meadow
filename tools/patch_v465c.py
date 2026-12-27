# v465: Games switch in settings (off unless turned on)
p='whisker-meadow.html'; s=open(p,encoding='utf-8',newline='').read()
def rep(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
rep("""</button></div>`:''}<div class="hrow"><span>Day &amp; night</span>""","""</button></div>`:''}<div class="hrow"><span>Games</span><button id="sGames">${GAMES.on?'On':'Off'}</button></div><div class="hrow"><span>Day &amp; night</span>""")
rep("  if($('#sVib'))$('#sVib').onclick","  $('#sGames').onclick=()=>{ setGames(!GAMES.on); $('#sGames').textContent=GAMES.on?'On':'Off'; };\n  if($('#sVib'))$('#sVib').onclick")
rep("function actForce(kind){","""const GAMES={on:false}; try{ GAMES.on=localStorage.getItem('wm_games')==='1'; }catch(e){} /* the calm games: off until turned on in the settings */
function setGames(on){ GAMES.on=on; try{ localStorage.setItem('wm_games',on?'1':'0'); }catch(e){} rec('act','games '+(on?'on':'off')); if(on)ACT.next=W.time+20; /* the first one comes soon */ else { if(ACT.cur)actEnd('off'); actInvGone(); } }
function actForce(kind){""")
rep("if(W.time>=ACT.next&&(ACT.chk","if(GAMES.on&&W.time>=ACT.next&&(ACT.chk")
rep('"Bring cats to the blanket": [','"Games": ["משחקים", "Jeux", "Игры", "Giochi", "게임", "ゲーム"], "Bring cats to the blanket": [')
rep("window.__wm={ACT,","window.__wm={GAMES,setGames,ACT,")
open(p,'w',encoding='utf-8',newline='').write(s)
