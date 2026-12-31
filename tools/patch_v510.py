import re
P='whisker-meadow.html'; s=open(P,encoding='utf-8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# v510: strays keep coming in a meadow that's more than half full (families used to keep resetting the calm time strays waited for)
rep("  strayT-=dt; if(strayT<=0){ const act=active();","  if(!adayNo&&!strayDue&&!W.dropoff&&W.homes.length>2&&W.cats.length<LV().cap&&W.time-Math.max(strayLast,strayFrom??(strayFrom=W.time))>60+240*Math.max(0,occ()-0.5)&&(l=>l.reduce((a,c)=>a+c.s.health,0)>=50*l.length)(active())){ strayDue=true; strayT=Math.min(strayT,1); rec('stray','been a while '+W.cats.length+'/'+LV().cap); } /* the fuller the meadow the longer the wait, 1 to 3 minutes, but it always ends */\n  strayT-=dt; if(strayT<=0){ const act=active();")
rep("let strayDue=false, strayLast=-1e9;","let strayDue=false, strayLast=-1e9, strayFrom=null;")
if crlf: s=s.replace('\n','\r\n')
open(P,'w',encoding='utf-8',newline='').write(s)
