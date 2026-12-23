import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n):
    global s
    assert s.count(o)==1,(s.count(o),o[:80]); s=s.replace(o,n)
rep("function arriveStray(){","""const RARE_AT=5, RARE_P=0.17; /* the first rare breed comes with this stray; later ones by chance */
function rareSeen(){ return !!(W.stat.breedSeen||[]).length; }
function rareOwed(){ return !!W.stat.rareOwed||(!rareSeen()&&strayCount()>=RARE_AT); } /* kept in the save */
function arriveStray(){""")
rep("if(room>=3&&(occ()<0.4||Math.random()<0.25)){ const mama","if(!rareOwed()&&room>=3&&(occ()<0.4||Math.random()<0.25)){ const mama")
rep("else if(W.exoticNext||(W.level>=3&&Math.random()<0.12)){ W.exoticNext=false;","else if(rareOwed()||((W.level>=3||rareSeen())&&Math.random()<RARE_P)){ W.stat.rareOwed=false;")
rep("if(W.level>=3){ W.exoticNext=true;","if(W.level>=3){ W.stat.rareOwed=true;")
rep("window.__wm={postcard,","window.__wm={saveGame,loadGame,SAVE,rareOwed,arriveStray,postcard,") if "loadGame," not in s[s.index("window.__wm={"):] else None
io.open(P,'w',encoding='utf-8').write(s); print('ok')
