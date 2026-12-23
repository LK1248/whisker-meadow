# v427: the scratching trunk's platform is higher than a cat is tall (tree tiers 1-3 and the gym), so heads no longer poke
#       through it; longer scratch pads; bigger trees keep cats clear of their low side perches
import io
P = 'whisker-meadow.html'
s = io.open(P, encoding='utf-8').read()


def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)


rep("const lv=T===1?[[0,1.1,0,0.45]]:T===2?[[0.36,0.75,0,0.34],[0,1.4,0,0.42]]:[[-0.4,0.62,0,0.34],[0.4,1.12,0,0.34],[0,1.68,0,0.42]];",
    "const lv=T===1?[[0,1.5,0,0.45]]:T===2?[[0.36,0.75,0,0.34],[0,1.6,0,0.42]]:[[-0.4,0.62,0,0.34],[0.4,1.12,0,0.34],[0,1.85,0,0.42]]; /* the top one clears a standing cat */")
rep("scrPad(g,0,0.19,lv[0][1]-0.25)", "scrPad(g,0,0.19,0.95)")
rep("{p:[0.3,1.44,0.25],s:[0.006,0.42,0.006],cast:false})); it.toy=mesh(G.sph,0xffd84d,{p:[0.3,1.22,0.25]", "{p:[0.3,1.61,0.25],s:[0.006,0.42,0.006],cast:false})); it.toy=mesh(G.sph,0xffd84d,{p:[0.3,1.39,0.25]")
rep("[0,1.38,0],[0.7,0.85,0],[0.7,1.95,0]];", "[0,1.38,0],[0.7,1.16,0],[0.7,1.95,0]];")
rep("x>0?0.66:0.44", "x>0?0.8:0.44")
rep("it.kind==='gym'?0.85*GYM_K:[1.1,1.1,1.4,1.68][it.tier||1]", "it.kind==='gym'?1.16*GYM_K:[1.5,1.5,1.6,1.85][it.tier||1]")
rep("low=clamp((1.55-room)/0.45,0,1)", "low=clamp((1.75-room)/0.4,0,1)")
rep("tree:T>=2?0.55:0.42,", "tree:T>=2?0.66:0.42,")
io.open(P, 'w', encoding='utf-8').write(s)
print('ok')
