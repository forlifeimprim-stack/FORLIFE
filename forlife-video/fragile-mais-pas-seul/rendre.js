// node rendre.js planche t1 t2 …   |   node rendre.js film sortie_muette.mp4   (30 i/s, 4 tranches en parallèle)
const { chromium } = require("playwright"), http = require("http"), fs = require("fs"), path = require("path"), { spawn, execFileSync } = require("child_process");
const FPS = 30, L = process.env.LETTRE || "01", PAGE = L === "01" ? "film.html" : `serie.html?l=${L}`;   // LETTRE=02 node rendre.js …
const DUR = +fs.readFileSync(path.join(__dirname, `reperes/${L}.js`), "utf8").match(/"duree": ([\d.]+)/)[1];
const TYPES = { ".html": "text/html", ".js": "text/javascript", ".jpg": "image/jpeg", ".png": "image/png", ".ttf": "font/ttf" };
const [mode, ...args] = process.argv.slice(2);

async function ouvrir() {
  const srv = http.createServer((q, r) => fs.readFile(path.join(__dirname, path.normalize(q.url.split("?")[0])), (e, d) => { r.writeHead(e ? 404 : 200, { "content-type": TYPES[path.extname(q.url.split("?")[0])] || "" }); r.end(d); }));
  await new Promise(r => srv.listen(0, "127.0.0.1", r));
  const nav = await chromium.launch(), pg = await nav.newPage({ viewport: { width: 1080, height: 1920 } });
  pg.on("pageerror", e => console.error("ERREUR", e));
  await pg.goto(`http://127.0.0.1:${srv.address().port}/${PAGE}`); await pg.waitForFunction("window.ready===true");
  return { pg, fermer: async () => { await nav.close(); srv.close(); } };
}
async function image(pg, t) {
  await pg.evaluate(t => { seek(t); return new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))); }, t);
  return pg.screenshot({ type: "jpeg", quality: 93 });
}
(async () => {
  if (mode === "film") {
    const out = path.resolve(args[0]);
    await Promise.all([0, 1, 2, 3].map(i => new Promise((ok, ko) => spawn(process.execPath, [__filename, "tranche", i, `${out}.${i}.mp4`], { stdio: "inherit" }).on("exit", c => c ? ko(Error("tranche " + i)) : ok()))));
    fs.writeFileSync(out + ".txt", [0, 1, 2, 3].map(i => `file '${out}.${i}.mp4'\n`).join(""));
    execFileSync("ffmpeg", ["-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", out + ".txt", "-c", "copy", out]); return;
  }
  const { pg, fermer } = await ouvrir();
  if (mode === "planche") {
    const d = `/tmp/planche-${L}`; fs.rmSync(d, { recursive: true, force: true }); fs.mkdirSync(d);
    for (const [i, t] of args.entries()) fs.writeFileSync(`${d}/${String(i).padStart(2, "0")}.jpg`, await image(pg, +t));
    execFileSync("ffmpeg", ["-v", "error", "-y", "-i", d + "/%02d.jpg", "-vf", `scale=250:-1,tile=8x${Math.ceil(args.length / 8)}:padding=6`, "-frames:v", "1", `/tmp/planche-${L}.png`]);
  } else {
    const i = +args[0], N = Math.round(DUR * FPS);
    const ff = spawn("ffmpeg", ["-v", "error", "-y", "-f", "image2pipe", "-framerate", FPS, "-c:v", "mjpeg", "-i", "-", "-vf", "scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p", "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-threads", "1", args[1]], { stdio: ["pipe", "inherit", "inherit"] });
    const fin = new Promise(r => ff.on("exit", r));
    for (let f = Math.floor(N * i / 4); f < Math.floor(N * (i + 1) / 4); f++) if (!ff.stdin.write(await image(pg, f / FPS))) await new Promise(r => ff.stdin.once("drain", r));
    ff.stdin.end(); if (await fin) process.exitCode = 1;
  }
  await fermer();
})().catch(e => { console.error(e); process.exit(1); });
