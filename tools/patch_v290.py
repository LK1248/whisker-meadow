"""v290: Adoption Day waits for morning.
Buying Adoption Day at night still works, but the day itself starts at sunrise. A short notice says so, and a small
chip (Adoption Day icon, moon, fast-forward) stays at the top while you wait: tap it to skip straight to morning."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("const I18N={",
    'const I18N={"Adoption Day starts in the morning": ["יום האימוץ יתחיל בבוקר", "La Journée adoption commence au matin", "День усыновления начнётся утром", "La Giornata delle adozioni inizia al mattino", "입양의 날은 아침에 시작해요", "里親デーは朝からはじまります"], '
    '"Skip to morning": ["דלגו לבוקר", "Passer au matin", "Сразу к утру", "Salta al mattino", "아침으로 건너뛰기", "朝までとばす"], ')
rep("avail:()=>!W.stat.aday&&W.homes.length>=1,buy(){ startAday(); }}",
    "avail:()=>!W.stat.aday&&!W.stat.adayWait&&W.homes.length>=1,buy(){ (W.night||0)>0?adayLater():startAday(); }}")
rep('<div id="adayPill" class="pill" hidden aria-label="Adoption Day">',
    '<button id="adayWait" class="pill" hidden aria-label="Skip to morning" title="Skip to morning"><svg viewBox="0 0 24 24"></svg><span>\U0001F319</span><b>⏩</b></button>'
    '<div id="adayPill" class="pill" hidden aria-label="Adoption Day">')
rep("#adayPill[hidden]{display:none}",
    "#adayPill[hidden]{display:none}#adayWait{position:fixed;top:64px;left:50%;transform:translateX(-50%);z-index:6;display:flex;align-items:center;gap:6px;padding:5px 12px 5px 8px;min-height:40px;font:800 18px var(--body);color:var(--ink)}#adayWait[hidden]{display:none}#adayWait svg{width:26px;height:26px}#adayWait b{background:var(--pink);color:#fff;border-radius:999px;padding:1px 9px;font-size:16px}")
rep("function adayPill(){ const el=$('#adayPill'), A=W.stat.aday; if(!el)return;",
    "function adayLater(){ W.stat.adayWait=1; closeModal(); toast(`${hIco(IC.aday,24)} \U0001F319 ${T('Adoption Day starts in the morning')}`,'',4200); Snd.chime(); rec('aday','wait'); adayPill(); saveGame(); } /* bought at night: starts at sunrise */\n"
    "function skipNight(){ if(!W.stat.adayWait)return; dayT=DAYLEN*0.955; Snd.pop(); rec('aday','skip'); } /* straight to dawn */\n"
    "document.addEventListener('click',e=>{ if(e.target.closest&&e.target.closest('#adayWait'))skipNight(); });\n"
    "function adayPill(){ const wt=$('#adayWait'); if(wt){ wt.hidden=!W.stat.adayWait||!W.started; if(!wt.dataset.ic){ wt.querySelector('svg').innerHTML=IC.aday; wt.dataset.ic=1; } }\n"
    "  const el=$('#adayPill'), A=W.stat.aday; if(!el)return;")
rep("function adayTick(dt){ const A=W.stat.aday; if(!A)return;",
    "function adayTick(dt){ if(W.stat.adayWait&&!((W.night||0)>0)){ W.stat.adayWait=0; startAday(); } const A=W.stat.aday; if(!A)return;")
s = s.replace("window.__wm={", "window.__wm={adayLater,skipNight,dayNow:()=>dayT,setDay:v=>{ dayT=v; },", 1)
open(P, 'w', encoding='utf-8').write(s)
print('v290 applied')
