import io
P='whisker-meadow.html'; s=io.open(P,encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]); s=s.replace(o,n)
rep("dz=he[14]-gz, sh=Math.sin(c.heading), ch=Math.cos(c.heading);","dz=he[14]-gz, yn=Math.hypot(e[8],e[10])||1, sh=e[8]/yn, ch=e[10]/yn; /* the way it faced when drawn, not since */")
io.open(P,'w',encoding='utf-8',newline='').write(s)
P='tools/sim/run_col.py'; s=open(P).read()
s=s.replace("else 10\n","else 4\n",1); s=s.replace("p = subprocess.Popen([EXE,","p = subprocess.Popen(creationflags=0x4000, args=[EXE,",1); open(P,'w').write(s)
open('tools/sim/tmp/round.sh','w',newline='\n').write('''# round.sh RUN FIRST BATCHES : batches of 10 sessions, 4 at a time, low priority; stops at the first batch with a collision
cd /c/LK/Dev/Sandbox/CatFarm; for b in $(seq 0 $(($3-1))); do python tools/sim/run_col.py $1 $(($2+b*10)) 10 2 4 | tail -1; python tools/sim/sum_col.py $1 | sed -n 1,3p; python tools/sim/sum_col.py $1 | grep -q "^episodes 0 " || break; done
python tools/sim/sum_col.py $1 "cat-" 300 | tail -n +4| sort -t, -k2 | cut -c1-360 | awk -F, '{k=$1$2$3; if(n[k]++<2)print}' | head -20
python -c "
import json,glob
L=[json.load(open(f)) for f in glob.glob('tools/sim/out/col_$1_*')]
print('finished',len(L),'cut',[d['seed'] for d in L if d.get('cut')],'errors',sum(len(d.get('errs') or {}) for d in L))"
''')
