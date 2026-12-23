# v419: grown cats meow with real recordings (public domain, BigSoundBank #1889 #1890 #1901): the 5 meows from the meow
# test, first 90 ms skipped, stored as short 4-bit ADPCM clips. Kittens keep the soft mew.
# Input: tools/sim/out/meowclips.json (16-bit clips cut by the meow test page); the made-up meow stays as a fallback.
import io, json, base64, struct, math
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new, n=1):
    global s
    c = s.count(old)
    assert c == n, (c, old[:80])
    s = s.replace(old, new)


STEP = [min(32767, int(v)) for v in (7,8,9,10,11,12,13,14,16,17,19,21,23,25,28,31,34,37,41,45,50,55,60,66,73,80,88,97,107,118,130,143,157,173,190,209,230,253,279,307,337,371,408,449,494,544,598,658,724,796,876,963,1060,1166,1282,1411,1552,1707,1878,2066,2272,2499,2749,3024,3327,3660,4026,4428,4871,5358,5894,6484,7132,7845,8630,9493,10442,11487,12635,13899,15289,16818,18500,20350,22385,24623,27086,29794,32767)]
IDX = [-1, -1, -1, -1, 2, 4, 6, 8]


def enc(x):
    pred = ix = 0; nib = []; err = sig = 0
    for v in x:
        st = STEP[ix]; d = v - pred; c = 8 if d < 0 else 0; d = abs(d); q = st >> 3
        for bit, sh in ((4, 0), (2, 1), (1, 2)):
            if d >= st >> sh: c |= bit; d -= st >> sh; q += st >> sh
        pred = max(-32768, min(32767, pred + (-q if c & 8 else q))); ix = max(0, min(88, ix + IDX[c & 7])); nib.append(c)
        err += (v - pred) ** 2; sig += v * v
    if len(nib) & 1: nib.append(0)
    return bytes(nib[i] | nib[i + 1] << 4 for i in range(0, len(nib), 2)), 10 * math.log10(sig / max(1, err))


out = []
for c in json.load(open('tools/sim/out/meowclips.json'))['clips']:
    b = base64.b64decode(c['pcm']); x = struct.unpack('<%dh' % (len(b) // 2), b); e, snr = enc(x)
    k = min(4, 0.026 * 1.6 / c['rms']) * c['peak'] * 32768 / 32000
    out.append('[%.4f,"%s"]' % (k, base64.b64encode(e).decode())); print(c['key'], '%.2fs' % (len(x) / 32000), len(e), 'bytes, SNR %.1f dB' % snr)

JS = """/* real cat meows: 5 short clips (public domain, BigSoundBank #1889 #1890 #1901), 32 kHz 4-bit ADPCM, [level, data] */
const MEOWS=[%s];
const RealMeow={b:null,last:-1,
  load(ac){ if(this.b)return; try{ const ST=[%s], IX=[-1,-1,-1,-1,2,4,6,8];
    this.b=MEOWS.map(([k,d])=>{ const s=atob(d), n=s.length*2, buf=ac.createBuffer(1,n,32000), o=buf.getChannelData(0); let p=0, ix=0;
      for(let i=0;i<n;i++){ const c=(s.charCodeAt(i>>1)>>((i&1)*4))&15, st=ST[ix]; let q=st>>3; if(c&4)q+=st; if(c&2)q+=st>>1; if(c&1)q+=st>>2; p=Math.max(-32768,Math.min(32767,p+(c&8?-q:q))); ix=Math.max(0,Math.min(88,ix+IX[c&7])); o[i]=p/32768; }
      return {k,buf}; }); }catch(e){ console.warn(e); this.b=[]; } },
  play(S,p,loud,u,t0){ const B=this.b; if(!B||!B.length)return false; let i=Math.floor(Math.random()*B.length); if(i===this.last)i=(i+1)%%B.length; this.last=i; /* never the same one twice in a row */
    const ac=S.ac, m=B[i], t=ac.currentTime+(t0||0)+0.01, hot=Math.max(0,loud-0.4); if(hot>0)loud=0.4+hot/(1+hot*0.9);
    const rate=Math.pow(Math.max(0.75,Math.min(1.35,p)),0.8), use=Math.min(m.buf.duration,(u>0.05?0.75:1.05)*rate), dur=use/rate, v=m.k*loud, src=ac.createBufferSource(), g=ac.createGain();
    src.buffer=m.buf; src.playbackRate.value=rate; g.gain.setValueAtTime(0,t); g.gain.linearRampToValueAtTime(v,t+0.025); g.gain.setValueAtTime(v,t+Math.max(0.05,dur-0.14)); g.gain.linearRampToValueAtTime(0,t+dur);
    src.connect(g); g.connect(S.sfx); src.start(t,0,use); src.stop(t+dur+0.03); return true; }};
""" % (',\n'.join(out), ','.join(map(str, STEP)))
rep("const Snd={", JS + "const Snd={")
rep("this.ac=new AC(); const ac=this.ac;", "this.ac=new AC(); const ac=this.ac; setTimeout(()=>RealMeow.load(ac),0);")
rep("if(kit)return this.mew(p,loud,u,t0); const ac=this.ac,", "if(kit)return this.mew(p,loud,u,t0); if(RealMeow.play(this,p,loud,u,t0))return; const ac=this.ac,")
rep("window.__wm={startBrushTut,", "window.__wm={RealMeow,startBrushTut,")
io.open(P, 'w', encoding='utf-8').write(s)
print('ok', len(JS) // 1024, 'KB added')
