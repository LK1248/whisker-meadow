# v461: the family stands either side of the car door, so cats going home get in; a goodbye always ends; leaving cats are saved as adopted
p='whisker-meadow.html'; s=open(p,encoding='utf-8',newline='').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
rep("r=[new V3(D+ox,0,-h-2.9+ox*0.5),new V3(D+ox,0,-h-8.3)]; if(G)r.push(new V3(D+ox,0,-h-9.3)); return r; }",
    "sx=n<2?-0.85:n===2?(i?0.85:-0.85):[-0.85,0.85,-1.4,1.4][i]??ox, r=[new V3(D+ox,0,-h-2.9+ox*0.5),new V3(D+sx,0,-h-7.2),new V3(D+sx,0,-h-8.3)]; if(G)r.push(new V3(D+sx,0,-h-9.3)); return r; } /* they stop on either side of the car door: the cats get in between them */\nfunction ")
s=s.replace("/* they stop on either side of the car door: the cats get in between them */\nfunction ","/* they stop on either side of the car door: the cats get in between them */")
rep("walkTo(fr,0.55,-LV().half+0.85,'bye',1.2);","walkTo(fr,famGx(f)+0.55,-LV().half+0.85,'bye',1.2);")
rep("new V3(D+o,0,-h-2.9-o*0.3),new V3(D+o,0,G?-h-9.2:-h-8.2)]","new V3(D+o*0.5,0,-h-2.9-o*0.3),new V3(D,0,G?-h-9.2:-h-8.2)]")
rep("moveToward(c,dt,c.pathSpeed||1,0.2)){ c.path.shift();","moveToward(c,dt,c.pathSpeed||1,c.pathEnd==='out'&&c.path.length===1?0.45:0.2)){ c.path.shift();")
rep("      if(f.walking&&!f.cats.some(k=>W.cats.includes(k))&&f.members.every(arrived))removeFamily(); }",
    "      if(f.catsGo){ f.goT=(f.goT||0)+dt; if(f.goT>28)for(const k of f.cats)if(W.cats.includes(k)){ rec('family','late to the car '+k.name+' '+k.g.position.x.toFixed(1)+','+(k.g.position.z+h).toFixed(1)); k.path=null; k.pathEnd=null; finishAdoption(k); } } /* whatever holds a cat up, the goodbye ends */\n"
    "      if(f.walking&&!f.cats.some(k=>W.cats.includes(k))&&(f.members.every(arrived)||f.byeT>45))removeFamily(); }")
# one place that says what an adopted cat's home looks like, also used when saving in the middle of a goodbye
rep("""  const pc=c.card; W.homes.push({name:c.name,coat:coatName(c.coat),img:c.img||null,fam:f?f.name:'',line:pc?pc.line:pick(LINES)(c.name),scene:pc&&pc.scene,thanks:pc&&pc.thanks,who:pc&&pc.who,noCard:!!(pc&&pc.noCard)||!!c.cardDup,shown:false,pat:c.love0<15?1:0,pair:c.pairPend?1:0});""",
    "  W.homes.push(homeOf(c,f));")
rep("function finishAdoption(c){","function homeOf(c,f){ const pc=c.card; return {name:c.name,coat:coatName(c.coat),img:c.img||null,fam:f?f.name:'',line:pc?pc.line:pick(LINES)(c.name),scene:pc&&pc.scene,thanks:pc&&pc.thanks,who:pc&&pc.who,noCard:!!(pc&&pc.noCard)||!!c.cardDup,shown:false,pat:c.love0<15?1:0,pair:c.pairPend?1:0}; }\nfunction finishAdoption(c){")
rep("    homes:W.homes,cats:W.cats.filter(c=>!c.leaving)","    homes:W.homes.concat(W.cats.filter(c=>c.leaving).map(c=>homeOf(c,W.family))) /* on its way to the car: already adopted */,cats:W.cats.filter(c=>!c.leaving)")
open(p,'w',encoding='utf-8',newline='').write(s)
