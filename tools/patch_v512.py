import re
P='whisker-meadow.html'; s=open(P,encoding='utf-8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# v512: on every Adoption Day (not only the grand one) the next family starts while the last one's cats are still on their way to the car
rep("if(W.family===f&&f.catsGo&&W.fam2&&grandDay()){","if(W.family===f&&f.catsGo&&(W.fam2||byeEarly(f))&&W.stat.aday){ if(!W.fam2)visitT=1;")
rep("function byeTick(f,dt){","""function freeGate(){ if(!W.byes.length)return undefined; if(!W.stat.aday||!gate2())return null; return [0,GATE2_X].find(G=>!W.byes.some(b=>famGx(b)===G))??null; } /* a goodbye at one gate leaves the other one free; null: wait */
function byeEarly(f){ return gate2()&&adayOpen()&&!W.byes.some(b=>famGx(b)!==famGx(f))&&W.cats.length-f.cats.filter(k=>W.cats.includes(k)).length>adayFloor()&&W.cats.some(readyHome); }
function byeTick(f,dt){""")
rep("if(visitT<=0&&!W.byes.length&&!famHold()&&(W.homes.length||(rdy&&!firstFamHold())))spawnFamily(); }","if(visitT<=0&&freeGate()!==null&&!famHold()&&(W.homes.length||(rdy&&!firstFamHold())))spawnFamily(freeGate()); }")
if crlf: s=s.replace('\n','\r\n')
open(P,'w',encoding='utf-8',newline='').write(s)
