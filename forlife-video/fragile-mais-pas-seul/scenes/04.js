// Lettre 4 : le rôle d'Ismaël, l'armure de Saül, ce qu'on est vraiment.
function scenes() {
  perso("Ismaël", "19 ans, personnage du livre", T("ismael"), T("pere") - .4);
  grand([["« Mon fils entrera<br>dans la police. »"]], T("pere", 1) - .1, T("nuit") - .5, { top: 170, taille: 104 });
  grand([["Il est lui."]], T("lui", 1) - .1, T("reseaux") - .5, { top: 210, taille: 140, droit: 1 });
  grand([["Empruntée."]], T("reseaux", 3) + .3, T("samedi") - .5, { top: 210, taille: 130, droit: 1 });
  grand([["« Ça, c’est du travail<br>de professionnel ! »"]], T("gateau", 2) - .1, T("ouvre") - .45, { top: 190, taille: 96 });
  grand([["« Mon fils sera<br>commissaire. »"]], T("commissaire", 1) - .1, T("commissaire", 2) - .35, { top: 380, taille: 116 });
  grand([["Applaudi pour<br>ce qu’il n’est pas", T("applaudit") - .1], ["Invisible pour<br>ce qu’il est", T("applaudit", 1) - .1, "color:var(--or);margin-top:44px"]], T("applaudit") - .15, T("soir") - .5, { top: 200, taille: 100, droit: 1 });
  perso("David", "habillé avec l’armure du roi", T("david") - .1, T("saul") - .4);
  grand([["« Je ne puis pas<br>marcher avec<br>cette armure. »", T("armure", 1) - .1], ligne("1 Samuel 17:39", T("armure", 1) + .6)], T("armure", 1) - .15, T("pierres") - .45, { top: 260, taille: 112 });
  taches("Ses armes à lui", [["Son bâton", T("pierres")], ["Sa fronde", T("pierres") + 1], ["Cinq pierres", T("pierres", 1)]], T("pierres") - .1, T("force") - .4);
  grand([["Dieu te connaît,", T("connait") - .1], ["toi, sous ton armure.", T("connait", 1) - .1, "color:var(--or)"]], T("connait") - .15, T("pieges") - .5, { top: 160, taille: 84, droit: 1 });
  piege(1, "Mentir sur ta vie<br>pour être applaudi", T("piege1") - .05, T("second") - .35);
  piege(2, "Tout rejeter", T("piege2") - .05, T("faire") - .45);
  etapes([["Cherche tes<br>cinq pierres", T("un")], ["Rends ce qui n’est<br>pas à toi", T("deux")], ["Parle, avec respect", T("trois")]], T("faire") - .05, T("part") - .45);
  grand([["« Papa, c’est moi<br>qui l’ai fait. »"]], T("part", 2) - .1, T("bravo") - .4, { top: 190, taille: 104 });
  grand([["« Avant que je t’eusse<br>formé dans le ventre<br>de ta mère,", T("verset") - .1], ["je te connaissais. »", T("verset", 1) - .1, "color:var(--or);margin-top:20px;font-size:100px"], ligne("Jérémie 1:5", T("verset", 1) + .5)], T("verset") - .15, T("lire") - .45, { top: 1110, taille: 84 });
  return {
    photos: [["priere-flou", -1, "50% 40%", 1.1, 1.25, N(.55)],
    ["josue", T("adresse") - .35, "50% 30%", 1.02, 1.1, N(.28)],
    ["lac", T("ismael") - .35, "50% 45%", 1.02, 1.12, N(.12)],
    ["trottoir", T("pere") - .35, "50% 40%", 1.02, 1.14, N(.58)],
    ["pate", T("nuit") - .35, "50% 50%", 1.02, 1.14, N(.4), 1],
    ["gateau2", T("nuit", 2) - .3, "50% 50%", 1.02, 1.14, N(.15)],
    ["four", T("lui") - .35, "50% 50%", 1.02, 1.12, N(.4), 1],
    ["tel", T("reseaux") - .35, "50% 60%", 1.04, 1.16, N(.15)],
    ["montre", T("reseaux", 2) - .3, "50% 50%", 1.02, 1.16, N(.45), 1],
    ["mariage", T("samedi") - .35, "52% 50%", 1.02, 1.14, N(.12)],
    ["gateau", T("gateau") - .35, "50% 50%", 1.02, 1.16, N(.35), 1],
    ["lac", T("ouvre") - .35, "50% 30%", 1.35, 1.48, N(.2)],
    ["mariage", T("commissaire") - .35, "75% 50%", 1.1, 1.18, N(.6)],
    ["lac", T("commissaire", 2) - .3, "50% 30%", 1.5, 1.6, N(.3)],
    ["tambours", T("applaudit") - .35, "70% 50%", 1.02, 1.12, N(.62)],
    ["front", T("soir") - .35, "45% 40%", 1.02, 1.16, N(.32)],
    ["berger", T("david") - .4, "34% 50%", 1.02, 1.12, N(.15)],
    ["armure", T("saul") - .35, "50% 20%", 1.02, 1.12, N(.12)],
    ["cuirasse", T("saul", 1) - .3, "50% 50%", 1.02, 1.14, N(.4), 1],
    ["armure", T("armure") - .35, "50% 10%", 1.25, 1.36, N(.58)],
    ["pierres", T("pierres") - .35, "50% 50%", 1.02, 1.12, N(.5)],
    ["berger", T("force") - .35, "34% 50%", 1.1, 1.24, N(.2)],
    ["arbre", T("voila") - .4, "46% 50%", 1.02, 1.1, N(.25)],
    ["soleil", T("connait") - .35, "70% 40%", 1.02, 1.12, N(.35)],
    ["tel", T("pieges") - .4, "50% 60%", 1.1, 1.24, N(.35)],
    ["josue", T("second") - .35, "50% 30%", 1.02, 1.12, N(.42)],
    ["pierres", T("faire") - .35, "40% 50%", 1.02, 1.14, N(.55)],
    ["montre", T("deux") - .35, "50% 50%", 1.3, 1.42, N(.72)],
    ["banc", T("trois") - .35, "80% 70%", 1.02, 1.1, N(.35)],
    ["gateau", T("part") - .35, "50% 80%", 1.4, 1.6, N(.35), 1],
    ["four", T("bravo", 1) - .35, "50% 50%", 1.02, 1.16, N(.4), 1],
    ["lac", T("parole") - .35, "50% 45%", 1.02, 1.1, N(.2)],
    ["priere-flou", T("lire") - .35, "50% 40%", 1.1, 1.22, N(.55)]],
    muet: { pere: [1], lui: [1], gateau: [2], commissaire: [1], applaudit: [0, 1], armure: [1], connait: [0, 1], part: [2], verset: [0, 1] },
    prochaine: "À toi qui as<br>un géant en face",
    credits: "Freepik / Magnific ; T. van de Weerd, cplbasilisk, E. Quevedo, USAG Humphreys, R. Karthik, T. Quine, Son of Groucho, R. Ricks (Flickr, CC BY 2.0, recadrées)",
  };
}
