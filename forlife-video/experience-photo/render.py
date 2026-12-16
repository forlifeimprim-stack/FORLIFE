"""Spot Noël 2026 — rendu.
probe t1 t2 ...        -> probe/sheet.png
part i n               -> rend la tranche i/n (SUB sous-images par image) dans sub/part_i.mp4
full                   -> lance 3 tranches en parallèle puis concat -> out/video.mp4
pops                   -> scan des sauts
"""
import asyncio, os, shutil, subprocess, sys
from pathlib import Path
import numpy as np
from playwright.async_api import async_playwright
HERE = Path(__file__).parent
URL = "http://localhost:8772/" + os.environ.get("PAGE", "experience.html")
FPS, SUB, SHUTTER = 30, 3, 0.5
T = float(os.environ.get("DUR", "38.0"))
CUTS = [float(x) for x in os.environ.get("CUTS", "3.6,4.8,6.0,7.2,8.4,9.6,10.8,12.0,13.2,14.4,15.6,16.8,18.0,23.8,25.65,27.9").split(",")]
W, H = 1080, 1920
ARGS = ["--deterministic-mode", "--run-all-compositor-stages-before-draw", "--disable-threaded-animation",
        "--disable-checker-imaging", "--font-render-hinting=none", "--force-color-profile=srgb"]

async def open_page(p):
    b = await p.chromium.launch(args=ARGS, executable_path="/opt/pw-browsers/chromium")
    pg = await b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    await pg.goto(URL)
    await pg.wait_for_function("window.ready === true", timeout=120000)
    await pg.add_style_tag(content="*,*::before,*::after{transition:none!important} #hud{display:none}")
    return b, pg, errs

async def shot(pg, t, path, fmt="png"):
    await pg.evaluate(f"window.seek({t})")
    await pg.evaluate("new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)))")
    await pg.screenshot(path=str(path), type=fmt, clip={"x": 0, "y": 0, "width": W, "height": H}, **({"quality": 94} if fmt == "jpeg" else {}))

async def probe(times):
    out = HERE / "probe"; shutil.rmtree(out, ignore_errors=True); out.mkdir()
    async with async_playwright() as p:
        b, pg, errs = await open_page(p)
        for i, t in enumerate(times): await shot(pg, t, out / f"p_{i:02d}.jpg", "jpeg")
        await b.close()
    if errs: print("ERREURS:", errs[:5])
    cols = min(6, len(times)); rows = -(-len(times) // cols)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out / "p_%02d.jpg"), "-vf", f"scale=300:-1,tile={cols}x{rows}:padding=6:color=white", "-frames:v", "1", str(out / "sheet.png")], check=True)

async def part(i, n):
    N = int(round(T * FPS)); a, z = N * i // n, N * (i + 1) // n
    sub = HERE / os.environ.get("SUBDIR", "sub") / f"p{i}"; shutil.rmtree(sub, ignore_errors=True); sub.mkdir(parents=True)
    offs = [(j - (SUB - 1) / 2) * SHUTTER / (FPS * SUB) for j in range(SUB)]
    k = 0
    async with async_playwright() as p:
        b, pg, errs = await open_page(p)
        for f in range(a, z):
            tc = f / FPS
            for o in offs:
                t = min(T - 1e-3, max(0.0, tc + o))
                for c in CUTS:
                    if (t < c) != (tc < c): t = c if tc >= c else c - 1e-4
                await shot(pg, t, sub / f"s_{k:05d}.jpg", "jpeg"); k += 1
            if f % 60 == 0: print(f"[{i}] image {f}/{z}", flush=True)
        await b.close()
    if errs: print("ERREURS:", errs[:5])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS * SUB), "-i", str(sub / "s_%05d.jpg"),
                    "-vf", f"tmix=frames={SUB},select='eq(mod(n\\,{SUB})\\,{SUB - 1})',setpts=N/{FPS}/TB", "-r", str(FPS),
                    "-c:v", "libx264", "-crf", "12", "-preset", "medium", "-pix_fmt", "yuv420p", str(HERE / os.environ.get("SUBDIR", "sub") / f"part_{i}.mp4")], check=True)

def full(n=3):
    ps = [subprocess.Popen([sys.executable, __file__, "part", str(i), str(n)]) for i in range(n)]
    for p in ps: p.wait()
    lst = HERE / os.environ.get("SUBDIR", "sub") / "list.txt"; lst.write_text("".join(f"file 'part_{i}.mp4'\n" for i in range(n)))
    (HERE / "out").mkdir(exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(HERE / os.environ.get("OUTV", "out/video.mp4"))], check=True)
    print("-> out/video.mp4")

def pops(path=None):
    path = path or HERE / "out/video.mp4"
    raw = subprocess.run(["ffmpeg", "-v", "quiet", "-i", str(path), "-vf", "scale=180:180,format=gray", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, 180, 180).astype(np.float32)
    d = np.abs(np.diff(fr, axis=0)).mean(axis=(1, 2))
    for i in range(1, len(d) - 1):
        nb = max(d[i - 1], d[i + 1], .3)
        if d[i] > 3 * nb and d[i] > 2: print("saut image", i + 1, "t", round((i + 1) / FPS, 2), round(float(d[i]), 1))

if __name__ == "__main__":
    c = sys.argv[1]
    if c == "probe": asyncio.run(probe([float(x) for x in sys.argv[2:]]))
    elif c == "part": asyncio.run(part(int(sys.argv[2]), int(sys.argv[3])))
    elif c == "full": full()
    elif c == "pops": pops()
