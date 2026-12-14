"""v373: first bigger meadow costs 100 (was 120). A player still on the starting meadow after
20 minutes of play gets a neighbours' bake-sale donation of just enough coins, then a guided
lesson walks them to the shop to buy the bigger meadow. Savers who already have the coins
get only the lesson; players who already expanded never see either."""
p='whisker-meadow.html'
s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(c,a[:80]); s=s.replace(a,b)

rep("{half:5,cap:8,cost:120,zoom:12.5}","{half:5,cap:8,cost:100,zoom:12.5}")

# the forced lesson
rep("const SHOP_FORCE=new Set(['shop','helper','roof','space','toys']);",
    "const SHOP_FORCE=new Set(['shop','helper','roof','space','toys','grow']);")
rep("if(why==='space')return 'expand';","if(why==='space'||why==='grow')return 'expand';")
rep("  {id:'space',when:",
    "  {id:'grow',when:()=>W.level===1&&!!W.stat.gift&&shopCan(SHOP.find(x=>x.id==='expand')),/* after the catch-up gift: walk them to the bigger meadow */el:'#bShop',g:'tap',label:()=>hIco(IC.expand),done:()=>W.level>1},\n  {id:'space',when:")

# the gift
rep("function updateHints(dt){ toyTick();",
    """const GIFT_T=1200; /* twice the typical time to the first bigger meadow (bot runs: ~10-12 min) */
const CAKE='<path d="M5 13h14l-1.6 8H6.6z" fill="#e9a86b"/><path d="M5 13c0-4 3-6.5 7-6.5s7 2.5 7 6.5z" fill="#ffd1dc"/><circle cx="12" cy="5" r="2" fill="#ff5d7a"/><path d="M8.5 13l.6 8M12 13v8M15.5 13l-.6 8" stroke="#c98950" stroke-width="1"/>';
function giftTick(){ /* still on the first meadow after 20 min: the neighbours chip in, just enough for the bigger meadow */
  if(W.stat.gift||W.level!==1||!W.started||W.paused||W.time<GIFT_T||W.time-(W.lastInput||-99)>20)return;
  if(eventOn()||cardUp()||tutAny()||lessonOn()||!$('#modal').hidden||petRecent()||W.stat.aday||P.mode==='carry')return;
  const cost=LEVELS[2].cost, need=Math.max(0,cost-W.money);
  W.stat.gift=need||-1; rec('gift',`$${need} at ${Math.round(W.time)}s, had $${W.money}`); hintGap=Math.min(hintGap,3);
  if(!need)return; /* a saver: the lesson alone */
  W.money+=need; hud(); Snd.chime(); setTimeout(()=>Snd.coin(),350);
  const jp=W.jarPos?W.jarPos.clone().setY(1.2):new V3(0,1.5,-LV().half-1); floatWorld(jp,'+$'+need); spawnFx('spark',jp,18,1.4);
  toast(`${hIco(CAKE,26)} Neighbours' bake sale for the cats! +$${need}`,'badge',4200); }
function updateHints(dt){ giftTick(); toyTick();""")
open(p,'w',encoding='utf-8').write(s)
print('ok')
