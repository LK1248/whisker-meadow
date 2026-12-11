# v341: landscape phones - the cat's stats card moves beside the cat when there's no room above it, instead of sliding down over it
import io
p='whisker-meadow.html'; s=io.open(p,encoding='utf8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
rep("const x=clamp(s.x-w/2,8,innerWidth-w-8), y=clamp(s.y-hh,60,innerHeight-hh-90);\n  tag.el.style.transform",
"let x=clamp(s.x-w/2,8,innerWidth-w-8), y=clamp(s.y-hh,60,innerHeight-hh-90);\n  if(s.y-hh<(tag.side===c?80:60)){ const b=catScrBox(c); if(tag.side===c||(y<b[3]&&y+hh>b[1]&&x<b[2]&&x+w>b[0])){ tag.side=c; /* no room above the cat: float beside it */\n    const R=innerWidth-8-b[2]-10, L=b[0]-10-8; x=R>=w||R>=L?clamp(b[2]+10,8,innerWidth-w-8):clamp(b[0]-10-w,8,innerWidth-w-8); y=clamp((b[1]+b[3])/2-hh/2,60,innerHeight-hh-90); } }\n  else if(tag.side===c)tag.side=null;\n  tag.el.style.transform")
rep("function updateTag(dt){","function catScrBox(c){ const p=c.g.position, k=c.g.scale.x, v=new THREE.Vector3(); let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;\n  for(const dx of [-0.65,0.65])for(const dz of [-0.65,0.65])for(const dy of [0,1.3]){ const s=toScreen(v.set(p.x+dx*k,p.y+dy*k,p.z+dz*k)); x0=Math.min(x0,s.x); x1=Math.max(x1,s.x); y0=Math.min(y0,s.y); y1=Math.max(y1,s.y); } return [x0,y0,x1,y1]; }\nfunction updateTag(dt){")
rep("__wm={demoOk,","__wm={startBrushTut,catScrBox,demoOk,")
io.open(p,'w',encoding='utf8').write(s); print('ok')
s=io.open(p,encoding='utf8').read()
# shared: a bubble that wants to sit above the cat floats beside it when the screen is too short for that
rep("function catScrBox(c){","function besideCat(c,o,x,y,w,hh,topY){ if(topY-hh>=(o.side===c?80:60)){ if(o.side===c)o.side=null; return [x,y]; }\n  const b=catScrBox(c); if(o.side!==c&&!(y<b[3]&&y+hh>b[1]&&x<b[2]&&x+w>b[0]))return [x,y]; o.side=c;\n  const R=innerWidth-8-b[2]-10, L=b[0]-10-8; return [R>=w||R>=L?clamp(b[2]+10,8,innerWidth-w-8):clamp(b[0]-10-w,8,innerWidth-w-8), clamp((b[1]+b[3])/2-hh/2,60,innerHeight-hh-90)]; }\nfunction catScrBox(c){")
rep("""  if(s.y-hh<(tag.side===c?80:60)){ const b=catScrBox(c); if(tag.side===c||(y<b[3]&&y+hh>b[1]&&x<b[2]&&x+w>b[0])){ tag.side=c; /* no room above the cat: float beside it */
    const R=innerWidth-8-b[2]-10, L=b[0]-10-8; x=R>=w||R>=L?clamp(b[2]+10,8,innerWidth-w-8):clamp(b[0]-10-w,8,innerWidth-w-8); y=clamp((b[1]+b[3])/2-hh/2,60,innerHeight-hh-90); } }
  else if(tag.side===c)tag.side=null;
""","  [x,y]=besideCat(c,tag,x,y,w,hh,s.y); /* no room above the cat: float beside it */\n")
rep("if(!(T.fix&&T.tr))T.tr=`translate(${clamp(top.x-w/2,8,innerWidth-w-8)}px,${clamp(top.y-hh,60,innerHeight-hh-90)}px)`;",
"if(!(T.fix&&T.tr)){ const [tx,ty]=besideCat(c,T,clamp(top.x-w/2,8,innerWidth-w-8),clamp(top.y-hh,60,innerHeight-hh-90),w,hh,top.y); T.tr=`translate(${tx}px,${ty}px)`; }")
io.open(p,'w',encoding='utf8').write(s); print('ok2')
