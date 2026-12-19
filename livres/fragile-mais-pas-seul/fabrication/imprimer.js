// Imprime l'HTML composé en PDF 170 × 240 mm avec numéros de page (Playwright Node préinstallé).
const { chromium } = require('playwright');
(async () => {
  const [uri, out] = process.argv.slice(2);
  const b = await chromium.launch();
  const pg = await b.newPage();
  await pg.goto(uri);
  await pg.waitForTimeout(800);
  await pg.pdf({ path: out, width: '170mm', height: '240mm', printBackground: true,
    preferCSSPageSize: true, displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: '<div style="width:100%;text-align:center;font-size:8pt;color:#c27a22;font-family:serif;letter-spacing:1px"><span class="pageNumber"></span></div>' });
  await b.close();
})();
