# v400: no title screen. The game opens straight into the saved meadow (or the first-time intro);
# "Start over" (two taps to confirm) and the language picker move into How to play's settings rows.
import io
p='whisker-meadow.html'; s=io.open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; c=s.count(a); assert c==n,(c,a[:70]); s=s.replace(a,b)

# title screen starts hidden (no flash before the script runs)
rep('<div id="start">','<div id="start" hidden>')
# translations
rep('"New meadow": [','"Start over": ["להתחיל מחדש", "Recommencer", "Начать заново", "Ricomincia", "처음부터", "最初から"], "Sure? Tap again": ["בטוח? הקש שוב", "Sûr ? Touche encore", "Точно? Нажми ещё раз", "Sicuro? Tocca ancora", "정말요? 다시 누르세요", "本当に？もう一度タップ"], "New meadow": [')
# settings rows: language + start over
rep('''<div class="hrow"><span>Play log</span>''','''<div class="hrow"><span>Language</span><button id="hLang" data-notr lang="${LANG}">${FLAGS[LANG]} ${LANG_NAMES[LANG]}</button></div><div class="hrow"><span>Play log</span>''')
rep('''  $('#hDay').onclick=()=>{''','''  $('#hLang').onclick=()=>openLangPick();
  { const so=document.createElement('div'); so.className='hrow'; so.innerHTML='<span></span><button id="hReset" class="reset">Start over</button>'; $('#mbox .help').appendChild(so);
    let armed=0; $('#hReset').onclick=()=>{ const b=$('#hReset'); if(!armed){ armed=1; b.textContent='Sure? Tap again'; b.classList.add('arm'); setTimeout(()=>{ armed=0; if(b.isConnected){ b.textContent='Start over'; b.classList.remove('arm'); } },4000); return; } wipeSave(); }; }
  $('#hDay').onclick=()=>{''')
rep('''.help .hrow{''','''.help .reset{opacity:.75}.help .reset.arm{opacity:1;background:#e2557f;color:#fff}.help .hrow{''')
# boot straight into the game
rep('''$('#bPlay').onclick=()=>{ if(hasSave){ try{ loadGame(saved); }catch(e){ console.error(e); } } begin(); };''',
'''function wipeSave(){ W.wiped=true; try{ localStorage.removeItem(SAVE); localStorage.removeItem(SNAP_KEY); }catch(e){} SNAPS=[]; boardSync(true); location.reload(); }
$('#bPlay').onclick=()=>{ if(hasSave){ try{ loadGame(saved); }catch(e){ console.error(e); } } begin(); };
if(hasSave){ try{ loadGame(saved); }catch(e){ console.error(e); } } begin();''')
rep('''function saveGame(){ if(!W.started)return;''','''function saveGame(){ if(!W.started||W.wiped)return;''')
# music button stays in the HUD (it used to move onto the title card)
rep('''musT.b.classList.add('ontitle'); $('#start').appendChild(musT.b);''','''/* no title screen: the music button stays in the HUD */''')
# language picker: callable from settings, shown over everything
rep('''  b.onclick=()=>{ if($('#langPick'))return;''','''  b.onclick=()=>openLangPick(); window.openLangPick=()=>{ if($('#langPick'))return;''')
rep('''    st.appendChild(o); }; })();''','''    document.body.appendChild(o); }; })();''')
rep('#langPick{position:absolute;inset:0;z-index:3;','#langPick{position:fixed;inset:0;z-index:90;')
rep('.help .reset{opacity:.75}','.help #hLang svg{width:26px;height:18px;vertical-align:-3px;border-radius:3px}.help .reset{opacity:.75}')
io.open(p,'w',encoding='utf-8').write(s); print('ok')
