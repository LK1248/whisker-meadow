"""v348 (part 2): petting lesson cards a bit smaller and Mochi bigger in the frame."""
import pathlib
p=pathlib.Path(__file__).resolve().parent.parent/'whisker-meadow.html'
s=p.read_text(encoding='utf-8')
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
rep("width:min(300px,46vw)","width:min(250px,40vw)")
rep("min(300px,46vw)*.75","min(250px,40vw)*.75")
rep("min(230px,27vw)","min(200px,24vw)",2)
rep("min(300px,23vw)","min(250px,20vw)",2)
# Mochi larger: closer camera, and she may fill more of the free space
rep("3.5*A.z","3.0*A.z")
rep("/0.95,1,1.9","/1.08,1,1.9")
p.write_text(s,encoding='utf-8'); print('patched v348b')
