"""Run collision sessions in parallel, each in its own hidden browser process. python tools/sim/run_col.py RUN FIRST COUNT MINS [WORKERS]
Needs the game server on 8790 and receiver.py on 8767. Results: tools/sim/out/col_RUN_SEED.json"""
import sys, subprocess, pathlib, time, tempfile, shutil, concurrent.futures as F
run, first, count, mins = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; workers = int(sys.argv[5]) if len(sys.argv) > 5 else 4
OUT = pathlib.Path(__file__).resolve().parent / 'out'; EXE = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
prof = pathlib.Path(tempfile.mkdtemp(prefix='col_'))
def one(seed, again=1):
    f = OUT / f'col_{run}_{seed}.json'; t = time.time()
    if f.exists(): return True  # resume: finished sessions are kept, use a new run name for a new run
    p = subprocess.Popen(creationflags=0x4000, args=[EXE, '--headless=new', f'--user-data-dir={prof / str(seed)}', '--no-first-run', '--mute-audio', '--disable-gpu', '--disable-software-rasterizer', '--disable-accelerated-2d-canvas', '--window-size=640,480', '--disable-background-timer-throttling', '--disable-renderer-backgrounding', '--disable-backgrounding-occluded-windows', '--disable-features=UseEcoQoSForBackgroundProcess,CalculateNativeWinOcclusion', '--disable-extensions',
        f'http://127.0.0.1:8790/tools/sim/tmp/col_{run}.html?seed={seed}&run={run}&mins={mins}'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    while not f.exists() and time.time() - t < 240 and p.poll() is None: time.sleep(0.5)
    ok = f.exists(); time.sleep(0.3)
    if p.poll() is None: subprocess.run(['taskkill', '/T', '/F', '/PID', str(p.pid)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if not ok and again: return one(seed, 0)
    print(seed, 'ok' if ok else 'FAILED', round(time.time() - t), 's', flush=True)
    return ok
with F.ThreadPoolExecutor(workers) as ex: r = list(ex.map(one, range(first, first + count)))
print(sum(r), 'of', count, 'sessions finished'); shutil.rmtree(prof, ignore_errors=True)
