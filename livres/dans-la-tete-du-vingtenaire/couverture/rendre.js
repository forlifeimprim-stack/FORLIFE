const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 560, height: 794 }, deviceScaleFactor: 3 });
  for (const p of ['a','b','c']) {
    await pg.goto('file://' + __dirname + '/piste-' + p + '.html');
    await pg.waitForTimeout(1500);
    await pg.locator('.plat').screenshot({ path: __dirname + '/couverture-piste-' + p + '.png' });
  }
  await b.close();
})();
