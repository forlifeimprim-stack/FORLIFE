// Lettre 3 : le rêve de Didier, le mur devant David, les portes fermées d'Elisée.
function scenes() {
  perso("Didier", "18 ans, personnage du livre", T("didier"), T("plan") - .4);
  grand([["« Mon fils sera<br>ingénieur. »"]], T("plan", 1) - .1, T("coud") - .5, { top: 170, taille: 112 });
  grand([["Lui, il coud."]], T("coud") + .3, T("coud", 2) - .2, { top: 240, taille: 130, droit: 1 });
  // le bulletin, avec le doigt du père sur une seule ligne
  pose(`<div style="font:600 58px Fr;text-align:center;padding-top:56px">Bulletin du trimestre</div>` + ["Français", "Physique", "Mathématiques", "Anglais"].map((m, i) => `<div class="li" style="top:${190 + i * 128}px;display:flex;justify-content:space-between;align-items:center;font:${i == 2 ? "800 58px Fr" : "52px Ga"};${i == 2 ? "" : "color:rgba(42,47,64,.45)"}"><span>${m}</span><span>${i == 2 ? '<span class="nt">8/20</span>' : '<svg width="120" height="40"><path d="M6 26 q14 -26 28 -4 t28 0 t26 -6 t24 6" fill="none" stroke="rgba(42,47,64,.35)" stroke-width="5" stroke-linecap="round"/></svg>'}</span></div>`).join("") + `<svg class="a" style="left:32px;top:436px" width="816" height="130"><rect x="6" y="6" width="804" height="112" rx="56" fill="none" stroke="#c4541f" stroke-width="8" pathLength="1" stroke-dasharray="1" class="cer"/></svg>`,
    T("diner", 1) - .2, T("machine") - .45, { cl: "pap", css: "left:100px;top:380px;width:880px;height:780px", y: 170, rot: -2, maj: (t, el) => { el.querySelector(".cer").style.strokeDashoffset = 1 - io((t - T("bulletin") - .7) / .9); el.querySelector(".nt").style.opacity = e(t, T("bulletin", 2) - .1, .3); } });
  grand([["« C’est ta machine<br>qui va te nourrir ? »"]], T("machine") - .1, T("tait") - .5, { top: 170, taille: 96 });
  perso("Goliath", "le géant devant David", T("mur", 1) - .1, T("frere") - .4);
  grand([["« Je connais<br>ton orgueil. »", T("frere", 1) - .1], ligne("Son grand frère, 1 Samuel 17:28", T("frere", 1) + .4)], T("frere", 1) - .15, T("roi") - .4, { top: 260, taille: 124 });
  grand([["« Tu es<br>un enfant. »", T("roi", 1) - .1], ligne("Le roi Saül, 1 Samuel 17:33", T("roi", 1) + .4)], T("roi", 1) - .15, T("ailleurs") - .4, { top: 260, taille: 124 });
  // l'auteur, qui a connu la même chose
  pose(`<img src="img/auteur.png" style="width:470px;height:470px;border-radius:50%;border:10px solid var(--or)"><div style="font:600 76px/1.1 Fr;margin-top:40px">Kouadio Koffi Elisée</div><div class="sous" style="font-size:52px">l’auteur du livre</div>`, T("elisee") - .15, T("pilote") - .45, { cl: "sc", css: "top:330px", y: 120 });
  taches("Les rêves d’Elisée", [["Pilote", T("pilote")], ["Journaliste", T("pilote", 1)]], T("pilote") - .1, T("portes") - .45);
  pose(`<img src="img/auteur.png" style="width:470px;height:470px;border-radius:50%;border:10px solid var(--or)"><div style="font:600 70px/1.15 Fr;margin-top:40px">Un autre chemin,<br>et son vrai métier</div>`, T("releve", 2) - .15, T("voila") - .5, { cl: "sc", css: "top:330px", y: 120 });
  grand([["On peut voir<br>son rêve se noyer", T("noyer") - .1], ["et ne pas se noyer<br>avec lui.", T("noyer", 1) - .1, "color:var(--or);margin-top:30px"]], T("noyer") - .15, T("porte") - .45, { top: 170, taille: 96, droit: 1 });
  grand([["Le pas que tu fais<br>maintenant"]], T("porte", 2) - .1, T("pieges") - .5, { top: 120, taille: 90, droit: 1 });
  piege(1, "T’enfermer", T("piege1") - .05, T("second") - .35);
  piege(2, "Fuir", T("piege2") - .05, T("faire") - .45);
  etapes([["Regarde ce qui<br>reste ouvert", T("un")], ["Garde ton don<br>vivant", T("deux")], ["Parle à tes parents,<br>sans colère", T("trois")]], T("faire") - .05, T("parole") - .5, T("aide") - .3);
  grand([["« Ne dis pas :<br>Je suis un enfant.", T("verset") - .1], ["Ne les crains point,", T("verset", 1) - .1, "margin-top:20px"], ["car je suis avec toi. »", T("verset", 2) - .1, "color:var(--or);margin-top:20px"], ligne("Jérémie 1:7-8 (extraits)", T("verset", 2) + .5)], T("verset") - .15, T("lire") - .45, { top: 1110, taille: 92 });
  return {
    photos: [["priere-flou", -1, "50% 40%", 1.1, 1.25, N(.55)],
    ["trottoir", T("adresse") - .35, "50% 40%", 1.02, 1.12, N(.2)],
    ["couture", T("didier") - .35, "50% 60%", 1.02, 1.14, N(.05)],
    ["trottoir", T("plan") - .35, "50% 40%", 1.15, 1.25, N(.42)],
    ["couture", T("coud") - .35, "50% 70%", 1.2, 1.32, N(.1)],
    ["tissu", T("coud", 2) - .3, "40% 50%", 1.02, 1.14, N(.35), 1],
    ["robe", T("robe") - .35, "50% 50%", 1.02, 1.14, N(.35), 1],
    ["fete", T("robe", 3) - .3, "62% 50%", 1.02, 1.12, N(.12)],
    ["priere-flou", T("diner") - .35, "50% 40%", 1.1, 1.25, N(.5)],
    ["machine", T("machine") - .35, "50% 50%", 1.02, 1.16, N(.5), 1],
    ["front", T("tait") - .35, "45% 40%", 1.02, 1.14, N(.25)],
    ["tel", T("tait", 2) - .35, "50% 60%", 1.04, 1.16, N(.18)],
    ["berger", T("mur") - .4, "34% 50%", 1.02, 1.1, N(.15)],
    ["armure", T("mur", 1) - .35, "50% 20%", 1.02, 1.12, N(.38)],
    ["berger", T("frere") - .35, "34% 50%", 1.2, 1.3, N(.45)],
    ["armure", T("roi") - .35, "50% 10%", 1.25, 1.34, N(.62)],
    ["berger", T("ailleurs") - .35, "34% 50%", 1.02, 1.12, N(.2)],
    ["chemin", T("ailleurs", 2) - .35, "50% 60%", 1.02, 1.16, N(.2)],
    ["nuit2", T("elisee") - .4, "50% 50%", 1.02, 1.08, N(.45)],
    ["avion", T("pilote") - .35, "50% 50%", 1.02, 1.1, N(.4), 1],
    ["micro", T("pilote", 1) - .3, "65% 50%", 1.02, 1.1, N(.5), 1],
    ["cadenas", T("portes") - .35, "60% 50%", 1.02, 1.16, N(.5), 1],
    ["lac", T("portes", 1) - .35, "50% 45%", 1.04, 1.14, N(.25)],
    ["chemin", T("releve") - .35, "50% 60%", 1.1, 1.25, N(.22)],
    ["nuit2", T("releve", 2) - .35, "50% 50%", 1.1, 1.18, N(.45)],
    ["arbre", T("voila") - .4, "46% 50%", 1.02, 1.1, N(.25)],
    ["chemin", T("noyer") - .35, "50% 60%", 1.02, 1.14, N(.42)],
    ["cadenas", T("porte") - .35, "60% 50%", 1.1, 1.2, N(.5), 1],
    ["soleil", T("porte", 1) - .35, "70% 40%", 1.02, 1.12, N(.25)],
    ["cadenas", T("pieges") - .4, "60% 50%", 1.1, 1.3, N(.55), 1],
    ["tel", T("second") - .35, "50% 60%", 1.1, 1.24, N(.35)],
    ["chemin", T("faire") - .35, "50% 60%", 1.02, 1.18, N(.45)],
    ["couture", T("deux") - .35, "50% 80%", 1.02, 1.14, N(.35)],
    ["banc", T("trois") - .35, "80% 70%", 1.02, 1.1, N(.3)],
    ["ecoute", T("aide", 1) - .3, "52% 50%", 1.02, 1.12, N(.25)],
    ["soleil", T("parole") - .35, "70% 40%", 1.02, 1.12, N(.25)],
    ["priere-flou", T("lire") - .35, "50% 40%", 1.1, 1.22, N(.55)]],
    muet: { plan: [1], coud: [0, 1], machine: [0], frere: [1], roi: [1], noyer: [0, 1], porte: [2], verset: [0, 1, 2] },
    prochaine: "À toi qui étouffes<br>dans l’armure des autres",
    credits: "Freepik / Magnific ; A. Vargas, A. Buzas, Gloria, A Yee, T. Quine, E. Fujikawa Nes, mario, donvix, Rich (Flickr, CC BY 2.0, recadrées)",
  };
}
