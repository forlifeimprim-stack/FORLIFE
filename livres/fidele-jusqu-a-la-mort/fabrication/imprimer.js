// Imprime une liste de pages HTML en PDF A5 (Playwright Node préinstallé).
// node imprimer.js travaux.json   où travaux.json = [[uri, sortie.pdf], ...]
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage();
  for (const [uri, out] of JSON.parse(fs.readFileSync(process.argv[2], 'utf8'))) {
    await pg.goto(uri);
    await pg.evaluate(() => document.fonts.ready);
    await pg.pdf({ path: out, printBackground: true, preferCSSPageSize: true });
  }
  await b.close();
})();
