# v482: every cat throws a shadow (the sun stood too close for the far corner), and rain falls at a similar pace near and far
p='whisker-meadow.html'; s=open(p,encoding='utf-8',newline='').read()
crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
i=s.index("function shadowFollow(){"); j=s.index("/* quality governor: slow frames"); s=s[:i]+"""function shadowFollow(){ /* the shadow area fits the meadow, or what's on screen when close, for wherever the sun is now: nothing in it is ever behind the sun or past an edge */
  const B=bnd(), tx=cam.target.x, tz=cam.target.z, L=SUN_OFF.length(), ux=SUN_OFF.x/L, uy=SUN_OFF.y/L, uz=SUN_OFF.z/L, hl=Math.hypot(ux,uz)||1e-6, c=Math.abs(uz)/hl, s=Math.abs(ux)/hl, up=v=>Math.ceil(v/2)*2;
  const hx=(B.x1-B.x0)/2+3, hz=(B.z1-B.z0)/2+3, near=Math.ceil((cam.dist*2.5+10)/4)*4; let w=up(hx*c+hz*s), v=up((hx*s+hz*c)*uy+5*hl), r=up((hx*s+hz*c)*hl+8), x=(B.x0+B.x1)/2, z=(B.z0+B.z1)/2;
  if(near<w||tx<B.x0||tx>B.x1||tz<B.z0||tz>B.z1){ if(near<w)w=near; v=Math.min(near,Math.max(v,w)); r=up(w*1.2+8); x=Math.round(tx/2)*2; z=Math.round(tz/2)*2; } /* re-centre in 2 m steps so edges don't shimmer */
  const key=w+','+v+','+r; if(key!==SH_H){ SH_H=key; const q=sun.shadow.camera; q.left=-w; q.right=w; q.top=v; q.bottom=-v; q.near=1; q.far=2*r+4; q.updateProjectionMatrix(); sun.shadow.bias=-0.055/(2*r+3); }
  SH_C.set(x,0,z); sun.target.position.copy(SH_C); sun.position.set(x+ux*(r+2),uy*(r+2),z+uz*(r+2)); }
"""+s[j:]
rep("function setShadowBounds(hh){ const h=hh||ext()+6, sc=sun.shadow.camera; SH_H=h; sc.left=-h; sc.right=h; sc.top=h; sc.bottom=-h; sc.near=1; sc.far=70; sc.updateProjectionMatrix(); }\n","")
rep(" setShadowBounds();","")
# rain: the pace and the length of the streaks change only a little with the zoom
rep("D=Math.max(cam.dist,RAIN_NEAR), tx=","D=20*Math.pow(Math.max(cam.dist,RAIN_NEAR)/20,0.3), tx=")
# cat card: a big Find button beside the facts, the same as tapping the cat out in the meadow
rep("</span></p></div></div>\n    ${pal?","</span></p><button class=\"cFind\" id=\"cFind\"${canFind(c)?'':' disabled'}>${FIND_SVG}<span>Find</span></button></div></div>\n    ${pal?")
rep("function openCat(c){","const FIND_SVG='<svg viewBox=\"0 0 24 24\"><path d=\"M15.4 15.4l5.6 5.6\" stroke=\"#fff\" stroke-width=\"3.4\" stroke-linecap=\"round\"/><circle cx=\"10\" cy=\"10\" r=\"7.4\" fill=\"#fff\"/><g fill=\"#ff7aa2\"><ellipse cx=\"10\" cy=\"12.1\" rx=\"2.7\" ry=\"2.2\"/><circle cx=\"6.6\" cy=\"9.3\" r=\"1.25\"/><circle cx=\"8.8\" cy=\"7.2\" r=\"1.25\"/><circle cx=\"11.2\" cy=\"7.2\" r=\"1.25\"/><circle cx=\"13.4\" cy=\"9.3\" r=\"1.25\"/></g></svg>';\nfunction canFind(c){ return W.cats.includes(c)&&c.away<=0&&!c.leaving&&!c.carried&&c.state!=='hiding'&&!(W.runaway&&W.runaway.c===c); } /* at the fair, on its way home or run away: nowhere to go */\nfunction openCat(c){")
rep("  if(pal)$('#cPal').onclick=","  $('#cFind').onclick=()=>{ if(!canFind(c)){ $('#cFind').disabled=true; return; } closeModal(); tag.t=0; focusClose(c); cam.close.off={x:0,z:0}; /* right in the middle */ rec('card','find '+c.name); };\n  if(pal)$('#cPal').onclick=")
rep(".cWho p span::first-letter{text-transform:uppercase}",".cWho p span::first-letter{text-transform:uppercase}.cWho{display:grid;grid-template-columns:1fr auto;column-gap:12px;align-items:center}.cWho h3{grid-column:1/-1}.cWho p{grid-column:1}.cFind{grid-column:2;grid-row:2/span 3;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;min-width:92px;min-height:92px;padding:8px 12px;border:0;border-radius:22px;background:#ff7aa2;color:#fff;font:600 19px var(--display);cursor:pointer;box-shadow:0 4px 0 #d9567f}.cFind svg{width:44px;height:44px}.cFind:active{transform:translateY(3px);box-shadow:0 1px 0 #d9567f}.cFind:disabled{background:#d8cdc4;box-shadow:none;cursor:default}@media(max-width:520px){.ccard .cTop{gap:10px}html:not(.rtl) #modal:has(.ccard) .x{margin-bottom:-34px}.cWho h3{padding-right:38px}.rtl .cWho h3{padding-right:0;text-align:right}.cWho p:last-of-type span{white-space:nowrap}.ccard .cTop img{width:38%}.cWho{column-gap:8px}.cWho p{font-size:15px;gap:6px;line-height:1.15}.cFind{min-width:70px;min-height:84px;padding:8px 6px;border-radius:18px;font-size:16px}.cFind svg{width:36px;height:36px}}@media(max-width:374px){.ccard .cTop img{width:28%}.cWho{grid-template-columns:minmax(0,1fr) auto}.cWho h3{font-size:21px!important}.cWho p{font-size:14px;gap:5px}.cWho p svg{width:20px!important;height:20px!important}.cFind{min-width:62px}}")
rep('const I18N={','const I18N={"Find": ["\u05dc\u05de\u05e6\u05d5\u05d0", "Trouver", "\u041d\u0430\u0439\u0442\u0438", "Trova", "\ucc3e\uae30", "\u3055\u304c\u3059"], ')
rep("if((h.earn||h.see)&&!camUser()&&(","if((h.earn||h.see)&&!camUser()&&!cam.close/* never pull away from a cat the player chose */&&(")
rep("window.__wm={","window.__wm={shadowFollow,rainFall,SUN_OFF,canFind,")
if crlf: s=s.replace('\n','\r\n')
open(p,'w',encoding='utf-8',newline='').write(s); print('ok 482')
