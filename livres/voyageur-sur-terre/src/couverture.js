// Couverture à plat, 426 × 303 mm (fond perdu de 3 mm) + images des deux plats rognés
const fs=require('fs'),path=require('path');const {chromium}=require('playwright');const R=path.join(__dirname,'..');
const b64=p=>fs.readFileSync(p).toString('base64');const font=(n,f,w)=>`@font-face{font-family:'${n}';font-weight:${w};src:url(data:font/woff2;base64,${b64(R+'/node_modules/@fontsource/'+f)}) format('woff2')}`;
const img=k=>{for(const [d,e,t] of [['hd','jpg','jpeg'],['img','jpg','jpeg'],['img','png','png']]){const f=`${R}/${d}/${k}.${e}`;if(fs.existsSync(f))return `data:image/${t};base64,${b64(f)}`}return ''};
const css=[font('CN','comic-neue/files/comic-neue-latin-700-normal.woff2',700),font('CN','comic-neue/files/comic-neue-latin-400-normal.woff2',400),font('BG','bangers/files/bangers-latin-400-normal.woff2',400)].join('')+fs.readFileSync(R+'/src/couverture.css','utf8');
const h=fs.readFileSync(R+'/src/couverture.html','utf8').replace(/>[^<]+</g,t=>t.replace(/'/g,'’').replace(/ ([?!:;»]+)/g,'\u00a0$1').replace(/« /g,'«\u00a0')).replace(/\{\{(\w+)\}\}/g,(_,k)=>img(k));
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1610,height:1145},deviceScaleFactor:2});await pg.setContent(`<!doctype html><html lang="fr"><meta charset="utf-8"><title>Voyageur sur terre, couverture</title><style>${css}</style><body>${h}</body></html>`);await pg.evaluate(()=>document.fonts.ready);
const m=96/25.4;await pg.screenshot({path:R+'/out/quatre.png',clip:{x:3*m,y:3*m,width:210*m,height:297*m}});await pg.screenshot({path:R+'/out/une.png',clip:{x:213*m,y:3*m,width:210*m,height:297*m}});
await pg.pdf({path:R+'/out/couverture.pdf',width:'426mm',height:'303mm',printBackground:true});await b.close()})();
