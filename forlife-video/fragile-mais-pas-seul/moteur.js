// Moteur commun des lettres 2 et suivantes : tout est calculé à partir du temps dans seek(t).
const L = new URLSearchParams(location.search).get("l") || "02", $ = i => document.getElementById(i);
const charge = s => new Promise((ok, ko) => { const e = document.createElement("script"); e.src = s; e.onload = ok; e.onerror = ko; document.body.append(e); });
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), o5 = x => 1 - Math.pow(1 - cl(x), 4), io = x => { x = cl(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const e = (t, a, d = .6) => o5((t - a) / d), N = k => `rgba(14,21,38,${k})`;
let R, Q, DUR; const T = (c, k = 0) => { if (!Q[c]?.blocs[k]) throw Error(`repère absent : ${c} ${k}`); return Q[c].blocs[k][0]; };
const E = [];        // éléments : { el, a, z, y, rot, maj(t) }
const espaces = s => s.replace(/ ([:!?»])/g, "\u00a0$1").replace(/« /g, "«\u00a0");
function bloc(el, t, a, z, y = 70, rot = 0) {
  const on = t >= a && t < z + .35; el.style.visibility = on ? "visible" : "hidden"; if (!on) return false;
  const k = e(t, a, .7), q = io((t - z) / .35); el.style.opacity = Math.min(1, k * 1.6) * (1 - q);
  el.style.transform = `translateY(${(1 - k) * y - q * 60 - (t - a) * 3}px) rotate(${rot * (1 - k) + rot * .25}deg)`; return true;
}
function monte(el, t, a, x = 0) { const k = e(t, a, .7); el.style.opacity = cl(k * 1.5); el.style.transform = `translate(${(1 - k) * x}px,${x ? 0 : (1 - k) * 50}px)`; }

// ---- briques utilisées par scenes/NN.js (a = apparition, z = disparition) ----
function pose(html, a, z, o = {}) {
  const el = document.createElement("div"); el.className = "a " + (o.cl || ""); el.style.cssText = o.css || ""; el.innerHTML = espaces(html); $("scenes").append(el);
  const it = { el, a, z, y: o.y ?? 70, rot: o.rot || 0, maj: o.maj && (t => o.maj(t, el)) }; E.push(it); return it;
}
const perso = (nom, sous, a, z) => pose(`<div class="nomp">${nom}</div><div class="sous">${sous}</div>`, a, z, { css: "left:80px;top:170px" });
// texte écrit en grand ; lignes = [[html, instant], …]
const grand = (lignes, a, z, o = {}) => pose(lignes.map(l => `<div class="lg" style="${l[2] || ""}">${l[0]}</div>`).join(""), a, z, { cl: "sc " + (o.droit ? "grand" : "it"), css: `top:${o.top || 300}px;font-size:${o.taille || 112}px;${o.css || ""}`, y: o.y, maj: (t, el) => lignes.forEach((l, i) => l[1] && monte(el.children[i], t, l[1])) });
const ligne = (txt, t) => [txt, t, "font:600 46px Ga;margin-top:38px;color:var(--creme)"];
const heure = (h, quoi, a, z) => pose(`<div style="font:800 230px/1 Fr;color:var(--or);letter-spacing:-.02em">${h}</div><div style="font:italic 70px/1.15 Fr;margin-top:14px">${quoi}</div>`, a, z, { cl: "sc", css: "top:80px;text-shadow:0 4px 26px rgba(0,0,0,.6)" });
// message tapé puis effacé
const message = (titre, txt, a, tape, efface, z) => pose(`<div style="font:600 40px Ga;color:var(--or)">${titre}</div><div class="st" style="font:italic 84px/1.2 Fr;margin-top:26px;height:204px"></div>`, a, z, { y: 90, css: "left:110px;top:215px;width:860px;background:rgba(20,28,48,.97);border-radius:40px;padding:56px 60px 64px;box-shadow:0 30px 70px rgba(0,0,0,.5)",
  maj: (t, el) => { const n = Math.floor(cl((t - tape) / 1.1) * txt.length), d = Math.floor(cl((t - efface) / .85) * txt.length), c = Math.max(0, n - d); el.querySelector(".st").innerHTML = txt.slice(0, c) + `<span style="border-left:5px solid #e8a94a;margin-left:6px;opacity:${(t * 1.8 % 1) < .6 || (c > 0 && c < txt.length) ? 1 : 0}"></span>`; } });
// liste de tâches, soulignées une à une ; sur = [instants]
const taches = (titre, ts, a, z) => pose(`<div style="font:italic 50px Ga;color:var(--or)">${titre}</div>` + ts.map(x => `<div class="tache">${x[0]}</div>`).join(""), a, z, { css: "left:80px;right:60px;top:140px", maj: (t, el) => ts.forEach((x, i) => { const n = el.children[i + 1]; monte(n, t, x[1] - .1, -70); n.style.setProperty("--k", io((t - x[1] - .35) / .5)); }) });
const piege = (n, html, a, z) => pose(`<div class="no">Piège ${n}</div>${html}`, a, z, { cl: "grand", css: "left:80px;right:60px;top:180px" });
// étapes numérotées ; remonte = instant où la dernière étape prend seule la place (le visage reste visible)
const etapes = (ts, a, z, remonte) => pose(`<div style="font:italic 56px Ga;color:var(--or)">Dès aujourd’hui</div>` + ts.map((x, i) => `<div class="pas"><b>${i + 1}</b><span>${x[0]}</span></div>`).join(""), a, z, { css: "left:80px;right:50px;top:170px", maj: (t, el) => {
  const n = ts.length; ts.forEach((x, i) => monte(el.children[i + 1], t, x[1] - .1, -80));
  if (remonte) { const k = io((t - remonte) / .6); el.dataset.h ??= el.children[n].offsetTop - el.children[1].offsetTop; for (let i = 1; i < n; i++) el.children[i].style.opacity *= 1 - k; el.children[n].style.marginTop = 40 - el.dataset.h * k + "px"; }
} });

let P, S, ph;
function draw(t) {
  P.forEach((p, i) => { const n = P[i + 1], a = p[1], z = n ? n[1] + .6 : DUR + 1, on = t >= a && t < z, el = ph[i]; el.style.visibility = on ? "visible" : "hidden"; if (!on) return;
    const k = i ? io((t - a) / .6) : 1, q = n ? io((t - n[1]) / .6) : 0, u = cl((t - a) / ((n ? n[1] + .6 : DUR) - a)), zz = p[3] * Math.pow(p[4] / p[3], u);
    el.style.clipPath = `inset(${(1 - k) * 100}% 0 0 0)`;
    if (p[6]) { const ep = el.querySelector(".epr"), r = (i % 2 ? 1 : -1) * 1.6; ep.style.transform = `translateY(${(1 - k) * 260 - q * 120}px) rotate(${r * (1 + (1 - k) * 2)}deg)`; ep.querySelector("img").style.transform = `scale(${zz})`; }
    else el.firstChild.style.transform = `translateY(${(1 - k) * 12 - q * 8}%) scale(${zz})`; });
  // auteur, livre, carte de la lettre
  bloc($("intro"), t, -1, T("titre") - .3 + .8, 0);
  $("lv1").style.transform = `perspective(1800px) translateY(${(1 - e(t, -.35, 1)) * 160 - t * 1.5}px) rotateY(${-14 + 11 * e(t, -.2, 1.6) + Math.sin(t * .45) * 5}deg)`;
  const ka = e(t, T("auteur") + .1, .8); $("aut").style.opacity = ka; $("aut").style.transform = `translateX(${(1 - ka) * -90}px)`;
  bloc($("lettre"), t, T("titre") + .75, T("adresse") - .45, 220, -2); $("trait").style.strokeDashoffset = 1 - io((t - T("titre", 2) - .3) / .9);
  E.forEach(x => { if (bloc(x.el, t, x.a, x.z, x.y, x.rot) && x.maj) x.maj(t); });
  // fin
  const F = T("lire"); bloc($("fin"), t, F - .1, DUR + 2, 0);
  $("lv2").style.transform = `perspective(1800px) translateY(${(1 - e(t, F - .1, 1)) * 200}px) rotateY(${Math.sin((t - F) * .5 + 2.2) * 8}deg)`; $("lire").style.opacity = e(t, F + .4);
  { const a = T("abonne") + .35, k = e(t, a, .6), pu = t > a + .9 ? Math.pow(Math.max(0, Math.sin((t - a - .9) * Math.PI * 1.15)), 6) * .05 : 0; $("abo").style.opacity = cl(k * 1.5); $("abo").style.transform = `translateY(${(1 - k) * 90}px) scale(${1 + pu})`; $("cl").style.transform = `rotate(${t > a + .6 ? Math.sin((t - a) * 13) * 14 * Math.exp(-((t - a - .6) % 1.74) * 2.6) : 0}deg)`; }
  monte($("suite"), t, T("suite") - .05); $("cred").style.opacity = .9 * e(t, F + .6);
  // sous-titres (sauf ce qui est déjà écrit en grand)
  let c = "", ct = 0; R.forEach((r, i) => r.blocs.forEach((b, k) => { const z = r.blocs[k + 1] ? r.blocs[k + 1][0] : Math.min(r.fin + .3, R[i + 1] ? R[i + 1].t : 999);
    if (t >= b[0] - .06 && t < z - .06 && !(S.muet[r.cle] || []).includes(k)) { c = b[1]; ct = b[0] - .06; } }));
  $("cap").innerHTML = espaces(c.replace("|", "<br>")); const kc = e(t, ct, .28); $("cap").style.opacity = kc; $("cap").style.transform = `translateY(${(1 - kc) * 26}px)`;
}
(async () => {
  await charge(`reperes/${L}.js`); R = REP.r; Q = Object.fromEntries(R.map(r => [r.cle, r])); DUR = REP.duree;
  await charge(`scenes/${L}.js`); S = scenes(); P = S.photos; S.muet = { titre: [2], suite: [0, 1], lire: [0, 1], ...S.muet };
  $("num").textContent = REP.numero; $("tit").textContent = REP.titre; if (REP.titre.length > 32) $("tit").style.fontSize = "78px"; $("proch").innerHTML = S.prochaine; $("cred").textContent = "Photos : " + S.credits;
  // photo = [fichier, début, cadrage, zoom début, zoom fin, teinte, épreuve ?] ; « épreuve » : tirage papier posé sur la même image floutée
  $("photos").innerHTML = P.map(p => p[6] ? `<div class="ph"><canvas class="fl" width="270" height="480"></canvas><i style="background:${p[5]}"></i><div class="epr"><div><img src="img/${p[0]}.jpg" style="object-position:${p[2]}"></div></div></div>`
    : `<div class="ph"><img src="img/${p[0]}.jpg" style="object-position:${p[2]}"><i style="background:${p[5]}"></i></div>`).join("");
  ph = [...document.querySelectorAll(".ph")];
  await Promise.all([...document.images].map(i => i.decode()));
  ph.forEach(d => { const c = d.querySelector("canvas"); if (!c) return; const i = d.querySelector("img"), x = c.getContext("2d"), s = Math.max(330 / i.naturalWidth, 540 / i.naturalHeight); x.filter = "blur(14px)"; x.drawImage(i, 135 - i.naturalWidth * s / 2, 240 - i.naturalHeight * s / 2, i.naturalWidth * s, i.naturalHeight * s); });
  await Promise.all(["800 20px Fr", "600 20px Fr", "italic 20px Fr", "20px Ga", "600 20px Ga", "italic 20px Ga"].map(f => document.fonts.load(f, "éÉœ")));
  window.seek = draw; draw(0); window.ready = true;
  if (location.hash == "#lire") { const t0 = performance.now(); (function l() { draw(((performance.now() - t0) / 1000) % DUR); requestAnimationFrame(l); })(); }
})();
