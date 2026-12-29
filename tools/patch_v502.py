"""v502: two personalities, cuddly and playful, easy to tell apart by what the cats do"""
P='whisker-meadow.html'; s=open(P,encoding='utf-8',newline='').read(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
import re
rep("const TRAITS=['shy','playful','cuddly','calm','curious'];","""const TRAITS=['cuddly','playful'], TRAIT_WAS={shy:'cuddly',calm:'cuddly',curious:'playful'}; /* the older types join the nearest one */
function newTrait(){ const L=W.cats.filter(c=>!c.leaving), d=L.filter(c=>c.trait==='playful').length*2-L.length; return Math.random()<(d>=2?0.25:d<=-2?0.75:0.5)?'playful':'cuddly'; } /* leans to the scarcer type, so there's usually one of each */""")
rep("trait:o.trait||pick(TRAITS),","trait:TRAIT_WAS[o.trait]||o.trait||newTrait(),")
rep("  const slow=c.trait==='shy'?1.15:1;\n","  const slow=1;\n")
rep("*(c.trait==='shy'?0.85:1)*kt(c))","*kt(c))")
rep("c.trait==='calm'?0.6:0.35","c.trait==='cuddly'?0.45:0.35")
rep("*loveF*(c.trait==='shy'?0.87:1)","*loveF")
rep("if(c.trait==='shy')m*=0.8; else if(c.trait==='playful')","if(c.trait==='playful')")
rep("(0.3+0.7*c.s.aff/100)*(c.trait==='shy'?0.85:1)*k","(0.3+0.7*c.s.aff/100)*k")
rep("{shy:['sleep','sit'],calm:['loaf','sit'],playful:['jump','run'],curious:['run','jump'],cuddly:['belly','belly']}[c.trait][k]","{playful:['jump','run'],cuddly:['belly','loaf']}[c.trait][k]")
i=s.index("const TRAIT_SVG={shy:"); j=s.index("  playful:",i); s=s[:i]+"const TRAIT_SVG={\n"+s[j:]
i=s.index(",\n  calm:'<path d=\"M15 3a9"); j=s.index("};",i); s=s[:i]+s[j:]
# what they like to do
rep("  const r=Math.random();\n  if(W.time>20&&","""  if(c.trait==='cuddly'&&!lessonCat(c)&&!tutQuiet()&&s.aff>35&&c.age>0.3&&(W.night||0)<0.5&&W.time>(c.nearCD??(c.nearCD=W.time+rand(10,60)))&&Math.random()<0.8){ c.nearCD=W.time+rand(35,75); /* cuddly cats like company: over to a helper, or to where the player is petting, and they lie down there */
    const T=[...helpers.filter(h=>h.g.visible&&dist2(h.g.position,p)<9).map(h=>h.g.position),...(W.tool==='hand'&&dist2(cam.target,p)<10?[cam.target]:[])], q=T.length&&pick(T); if(q&&W.cats.filter(o=>o!==c&&(o.after==='snug'&&dist2(o.target,q)<2.4||['flop','sit'].includes(o.state)&&dist2(o.g.position,q)<2.4)).length<3)for(let i=0;i<10;i++){ const a=rand(0,6.283), d=rand(1.1,2), x=q.x+Math.sin(a)*d, z=q.z+Math.cos(a)*d; if(openGrass(x,z)){ goTo(c,x,z,'snug',{x,z}); return; } } }
  const r=Math.random(), PL=c.trait==='playful';
  if(W.time>20&&""")
rep("(W.night||0)<0.5&&Math.random()<0.11){ setState(c,'sleep'","(W.night||0)<0.5&&Math.random()<(PL?0.07:0.14)){ setState(c,'sleep'")
rep("if(r<0.24&&s.fun<95&&","if(r<(PL?0.36:0.13)&&s.fun<95&&")
rep("Math.random()<(c.age<1?0.25:0.12)&&s.fun<95","Math.random()<(c.age<1?0.25:0.12)*(PL?1.5:0.6)&&s.fun<95")
rep("if(r<0.3&&s.fun<92){ const bd","if((PL?Math.random()<0.16:r<0.19)&&s.fun<92){ const bd")
rep("  if(r<0.43&&s.aff>35&&s.fun>30","  if((PL?r<0.4:Math.random()<0.24)&&s.aff>35&&s.fun>30")
rep("else if(r<0.6&&c.s.aff>35&&c.age>0.3)setState(c,'flop',rand(7,12))","else if(r<(c.trait==='cuddly'?0.68:0.45)&&c.s.aff>35&&c.age>0.3)setState(c,'flop',rand(7,12))")
rep("&&!(by&&c.ballCD>W.time)&&","&&!(by&&(c.ballCD>W.time||c.trait!=='playful'&&Math.random()<0.75))&&") # a friend's knock mostly brings the playful ones; a tap from the player brings anyone
rep("c.ballCD=W.time+rand(18,35)","c.ballCD=W.time+(c.trait==='playful'?rand(12,25):rand(50,90))")
rep("c.bcT=rand(7,12)","c.bcT=c.trait==='playful'?rand(8,14):rand(5,8)")
rep("Math.random()<0.08){ const hp=helpers.find","Math.random()<(c.trait==='cuddly'?0.12:0.05)){ const hp=helpers.find")
rep("['explore','pond','play','scratch','nip'].includes(c.after)","['explore','snug','pond','play','scratch','nip'].includes(c.after)")
rep("  if(a==='lick'){ if(it&&lickStart","  if(a==='snug'){ if(Math.random()<0.7)setState(c,'flop',rand(10,17)); else { setState(c,'idle',rand(9,14)); c.sit=true; } return; }\n  if(a==='lick'){ if(it&&lickStart")
rep("rand(3,6):rand(0.6,1.5)); setState(c,'idle',rand(1,2)","rand(3,6):rand(0.6,1.5))*(c.trait==='playful'?0.5:1); setState(c,'idle',rand(1,2)*(c.trait==='playful'?0.6:1)")
# help text
A="(a calm cat, a playful cat...)"; assert s.count(A)==2; s=s.replace(A,"(a cuddly cat, a playful cat...)")
for a,b in [("(חתול רגוע, ","(חתול מתכרבל, "),("(un chat calme, ","(un chat câlin, "),("(спокойного кота, ","(ласкового кота, "),("(un gatto tranquillo, ","(un gatto coccolone, "),("(차분한 고양이, ","(애교 많은 고양이, "),("（おっとりした猫、","（あまえんぼうな猫、")]: rep(a,b)
for k in ["shy","calm","curious","a shy cat","a calm cat","a curious cat"]:
    s,n=re.subn('"'+k+r'": \[[^\]]*\],? ?','',s); assert n==1,(k,n)
rep("window.__wm={","window.__wm={newTrait,TRAITS,")
if crlf: s=s.replace('\n','\r\n')
open(P,'w',encoding='utf-8',newline='').write(s)
