// Autres propositions de 1re de couverture (B et C). Lancer : NODE_PATH=$(npm root -g) node couverture/pistes/rendre.js
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

const B = `<style>
.f { background: #120a1b; }
.f img { position: absolute; left: 0; top: 0; width: 148mm; filter: sepia(0.35) saturate(1.15) contrast(1.05) brightness(1.12); }
.voile { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(18,10,27,0) 45%, rgba(18,10,27,0.75) 66%, #120a1b 88%); }
.lueur { position: absolute; inset: 0; background: radial-gradient(ellipse 90mm 70mm at 0% 0%, rgba(226,162,122,0.42), rgba(226,162,122,0) 75%); mix-blend-mode: screen; }
.aut { left: 13mm; top: 190mm; color: #f7efe9; }
.titre { left: 12.5mm; top: 106mm; font-size: 46pt; line-height: 1.12; color: #f7efe9; }
.filet { left: 13mm; top: 169mm; width: 20mm; border-top: 0.6mm solid #e2a27a; }
.ss { left: 13mm; top: 173.5mm; color: #e2a27a; font-size: 14pt; }
</style><img src="../images/homme-visage-leve.jpg"><div class="lueur"></div><div class="voile"></div>
<div class="abs titre">Fidèle<br>jusqu’à<br>la mort</div><div class="abs filet"></div>
<div class="abs ss">Ce que le Roi des rois attend de toi</div><div class="abs aut">Kouadio Koffi Elisée</div>`;

const C = `<style>
.f { background: #f4eee9; text-align: center; }
.f img { position: absolute; left: 0; bottom: 0; width: 148mm; }
.teinte { position: absolute; inset: 0; background: #f8ece2; mix-blend-mode: multiply; }
.lisse { position: absolute; left: 0; top: 0; width: 148mm; height: 62mm; background: linear-gradient(180deg, #f3e8df 0%, #f3e8df 60%, rgba(243,232,223,0) 100%); }
.f .abs { left: 0; right: 0; }
.aut { top: 13mm; color: #432360; }
.titre { top: 28mm; font-size: 43pt; line-height: 1.02; color: #432360; }
.ss { top: 188mm; color: #96461c; font-size: 14.5pt; }
</style><img src="../images/couronne-epines.jpg"><div class="teinte"></div><div class="lisse"></div>
<div class="abs aut">Kouadio Koffi Elisée</div><div class="abs titre">Fidèle<br>jusqu’à la mort</div>
<div class="abs ss">Ce que le Roi des rois attend de toi</div>`;

const page = c => `<!doctype html><html lang="fr"><head><meta charset="utf-8"><link rel="stylesheet" href="../style.css"><style>@page{size:148mm 210mm;margin:0}.f{position:relative;width:148mm;height:210mm;overflow:hidden}</style></head><body><div class="f">${c}</div></body></html>`;
(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 700, height: 900 }, deviceScaleFactor: 3 });
  for (const [n, c] of [['proposition-b', B], ['proposition-c', C]]) {
    const h = path.join(__dirname, n + '.html');
    fs.writeFileSync(h, page(c));
    await pg.goto('file://' + h);
    await pg.evaluate(() => document.fonts.ready);
    await pg.locator('.f').screenshot({ path: path.join(__dirname, n + '.png') });
    // PDF à importer dans Canva : fond aplati en une image, textes modifiables par-dessus
    const fond = path.join(__dirname, n + '-fond.png');
    await pg.addStyleTag({ content: '.f .abs { visibility: hidden }' });
    await pg.locator('.f').screenshot({ path: fond });
    const textes = c.replace(/<img[^>]*>/, `<img src="${n}-fond.png" style="filter:none;top:0;height:210mm">`).replace(/<div class="(teinte|lisse|voile|lueur)"><\/div>/g, '');
    fs.writeFileSync(h, page(textes));
    await pg.goto('file://' + h);
    await pg.evaluate(() => document.fonts.ready);
    await pg.pdf({ path: path.join(__dirname, n + '-canva.pdf'), preferCSSPageSize: true, printBackground: true, pageRanges: '1' });
    fs.unlinkSync(fond);
    fs.unlinkSync(h);
  }
  await b.close();
})();
