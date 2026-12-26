"""v458e: a new rain roof keeps its posts off a sleeping cat's head too."""
import pathlib
p = pathlib.Path(__file__).resolve().parents[1] / 'whisker-meadow.html'
s = p.read_bytes().decode('utf-8')
old = "c.g.position.z-z-b)<0.75))"
assert s.count(old) == 1
p.write_bytes(s.replace(old, "c.g.position.z-z-b)<0.98))").encode('utf-8'))
