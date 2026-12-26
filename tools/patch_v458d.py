"""v458d: cats coming in walk past the end of the open door before turning towards it; lower leaps under an occupied platform."""
import pathlib
p = pathlib.Path(__file__).resolve().parents[1] / 'whisker-meadow.html'
s = p.read_bytes().decode('utf-8')
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)
rep("{ c.path.unshift(new V3(gx,0,-h+0.7)); break; } }", "{ c.path.unshift(new V3(gx,0,-h+0.7)); break; } if(away&&c.pathEnd==='home'&&p.z>-h-0.2&&p.z<-h+1.2&&Math.abs(p.x-gx)<0.6&&wp.x<gx-0.25&&wp.z>-h+0.65){ c.path.unshift(new V3(gx+0.12,0,-h+1.6)); break; } } /* past the end of the open door first */")
rep("h=0.16+(up>0?0.14:0.1); L.q=q;", "h=L.low&&up>0?0.05:0.16+(up>0?0.14:0.1); L.q=q;")
rep("y:pts[0].y,down:!!down}; }", "y:pts[0].y,down:!!down,low:!down&&it.occ.some((o,i)=>o&&o!==c&&spotW(it,i).y>T.y)}; } /* low: somebody is lying above */")
p.write_bytes(s.encode('utf-8'))
