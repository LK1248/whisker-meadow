"""v211: 'Save log' works inside the Claude artifact viewer: it saves through the viewer's download capability (the
viewer confirms the file), and falls back to a normal browser download when the game runs on its own."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count: sys.exit(f'match count {n} != {count} for: {old[:80]}')
    s = s.replace(old, new)

rep("function recDownload(){ const b=new Blob([recText()],{type:'text/plain'}), a=document.createElement('a'), d=new Date(); a.href=URL.createObjectURL(b); a.download=`whisker-meadow-log-${d.toISOString().slice(0,16).replace(/[:T]/g,'-')}.txt`;",
    "let DL=null; if(window.claude&&window.claude.use)window.claude.use('downloads').then(d=>{ DL=d; }).catch(()=>{});\n"
    "async function recDownload(){ const t=recText(), d=new Date(), name=`whisker-meadow-log-${d.toISOString().slice(0,16).replace(/[:T]/g,'-')}.txt`;\n"
    "  if(DL){ try{ await DL.save({filename:name,data:t}); rec('logSaved'); }catch(e){ rec('logSave',e&&e.code||'failed'); if(!(e&&e.code==='declined'))openModal(`<h3>Play log</h3><textarea readonly style=\"width:100%;height:50vh;font:11px monospace\">${t.replace(/&/g,'&amp;').replace(/</g,'&lt;')}</textarea>`); } return; }\n"
    "  const b=new Blob([t],{type:'text/plain'}), a=document.createElement('a'); a.href=URL.createObjectURL(b); a.download=name;")
open(P, 'w', encoding='utf-8').write(s)
print('v211 applied')
