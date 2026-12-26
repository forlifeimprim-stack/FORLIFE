// Lettre 2 : la nuit d'Awa, les nuits de David, Dieu qui veille.
function scenes() {
  perso("Awa", "19 ans, personnage du livre", T("awa"), T("mere") - .4);
  heure("2 h", "les comprimés", T("h2") - .1, T("h3") - .45);
  heure("3 h", "aider sa mère à se tourner", T("h3") - .1, T("h4") - .45);
  heure("4 h 30", "debout", T("h4") - .1, T("h4", 2) - .4);
  taches("Awa, avant l’école", [["L’eau", T("h4", 2)], ["La bouillie", T("h4", 3)], ["Le petit frère", T("h4", 4)]], T("h4", 2) - .1, T("bac") - .45);
  grand([["« Pardon, ma fille.", T("pardon", 1) - .1], ["Je suis devenue<br>ta charge. »", T("pardon", 2) - .1, "margin-top:34px"]], T("pardon", 1) - .15, T("pleure") - .45, { top: 330, taille: 108 });
  grand([["« Tu as changé. »"]], T("eglise", 1) - .1, T("soir") - .5, { top: 420, taille: 124 });
  message("Message à une amie", "Je suis fatiguée.", T("statut") - .6, T("statut"), T("statut", 1) - .05, T("david") - .5);
  perso("David", "berger, seul la nuit", T("david", 1) - .1, T("lion") - .4);
  grand([["Dieu, lui,", T("vu") - .1], ["avait tout vu.", T("vu", 1) - .1, "color:var(--or)"]], T("vu") - .15, T("voila") - .5, { top: 420, taille: 130 });
  grand([["« Celui qui te garde<br>ne sommeillera point. »", T("veille", 1) - .1], ligne("Psaume 121:3", T("veille", 1) + .6)], T("veille", 1) - .15, T("dormir") - .45, { top: 320, taille: 104 });
  grand([["Tu as le droit<br>de dormir."]], T("dormir") - .05, T("pieges") - .5, { top: 240, taille: 124, droit: 1 });
  piege(1, "Tout porter seul", T("piege1") - .05, T("second") - .35);
  piege(2, "La fausse aide", T("piege2") - .05, T("faire") - .45);
  etapes([["Nomme ton lion", T("un")], ["Parle à un adulte<br>de confiance", T("deux", 1)], ["Laisse les autres<br>porter avec toi", T("trois")]], T("faire") - .05, T("victoires") - .5, T("deux", 2) > 0 && T("trois") - .3);
  grand([["Une nuit<br>traversée", T("victoires", 1) - .1], ["=", T("victoires", 2) - .2, "font-size:90px;color:var(--or)"], ["une brebis<br>sauvée", T("victoires", 2) - .1, "color:var(--or)"]], T("victoires", 1) - .15, T("parole") - .45, { top: 190, taille: 112, droit: 1 });
  grand([["« Venez à moi,", T("verset") - .1], ["vous tous qui êtes<br>fatigués et chargés,", T("verset", 1) - .1, "font-size:84px;margin-top:22px"], ["et je vous donnerai<br>du repos. »", T("verset", 2) - .1, "color:var(--or);margin-top:22px"], ligne("Matthieu 11:28", T("verset", 2) + .5)], T("verset") - .15, T("lire") - .45, { top: 1080, taille: 100 });
  return {
    photos: [["priere-flou", -1, "50% 40%", 1.1, 1.25, N(.55)],
    ["nuit2", T("adresse") - .35, "50% 50%", 1.02, 1.12, N(.25)],
    ["awa", T("awa") - .35, "50% 30%", 1.02, 1.1, N(.12)],
    ["main", T("mere") - .35, "40% 50%", 1.02, 1.12, N(.25)],
    ["nuit", T("mere", 1) - .3, "50% 60%", 1.02, 1.14, N(.1)],
    ["awa", T("tient") - .35, "50% 25%", 1.3, 1.42, N(.35)],
    ["comprimes", T("h2") - .35, "50% 50%", 1.02, 1.12, N(.45), 1],
    ["main", T("h3") - .35, "42% 60%", 1.25, 1.38, N(.4)],
    ["nuit2", T("h4") - .35, "50% 80%", 1.02, 1.12, N(.2)],
    ["priere-flou", T("h4", 2) - .35, "50% 40%", 1.1, 1.2, N(.45)],
    ["lampe", T("bac") - .35, "56% 50%", 1.02, 1.12, N(.12)],
    ["main", T("pardon") - .35, "36% 50%", 1.1, 1.2, N(.62)],
    ["awa", T("pleure") - .35, "50% 25%", 1.45, 1.6, N(.15)],
    ["priere-flou", T("eglise") - .35, "50% 40%", 1.1, 1.22, N(.5)],
    ["tel", T("soir") - .35, "50% 60%", 1.04, 1.18, N(.2)],
    ["berger", T("david") - .4, "34% 50%", 1.02, 1.14, N(.15)],
    ["brebis", T("david", 2) - .3, "60% 60%", 1.02, 1.12, N(.3)],
    ["lion", T("lion") - .35, "50% 30%", 1.02, 1.12, N(.35), 1],
    ["berger", T("lion", 1) - .3, "34% 50%", 1.25, 1.4, N(.3)],
    ["lion", T("courait") - .35, "42% 40%", 1.25, 1.45, N(.25)],
    ["brebis", T("courait", 1) - .3, "60% 60%", 1.25, 1.4, N(.15)],
    ["arbre", T("matin") - .35, "74% 50%", 1.02, 1.14, N(.2)],
    ["nuit", T("vu") - .4, "50% 40%", 1.1, 1.25, N(.25)],
    ["arbre", T("voila") - .4, "46% 50%", 1.02, 1.1, N(.25)],
    ["awa", T("ingrat") - .35, "50% 30%", 1.08, 1.2, N(.22)],
    ["nuit", T("veille") - .35, "50% 50%", 1.05, 1.22, N(.35)],
    ["nuit2", T("dormir") - .35, "50% 60%", 1.02, 1.16, N(.3)],
    ["bac", T("pieges") - .4, "54% 50%", 1.02, 1.16, N(.32)],
    ["comprimes", T("second") - .35, "50% 50%", 1.05, 1.18, N(.5), 1],
    ["lion", T("piege2", 3) - .3, "50% 40%", 1.1, 1.25, N(.4)],
    ["chemin", T("faire") - .35, "50% 60%", 1.02, 1.18, N(.45)],
    ["main", T("deux", 2) - .3, "42% 55%", 1.05, 1.16, N(.5)],
    ["banc", T("trois") - .35, "80% 70%", 1.02, 1.12, N(.3)],
    ["brebis", T("victoires") - .35, "60% 60%", 1.02, 1.14, N(.42)],
    ["soleil", T("parole") - .35, "70% 40%", 1.02, 1.12, N(.25)],
    ["priere-flou", T("lire") - .35, "50% 40%", 1.1, 1.22, N(.55)]],
    muet: { pardon: [1, 2], eglise: [1], statut: [0], vu: [0, 1], veille: [1], dormir: [0], victoires: [1, 2], verset: [0, 1, 2] },
    prochaine: "À toi dont on a noyé<br>les rêves",
    credits: "Freepik / Magnific ; Ralph Daily, Hovenweep N. M., Rich, National Assembly for Wales (Flickr, CC BY 2.0, recadrées)",
  };
}
