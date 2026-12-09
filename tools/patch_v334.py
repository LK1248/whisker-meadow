# v334: Mochi is the house cat - for the first 5 minutes of play her home toggle is locked on "stays here"
import io
p='whisker-meadow.html'; s=io.open(p,encoding='utf8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:60],s.count(a)); s=s.replace(a,b)
rep("#tStay.on{background:#ffe3ec;color:var(--pinkd)}","#tStay.on{background:#ffe3ec;color:var(--pinkd)}\n#tStay.lock{opacity:.5}\n#tStay.nope{animation:hgShake .45s}")
rep("if(m){ m.forever=true; m.heading","if(m){ m.forever=true; m.house=true; m.heading")
rep("forever:c.forever,wins:","forever:c.forever,house:!!c.house,wins:")
rep("forever:!!s.forever,wins:","forever:!!s.forever,house:!!s.house||(c.name==='Mochi'&&c.origin==='founder'),wins:")
rep("function readyHome(c){","const HOUSE_LOCK=300; function homeLock(c){ return !!c.house&&W.time<HOUSE_LOCK; } // the house cat can't be put up for adoption in the first 5 minutes\nfunction readyHome(c){")
rep("st.innerHTML=c.forever?STAY_SVG:HOME_SVG; }","st.innerHTML=c.forever?STAY_SVG:HOME_SVG; } st.classList.toggle('lock',homeLock(c));")
rep("if(!c||fairForce())return; c.forever=!c.forever;","if(!c||fairForce())return; if(homeLock(c)){ c.forever=true; const b=$('#tStay'); b.classList.remove('nope'); void b.offsetWidth; b.classList.add('nope'); tag.t=Math.max(tag.t,3); return; } c.forever=!c.forever;")
rep(",readyHome,setTool,",",readyHome,homeLock,setTool,")
io.open(p,'w',encoding='utf8').write(s); print('ok')
