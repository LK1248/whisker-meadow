"""v355: Music and Vibration switches move from the Sanctuary window to How to play"""
p='whisker-meadow.html'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rows="<div class=\"hrow\"><span>Music</span><button id=\"sMus\">${Snd.musicOn?'On':'Off'}</button></div>${navigator.vibrate?`<div class=\"hrow\"><span>Vibration</span><button id=\"sVib\">${VIB.on?'On':'Off'}</button></div>`:''}"
rep("${body}<div class=\"help\" style=\"margin-top:14px\">"+rows+"</div>`);","${body}`);")
hand="""  $('#sMus').onclick=()=>{ Snd.toggleMusic(); $('#sMus').textContent=Snd.musicOn?'On':'Off'; $('#bMusic').classList.toggle('off',!Snd.musicOn); };
  if($('#sVib'))$('#sVib').onclick=()=>{ VIB.on=!VIB.on; try{ localStorage.setItem('wm_vib',VIB.on?'1':'0'); }catch(e){} $('#sVib').textContent=VIB.on?'On':'Off'; if(VIB.on&&navigator.vibrate)try{ navigator.vibrate([5,35,5,35,5]); }catch(e){} };
"""
rep(hand,"")
rep("<div class=\"help\">\n  <div class=\"hrow\"><span>Day &amp; night</span>","<div class=\"help\">\n  "+rows+"<div class=\"hrow\"><span>Day &amp; night</span>")
rep("  $('#hDay').onclick=()=>{",hand+"  $('#hDay').onclick=()=>{")
open(p,'w',encoding='utf-8').write(s); print('patched v355')
