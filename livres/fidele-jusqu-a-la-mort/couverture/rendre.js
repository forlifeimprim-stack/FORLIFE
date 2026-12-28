// Rend la 1re, la 4e et la couverture complète (4e + dos + 1re) en PNG et PDF.
// Lancer : NODE_PATH=$(npm root -g) node couverture/rendre.js
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const DOS = 11; // mm, provisoire : à recalculer avec l'imprimeur selon le papier et le nombre de pages

const plat1 = x => `<div class="abs p1" style="left:${x}mm;top:0"><img src="images/homme-visage-leve.jpg" alt="">
 <div class="abs lueur"></div><div class="abs voile"></div>
 <div class="abs titre txt">Fidèle<br>jusqu’à<br>la mort</div><div class="abs filet txt"></div>
 <div class="abs ss txt">Ce que le Roi des rois attend de toi</div><div class="abs aut txt">Kouadio Koffi Elisée</div></div>`;

const plat4 = x => `<div class="abs p4" style="left:${x}mm;top:0">
 <div class="abs haut"><img src="images/couronne.jpg" alt="" style="width:150mm;left:-23.5mm;top:-38mm"></div>
 <p class="abs accroche" style="left:16mm;top:56mm;width:116mm">« Sois fidèle jusqu’à la mort,<br>et je te donnerai la couronne de vie. »<span class="src">Apocalypse 2.10</span></p>
 <div class="abs resume" style="left:16mm;top:82mm;width:116mm">
  <p>Nous avons remis à Dieu la liste de tout ce que nous attendons de lui. Elle est longue, et nous la lui relisons tous les soirs. Et lui, qu’attend-il de nous ?</p>
  <p>Un ambassadeur a promis à son Roi de ne vivre que pour lui. Ses lettres au palais le montrent qui s’installe, qui s’arrange, et qui finit par ranger le portrait du Roi derrière une armoire. On sourit, puis on se reconnaît.</p>
  <p>De l’autel à la chambre, de la Bible ouverte au champ du service, ce livre suit Joseph, Daniel, Marie, Paul et Étienne. Il raconte aussi un homme renié par son père pour avoir choisi Christ, et qui se lève encore à quatre heures trente pour prier. Il s’adresse à une génération qui voudrait ne vivre que pour satisfaire le Roi des rois.</p>
 </div>
 <div class="abs bandeau"></div>
 <div class="abs photo" style="left:14mm;top:167mm"><img src="auteur-photo.png" alt="Kouadio Koffi Elisée"></div>
 <div class="abs bio" style="left:46mm;top:165mm;width:88mm"><p class="etiq">L’auteur</p><p>Kouadio Koffi Elisée est moniteur d’école du dimanche à l’église CMA, entrepreneur et co-fondateur de Forlife Com, agence de communication à Bingerville. Il est marié à Mme Kouadio, née Koffi Assena Grâce.</p></div>
 <div class="abs mentions" style="left:46mm;top:195mm;width:52mm">Photos de couverture : Freepik<br>Bible Louis Segond 1910</div>
 <div class="abs isbn" style="left:102mm;top:189mm;width:32mm;height:16mm">ISBN<br>et code-barres<br>(à venir)</div></div>`;

const dos = x => `<div class="abs dos" style="left:${x}mm;top:0;width:${DOS}mm;height:210mm"><div class="vert"><span class="d-titre">Fidèle jusqu’à la mort</span><span class="d-aut">Kouadio Koffi Elisée</span></div></div>`;

const page = (l, corps) => `<!doctype html><html lang="fr"><head><meta charset="utf-8"><link rel="stylesheet" href="style.css"><style>@page{size:${l}mm 210mm;margin:0}</style></head><body><div class="feuille" style="width:${l}mm">${corps.replace(/« /g, '«\u00a0').replace(/ ([»:;?!])/g, '\u00a0$1')}</div></body></html>`;

(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1400, height: 900 }, deviceScaleFactor: 3.5 });
  for (const [nom, l, corps] of [['plat1', 148, plat1(0)], ['plat4', 148, plat4(0)],
    ['couverture-complete', 296 + DOS, plat4(0) + dos(148) + plat1(148 + DOS)]]) {
    const h = path.join(__dirname, nom + '.html');
    fs.writeFileSync(h, page(l, corps));
    await pg.goto('file://' + h);
    await pg.evaluate(() => document.fonts.ready);
    await pg.locator('.feuille').screenshot({ path: path.join(__dirname, nom + '.png') });
    await pg.pdf({ path: path.join(__dirname, nom + '.pdf'), preferCSSPageSize: true, printBackground: true, pageRanges: '1' });
    if (nom === 'plat1') { // fond seul (photo teintée, sans texte), utilisé dans Canva
      await pg.addStyleTag({ content: '.txt { visibility: hidden }' });
      await pg.locator('.feuille').screenshot({ path: path.join(__dirname, 'images/fond-plat1.jpg'), type: 'jpeg', quality: 95 });
    }
    fs.unlinkSync(h);
  }
  await b.close();
})();
