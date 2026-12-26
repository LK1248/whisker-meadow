"""v458c: a cat that has walked to its take-off spot isn't turned down over a few centimetres; take-off spots further from the cats already up."""
import pathlib
p = pathlib.Path(__file__).resolve().parents[1] / 'whisker-meadow.html'
s = p.read_bytes().decode('utf-8')
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)
rep("function perchCatClear(it,a,b){", "function perchCatClear(it,a,b,ease=0){")
rep("<PERCH_NEAR&&Math.abs(y-S.y)", "<PERCH_NEAR-ease&&Math.abs(y-S.y)")
rep("function leapClear(it,a,b){ if(!perchCatClear(it,a,b))", "function leapClear(it,a,b,ease=0){ if(!perchCatClear(it,a,b,ease))")
rep("&&leapClear(it,{x:p.x,y:0,z:p.z},Q); }", "&&leapClear(it,{x:p.x,y:0,z:p.z},Q,0.15); }")
rep("m+Math.max(0,1.3-Math.hypot(S.x-x,S.z-z))*3;", "m+Math.max(0,1.5-Math.hypot(S.x-x,S.z-z))*8;")
p.write_bytes(s.encode('utf-8'))
