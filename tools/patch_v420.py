# v420: the kitten mew is 11 dB louder (it was ~14 dB below the grown cats' meows, now ~3 dB below)
import io, re
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()
i = s.index('  mew(p,loud,u,t0){'); a = 'loud=0.4+hot/(1+hot*0.9);'
j = s.index(a, i); assert j - i < 700
s = s[:j] + a + ' loud*=3.55; /* level with the recorded meows, a touch softer */' + s[j + len(a):]
io.open(P, 'w', encoding='utf-8').write(s)
