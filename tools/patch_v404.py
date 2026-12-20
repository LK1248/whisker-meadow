# v404: no more "Waffles 50": a much bigger name list, names of cats that left come back into use, numbered names lose the number on load
P='whisker-meadow.html'
s=open(P,encoding='utf-8').read()
def rep(old,new,n=1):
    global s
    c=s.count(old); assert c==n,(c,old[:80]); s=s.replace(old,new)
OLD="'Jellybean','Mochi','Pepper','Bean'];"
MORE=("Acorn Almond Apricot Bagel Barley Beetle Berry Blossom Blueberry Bonbon Bonnie Brioche Brownie Bubbles Buttercup Butterscotch "
"Cabbage Cactus Candy Caramel Cashew Cheddar Cherry Chestnut Chickpea Chip Churro Clementine Cloud Coconut Cookie Cotton Cranberry Crumpet Cupcake Custard "
"Daisy Dandelion Date Dewdrop Doodle Dusty Echo Elderberry Ember Fennel Fern Flapjack Fluff Fudge Gingersnap Gnocchi Gumdrop "
"Honey Hopper Huckleberry Ivy Jam Jasper Jelly Juju Kale Kumquat Latte Lavender Lemon Lentil Licorice Lilac Lime Lychee "
"Macaron Mallow Meringue Midge Minnow Mint Moss Mousse Muesli Mushroom Nacho Nectar Nibbles Nugget Oatmeal Onyx Orzo "
"Pancake Paprika Parsnip Peaches Pear Pecan Penne Pistachio Plum Polenta Popcorn Potato Praline Pretzel Puddle Quince "
"Radish Raisin Ramen Ravioli Rhubarb Ricotta Rosemary Saffron Sage Scone Shortbread Smudge Sorbet Soba Sprinkles Squash Sundae Sushi "
"Taffy Tapioca Thistle Thyme Toast Toffee Tortilla Treacle Truffle2 Turnip Udon Vanilla Walnut Wiggles Yam Yuzu Zucchini Biscotti Teacup Pinecone Pebbles Sparrow Wren Robin Finch").split()
MORE=[m for m in MORE if m!='Truffle2']
import re
base=re.search(r"const NAMES=\[(.*?)\];",s).group(1)
have=set(x.strip("'") for x in base.split(','))
add=[m for m in dict.fromkeys(MORE) if m not in have]
rep(OLD, "'Jellybean','Mochi','Pepper','Bean',"+",".join("'"+m+"'" for m in add)+"];")
# reuse: never a name a cat in the meadow has; prefer never-used names, then any free one; numbers only past ~230 cats at once
rep("function uniqueName(){ const free=NAMES.filter(n=>!used.has(n)); const n=free.length?pick(free):pick(NAMES)+' '+(used.size+1); used.add(n); return n; }",
    "function uniqueName(){ const here=new Set(W.cats.map(c=>c.name)); const fresh=NAMES.filter(n=>!used.has(n)&&!here.has(n)), back=NAMES.filter(n=>!here.has(n)); const n=fresh.length?pick(fresh):back.length?pick(back):pick(NAMES)+' '+(W.cats.length+1); used.add(n); return n; } /* names of cats that found homes come back into use */\n"
    "function fixNames(){ for(const c of W.cats){ const m=/^(.+) \\d+$/.exec(c.name||''); if(m&&NAMES.includes(m[1])&&!W.cats.some(o=>o!==c&&o.name===m[1])){ c.name=m[1]; used.add(m[1]); } } } /* old saves: drop the number when the plain name is free */")
rep("loadGame(saved); }catch(e){ console.error(e); } }", "loadGame(saved); fixNames(); }catch(e){ console.error(e); } }", 2)
open(P,'w',encoding='utf-8').write(s); print('ok', len(have), '+', len(add))
