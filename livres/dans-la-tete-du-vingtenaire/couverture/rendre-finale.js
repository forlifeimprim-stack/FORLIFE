// Rend la 4e et la couverture complète (piste B) en PNG et PDF.
// Lancer : NODE_PATH=$(npm root -g) node couverture/rendre-finale.js
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1300, height: 900 }, deviceScaleFactor: 3 });
  for (const nom of ['plat4', 'couverture-complete']) {
    await pg.goto('file://' + path.join(__dirname, nom + '.html'));
    await pg.waitForTimeout(1500);
    await pg.locator('.feuille').screenshot({ path: path.join(__dirname, nom + '.png') });
    const box = await pg.locator('.feuille').boundingBox();
    await pg.pdf({ path: path.join(__dirname, nom + '.pdf'), width: box.width + 'px', height: box.height + 'px',
      printBackground: true, pageRanges: '1' });
  }
  await b.close();
})();
