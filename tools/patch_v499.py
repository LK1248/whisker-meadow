"""v499: a small stamp beside the carving in the log"""
P='whisker-meadow.html'; s=open(P,encoding='utf-8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
rep("cv.width=cv.height=128; const x=cv.getContext('2d'); x.lineCap=x.lineJoin='round'; for(const [o,col]","cv.width=256; cv.height=128; const x=cv.getContext('2d'); x.lineCap=x.lineJoin='round'; for(const [o,col]")
rep("6 6-7 15')); }","6 6-7 15')); /* and a proud little maker's stamp */ x.fillStyle=col; x.textAlign='center'; x.save(); x.translate(190,62); x.rotate(-0.12); x.lineWidth=3.5; x.beginPath(); for(let i=0;i<=32;i++){ const a=i*Math.PI/16, r=i%2?1:0.87; x.lineTo(Math.cos(a)*56*r,Math.sin(a)*46*r); } x.stroke(); x.font='800 20px sans-serif'; x.fillText('100%',0,-9); x.font='900 34px sans-serif'; x.fillText('LOG',0,22); x.restore(); }")
rep("new THREE.PlaneGeometry(0.25,0.25)","new THREE.PlaneGeometry(0.5,0.25)")
rep("m.position.set(-0.93,0.03,-0.532)","m.position.set(-0.81,0.03,-0.532)")
if crlf: s=s.replace('\n','\r\n')
open(P,'w',encoding='utf-8',newline='').write(s)
