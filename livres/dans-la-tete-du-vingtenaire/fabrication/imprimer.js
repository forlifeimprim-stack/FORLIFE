// Imprime l'HTML composé en PDF A5 avec numéros de page (Playwright Node préinstallé).
const { chromium } = require('playwright');
(async () => {
  const [uri, out] = process.argv.slice(2);
  const b = await chromium.launch();
  const pg = await b.newPage();
  await pg.goto(uri);
  await pg.waitForTimeout(800);
  await pg.pdf({ path: out, width: '148mm', height: '210mm', printBackground: true,
    preferCSSPageSize: true, displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: '<div style="width:100%;text-align:center;font-size:8pt;color:#7a1f2b;font-family:serif"><span class="pageNumber"></span></div>' });
  await b.close();
})();
