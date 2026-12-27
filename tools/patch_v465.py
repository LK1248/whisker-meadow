# v465: ignored locked hints step aside; number keys follow the tool row
p='whisker-meadow.html'; s=open(p,encoding='utf-8',newline='').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
a="    if(hintT>22&&h.id!=='calm'&&!shopForce()&&!fairForce()&&!wandForce()){"
rep(a,"    if(hintT>HINT_WAIT&&h.id!=='calm'&&$('#modal').hidden&&!S.cat&&P.mode==='none'){ PACE.res='slow'; hintRetry[h.id]=W.time+HINT_AWAY; hideHint('stepped aside'); return; } /* a locked lesson nobody follows lets families and strays in, and comes back later */\n"+a)
rep("const hintDone=new Set(), hintRetry={};","const HINT_WAIT=60, HINT_AWAY=240; const hintDone=new Set(), hintRetry={};")
rep("const k={'1':'hand','2':'brush','3':'laser'}[e.key];","const k=/^[1-9]$/.test(e.key)&&!e.repeat&&!e.ctrlKey&&!e.metaKey&&!e.altKey&&!/^(INPUT|TEXTAREA)$/.test(e.target.tagName||'')?([...document.querySelectorAll('.tool')].filter(b=>!b.hidden)[e.key-1]||{dataset:{}}).dataset.tool:null; /* the number is the place in the row */")
open(p,'w',encoding='utf-8',newline='').write(s)
