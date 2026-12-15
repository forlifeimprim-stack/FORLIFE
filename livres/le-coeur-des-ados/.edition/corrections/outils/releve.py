"""Écrit corrections/releve.md à partir de releve.json produit par corriger.py."""
import json, sys, os
d = json.load(open("corrections/outils/releve.json", encoding="utf-8"))
L = ["# Relevé des corrections : Le cœur des ados", "",
     "Amenan, 15/12/2026. Copies corrigées : `manuscrit/*-corrige.md` (22 fichiers). Les originaux ne sont pas modifiés. Les numéros de ligne sont identiques dans l'original et dans la copie : aucune ligne ajoutée ni supprimée.", "",
     "## Corrections ponctuelles", "",
     "| Fichier | Ligne | Avant | Après | Règle |", "|---|---|---|---|---|"]
for f, n, avant, apres, regle in d["releve"]:
    L.append(f"| {f} | {n} | {avant} | {apres} | {regle} |")
L += ["", "## Corrections typographiques systématiques", "",
      "Appliquées à toutes les lignes par le script `corrections/outils/corriger.py`. Elles ne changent aucun mot. Règle : charte/style.md, section « Ponctuation et espaces ».", "",
      "- apostrophe droite ' remplacée par l'apostrophe typographique ’ ;",
      "- espace fine insécable U+202F après « et avant », ; ! ? (espace ordinaire remplacée, ou ajoutée si absente) ;",
      "- espace insécable U+00A0 avant : ;",
      "- espace insécable U+00A0 entre le nom du livre biblique et le chapitre, et après le numéro d'un livre numéroté, dans les épigraphes et l'annexe.", "",
      "| Fichier | Apostrophes | « | » | ; ! ? | : | Références |", "|---|---|---|---|---|---|---|"]
tot = [0] * 6
for f, c in d["typo"].items():
    v = [c.get("apostrophe", 0), c.get("guillemet ouvrant", 0), c.get("guillemet fermant", 0),
         c.get("point-virgule, exclamation, interrogation", 0), c.get("deux-points", 0), c.get("espace insécable dans les références", 0)]
    tot = [a + b for a, b in zip(tot, v)]
    L.append(f"| {f} | " + " | ".join(map(str, v)) + " |")
L.append("| Total | " + " | ".join(map(str, tot)) + " |")
L += ["", "## Faits non bibliques vérifiés (recherche web du 15/12/2026)", "",
      "| Fichier | Ligne | Fait | Statut | Source consultée |", "|---|---|---|---|---|",
      "| 10-le-pouce-et-l-ecran | 28 | Jonathan Haidt, psychologue américain, *Génération anxieuse* | conforme (titre français, Les Arènes, parution 16/01/2025, trad. Jenny Bussek ; Haidt est psychologue social à l'université de New York) | Livres Hebdo, article du 19/01/2025 |",
      "| 10-le-pouce-et-l-ecran | 28 | « grande reconfiguration » de l'enfance | corrigé en « grand recâblage » (terme de l'édition française) | Livres Hebdo, 19/01/2025 |",
      "| 10-le-pouce-et-l-ecran | 28 | hausse de l'anxiété et de la dépression à partir du début des années 2010 | conforme à la thèse du livre (thèse discutée par d'autres chercheurs : voir suggestions du chapitre 10) | même source |",
      "| 20-que-lire-quand | 36 | Dolto, *Paroles pour adolescents ou le complexe du homard* | corrigé : coautrice Catherine Dolto-Tolitch ajoutée | catalogue Nantilus (université de Nantes) |",
      "| 20-que-lire-quand | 63 | Gary Chapman, *Les langages de l'amour des adolescents* | corrigé : *Les langages d'amour des adolescents* (Farel, 2009) | fiche La Procure |",
      "| 20-que-lire-quand | 64 | Jonathan Haidt, *Génération anxieuse* | conforme | Livres Hebdo |",
      "| 20-que-lire-quand | 68-69 | 116 « Allô, enfants en détresse », gratuit, ministère chargé de la Famille et de l'Enfant | conforme : service national gratuit et confidentiel du ministère de la Femme, de la Famille et de l'Enfant (Direction de la protection de l'enfant) | AIP, article du 26/10/2026 |",
      "| 20-que-lire-quand | 72 | Police secours 110, 111 ou 170 ; SAMU 185 ; sapeurs-pompiers 180 | conforme | Affaires mondiales Canada (page modifiée le 19/03/2026), SPF Affaires étrangères Belgique (10/11/2026), guide du Québec à Abidjan (février 2025), France Diplomatie (15/09/2026 : 110 et 185) |",
      "| 11-l-amour-en-solde | 25 | « des milliers de jeunes filles ivoiriennes tombent enceintes en cours de scolarité » chaque année | conforme (4 481 cas recensés de septembre 2024 à juin 2025 ; plus de 3 500 en 2023) | Burkina24 et APA News, 2025 |",
      "", "## Renvois internes vérifiés", "",
      "Chaque fin de chapitre annonce le suivant ; toutes les annonces correspondent au chapitre réel (1 vers 2 « émotions », 2 vers 3 « qui suis-je », 3 vers 4 « la soif de Dieu », 4 vers la deuxième partie, 5 vers 6 « disputes », 6 vers 7 « l'enfant parfait, les rêves des parents », 7 vers 8 « hypocrisie », 8 vers 9 « blessures secrètes », 9 vers la troisième partie, 10 vers 11 « l'amour », 11 vers 12 « l'argent facile », 12 vers 13 « la loi de la bande et le culte du paraître », 13 vers 14 « une histoire que tout le monde croit connaître », 14 vers 15 « des jeunes restés debout », 15 vers 16 à 18 « voir, écouter, agir ; corriger ; demander pardon ; une communauté », 16 vers 17 « discipline », 17 vers 18 « tout un village », 18 vers l'épilogue « deux lettres »).",
      "Renvois en arrière contrôlés : Éli « rencontré avec le petit Samuel » (chap. 5 vers 4), Joseph « rencontré plus tôt » (chap. 11 vers 7), Joseph « croisé plusieurs fois » (chap. 15 vers 7 et 11), « le garçon accusé à tort » (chap. 17, même chapitre), « Nous avons parlé du fils prodigue » (chap. 17 vers 14), « Nous en reparlerons » (chap. 10 vers 11), « Nous en parlerons dans le chapitre suivant » (chap. 16 vers 17), « à la fin de ce livre… des endroits où l'on peut t'écouter » (chap. 2 et 9 vers l'annexe, qui contient bien le 116 et les numéros d'urgence), lettre du prologue retrouvée dans l'épilogue (cahier de mathématiques, porte, « quoi ? »).",
      "Malachie 3.24 : numérotation française, cohérente dans l'épigraphe de la cinquième partie, au chapitre 17 et dans l'annexe.",
      "Deux points de cohérence restent ouverts : questions Q7 et Q8."]
open(os.path.join(sys.argv[1], "releve.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
