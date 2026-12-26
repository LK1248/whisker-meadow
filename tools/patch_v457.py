"""v457: belly rub notes a little louder (about +3.5 dB)."""
import pathlib
p = pathlib.Path(__file__).resolve().parents[1] / 'whisker-meadow.html'
s = p.read_bytes().decode('utf-8')
old = "this.note(f,t,0.1,0.45,'sine'); this.note(f*2,t,0.02,0.3,'sine'); },"
assert s.count(old) == 1
p.write_bytes(s.replace(old, "this.note(f,t,0.15,0.45,'sine'); this.note(f*2,t,0.03,0.3,'sine'); },").encode('utf-8'))
