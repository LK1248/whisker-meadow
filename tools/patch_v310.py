"""v310: the 'pick the pet tool' step before the first cat show now says why: hand -> fair ribbon, instead of just a hand."""
import sys
P = 'whisker-meadow.html'
s = open(P, encoding='utf-8').read()
old = "el:'[data-tool=hand]',g:'tap',label:()=>toolIco('hand'),done:()=>W.tool==='hand',redo:true}"
if s.count(old) != 1: sys.exit('no match')
s = s.replace(old, "el:'[data-tool=hand]',g:'tap',label:()=>toolIco('hand')+'<svg viewBox=\"0 0 24 24\" width=\"22\" height=\"22\" style=\"vertical-align:middle;margin:0 2px\"><path d=\"M3 12h15m-6-6l6 6-6 6\" fill=\"none\" stroke=\"#b9a89a\" stroke-width=\"3\" stroke-linecap=\"round\" stroke-linejoin=\"round\"/></svg>'+fairBadge(0,30),done:()=>W.tool==='hand',redo:true} /* hand -> ribbon: the pet tool is how you show a cat */")
open(P, 'w', encoding='utf-8').write(s)
print('v310 applied')
