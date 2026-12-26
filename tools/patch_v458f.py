"""v458f: big cats barely hop under a rain roof or a perch."""
import pathlib
p = pathlib.Path(__file__).resolve().parents[1] / 'whisker-meadow.html'
s = p.read_bytes().decode('utf-8')
old = "z:c.g.position.z+Math.cos(c.heading)*q}))))h=0.12;"
assert s.count(old) == 1
p.write_bytes(s.replace(old, old[:-7] + "h=c.g.scale.x>1?0.03:0.12;").encode('utf-8'))
