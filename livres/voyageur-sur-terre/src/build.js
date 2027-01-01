const fs=require('fs'),path=require('path');const {chromium}=require('playwright');
const R=path.join(__dirname,'..');const b64=(p)=>fs.readFileSync(p).toString('base64');
const font=(n,f,w)=>`@font-face{font-family:'${n}';font-weight:${w};src:url(data:font/woff2;base64,${b64(R+'/node_modules/@fontsource/'+f)}) format('woff2')}`;
const IMP=process.argv[2]==='imprimeur';const MODE=IMP?'album':process.argv[2]||'album'; // imprimeur : 216 × 303 mm, fond perdu de 3 mm
const img=k=>{for(const [d,e,t] of [[IMP?'hd':'leger','jpg','jpeg'],['hd','jpg','jpeg'],['img','jpg','jpeg'],['img','png','png']]){const f=`${R}/${d}/${k}.${e}`;if(fs.existsSync(f))return `file://${path.resolve(f)}`}return ''};
// case : image, largeur mm, cadrage, bulles [x%,y%,largeur mm,texte,ciblex%,cibley%,type]
const P=JSON.parse(fs.readFileSync(R+'/src/planches.json')).slice(0,MODE==='dossier'?3:99);
const cas=(c)=>`<div class="case" style="width:${c.w}mm;height:${c.h||87}mm">${img(c.img)?`<img src="${img(c.img)}" style="object-position:${c.pos||'50% 50%'}">`:`<div class="vide">${c.img}</div>`}${(c.b||[]).map(b=>b[6]==='recit'?`<div class="recit" style="left:${b[0]}%;top:${b[1]}%;width:${b[2]}mm">${b[3]}</div>`:`<div class="bulle ${b[6]||''}" data-tx="${b[4]}" data-ty="${b[5]}" style="left:${b[0]}%;top:${b[1]}%;width:${b[2]}mm">${b[3]}</div>`).join('')}</div>`;
const planche=(p,i)=>`<section class="page planche">${p.map(r=>`<div class="rang">${r.map(cas).join('')}</div>`).join('')}<div class="folio">${i+(MODE==='album'?4:1)}</div></section>`;
const css=[font('CN','comic-neue/files/comic-neue-latin-700-normal.woff2',700),font('CN','comic-neue/files/comic-neue-latin-400-normal.woff2',400),font('BG','bangers/files/bangers-latin-400-normal.woff2',400)].join('')+fs.readFileSync(R+'/src/style.css','utf8')+(IMP?'@page{size:216mm 303mm}.page{width:216mm;height:303mm;border:3mm solid transparent;background-clip:border-box}':'');
const textes=fs.readFileSync(R+'/src/'+MODE+'.html','utf8').replace(/\{\{(\w+)\}\}/g,(_,k)=>img(k));
const [avant,apres]=textes.split('<!--PLANCHES-->');
const typo=h=>h.replace(/>[^<]+</g,t=>t.replace(/'/g,'’').replace(/ ([?!:;»]+)/g,'\u00a0$1').replace(/« /g,'«\u00a0'));
const html=`<!doctype html><html lang="fr"><meta charset="utf-8"><title>Voyageur sur terre</title><style>${css}</style><body>${typo(avant+P.map(planche).join('')+apres)}</body></html>`;
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:794,height:1123},deviceScaleFactor:2});pg.on('console',m=>console.log(m.text()));const H=`${R}/out/_${IMP?"imp":MODE}.html`;fs.writeFileSync(H,html);await pg.goto("file://"+path.resolve(H),{timeout:120000});await pg.evaluate(()=>document.fonts.ready);
await pg.evaluate(()=>{const NS='http://www.w3.org/2000/svg';document.querySelectorAll('.bulle').forEach(e=>{const c=e.parentElement,W=c.clientWidth,H=c.clientHeight;const x=e.offsetLeft,y=e.offsetTop,w=e.offsetWidth,h=e.offsetHeight;const tx=+e.dataset.tx*W/100,ty=+e.dataset.ty*H/100;const cx=x+w/2,cy=y+h/2;
let px=[Math.max(x+22,Math.min(x+w-22,tx)),0],s=11,poly;
if(ty>y+h){const by=y+h-2;poly=[[px[0]-s,by],[tx,ty],[px[0]+s,by]]}else if(ty<y){const by=y+2;poly=[[px[0]-s,by],[tx,ty],[px[0]+s,by]]}else if(tx>x+w){const bx=x+w-2,by=Math.max(y+18,Math.min(y+h-18,ty));poly=[[bx,by-s],[tx,ty],[bx,by+s]]}else{const bx=x+2,by=Math.max(y+18,Math.min(y+h-18,ty));poly=[[bx,by-s],[tx,ty],[bx,by+s]]}
{const m=[(poly[0][0]+poly[2][0])/2,(poly[0][1]+poly[2][1])/2],dx=poly[1][0]-m[0],dy=poly[1][1]-m[1],L=Math.hypot(dx,dy),k=Math.min(1,52/L);poly[1]=[m[0]+dx*k,m[1]+dy*k]}
const mk=(z,st)=>{const v=document.createElementNS(NS,'svg');v.setAttribute('class','q');v.style.zIndex=z;v.setAttribute('viewBox',`0 0 ${W} ${H}`);const p=document.createElementNS(NS,'polyline');p.setAttribute('points',poly.map(q=>q.join(',')).join(' '));p.setAttribute('fill','#fff');if(st){p.setAttribute('stroke','#2a1a12');p.setAttribute('stroke-width','2');p.setAttribute('stroke-linejoin','round')}v.append(p);c.append(v)};mk(6,1)});
document.querySelectorAll('.case').forEach(c=>c.querySelectorAll('.bulle,.recit').forEach(e=>{if(e.offsetLeft<0||e.offsetTop<0||e.offsetLeft+e.offsetWidth>c.clientWidth+1||e.offsetTop+e.offsetHeight>c.clientHeight+1)console.log('DEBORDE',e.textContent)}));
document.querySelectorAll('.page').forEach((p,i)=>{if(p.scrollHeight>p.clientHeight+1)console.log('PAGE TROP PLEINE',i+1,p.scrollHeight,p.clientHeight)})});
fs.mkdirSync(R+'/out',{recursive:true});if(!IMP){const ps=await pg.$$('.page');for(let i=0;i<ps.length;i++)await ps[i].screenshot({path:`${R}/out/page-${i+1}.png`})}
await pg.pdf({path:R+'/out/'+(IMP?'imprimeur':MODE)+'.pdf',width:IMP?'216mm':'210mm',height:IMP?'303mm':'297mm',printBackground:true});await b.close()})();
