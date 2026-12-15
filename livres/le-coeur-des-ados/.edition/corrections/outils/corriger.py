"""Produit les copies -corrige.md et le relevé ; les originaux ne sont jamais réécrits."""
import re, glob, os, json, sys

DOSSIER = sys.argv[1]
NNBSP, NBSP = " ", " "

CORRECTIONS = [
    ("02-les-emotions-en-tempete.md", "« tu veux nous faire honte ? ».", "« tu veux nous faire honte ? »",
     "Ponctuation : pas de point final après une citation close par un point d'interrogation"),
    ("02-les-emotions-en-tempete.md", "« qu'est-ce que je ressens ? ». C'est « qui suis-je ? ».", "« qu'est-ce que je ressens ? » C'est « qui suis-je ? »",
     "Ponctuation : pas de point final après une citation close par un point d'interrogation (deux occurrences)"),
    ("10-le-pouce-et-l-ecran.md", "Il parle d'une « grande reconfiguration » de l'enfance", "Il parle d'un « grand recâblage » de l'enfance",
     "Fait vérifié : la traduction française (Génération anxieuse, Les Arènes, janvier 2025, trad. Jenny Bussek) emploie « Grand Recâblage de l'enfance » (Livres Hebdo, 19/01/2025)"),
    ("10-le-pouce-et-l-ecran.md", "Les forfaits internet", "Les forfaits Internet",
     "Cohérence : « Internet » avec majuscule partout ailleurs dans le livre (prologue, chap. 4, chap. 10)"),
    ("13-la-loi-de-la-bande.md", "aller régler ses comptes au garçon", "aller régler son compte au garçon",
     "Locution : « régler son compte à quelqu'un » (régler ses comptes = solder des dettes)"),
    ("15-debout-au-milieu-de-babylone.md", "une jeune juive orpheline", "une jeune Juive orpheline",
     "Majuscule au nom de peuple employé comme nom (cf. « un jeune Juif », chap. 14)"),
    ("16-voir-ecouter-agir.md", "« qu'est-ce qui était difficile cette semaine ? ».", "« qu'est-ce qui était difficile cette semaine ? »",
     "Ponctuation : pas de point final après une citation close par un point d'interrogation"),
    ("20-que-lire-quand.md", "Ésaïe 40.28-31 · Matthieu 11.28-30 · Galates 6.9 · Néhémie 4.9", "Ésaïe 40.28-31 · Matthieu 11.28-30 · Galates 6.9 · Néhémie 4.3",
     "Référence : numérotation française (NFC, BFC) ; « nous avons prié notre Dieu… une garde jour et nuit » est Néhémie 4.3 (4.9 chez Segond), vérifié sur la BFC (bible.com, version 63)"),
    ("20-que-lire-quand.md", "Françoise Dolto, *Paroles pour adolescents ou le complexe du homard*.", "Françoise Dolto et Catherine Dolto-Tolitch, *Paroles pour adolescents ou le complexe du homard*.",
     "Fait vérifié : livre cosigné par Françoise Dolto et Catherine Dolto-Tolitch, avec la collaboration de Colette Percheminier (© 1989, rééd. Librairie générale française 1992 ; catalogue Nantilus, université de Nantes)"),
    ("20-que-lire-quand.md", "Gary Chapman, *Les langages de l'amour des adolescents*.", "Gary Chapman, *Les langages d'amour des adolescents*.",
     "Fait vérifié : titre français exact « Les langages d'amour des adolescents » (Farel, 2009 ; fiche La Procure)"),
]

def typographie(ligne, compte):
    l = ligne
    n = l.count("'"); l = l.replace("'", "’"); compte["apostrophe"] = compte.get("apostrophe", 0) + n
    for motif, rempl, cle in [
        (r"«[   ]*", "«" + NNBSP, "guillemet ouvrant"),
        (r"(?<=\S)[   ]*»", NNBSP + "»", "guillemet fermant"),
        (r"(?<=\S)[   ]*([;!?])", NNBSP + r"\1", "point-virgule, exclamation, interrogation"),
        (r"(?<=\S)[   ]*:", NBSP + ":", "deux-points"),
    ]:
        avant = l
        l = re.sub(motif, rempl, l)
        if l != avant:
            compte[cle] = compte.get(cle, 0) + len(re.findall(motif, avant))
    return l

def insecables_references(ligne):
    # références d'annexe et d'épigraphe : le livre et son numéro ne doivent pas être séparés en fin de ligne
    ligne = re.sub(r"\b([123]) (?=[A-ZÉ])", r"\1" + NBSP, ligne)
    return re.sub(r"([A-ZÉ][a-zéèëï]+) (?=\d)", r"\1" + NBSP, ligne)

releve, typo = [], {}
for chemin in sorted(glob.glob(os.path.join(DOSSIER, "*.md"))):
    nom = os.path.basename(chemin)
    if nom.endswith("-corrige.md"):
        continue
    lignes = open(chemin, encoding="utf-8").read().split("\n")
    for f, avant, apres, regle in CORRECTIONS:
        if f != nom:
            continue
        trouvees = [i for i, l in enumerate(lignes) if avant in l]
        assert len(trouvees) == 1 and lignes[trouvees[0]].count(avant) == 1, (nom, avant)
        i = trouvees[0]
        lignes[i] = lignes[i].replace(avant, apres)
        releve.append((nom, i + 1, avant, apres, regle))
    compte = {}
    sortie = []
    for i, l in enumerate(lignes):
        l2 = typographie(l, compte)
        est_reference = (nom.startswith("20-") and "·" in l) or re.fullmatch(r"\*[1-3]? ?[A-ZÉ][a-zéèëï]+ \d+\.\d+(-\d+)?\*", l)
        if est_reference:
            avant = l2
            l2 = insecables_references(l2)
            if l2 != avant:
                compte["espace insécable dans les références"] = compte.get("espace insécable dans les références", 0) + 1
        sortie.append(l2)
    typo[nom] = compte
    open(chemin[:-3] + "-corrige.md", "w", encoding="utf-8").write("\n".join(sortie))

json.dump({"releve": releve, "typo": typo}, open("corrections/outils/releve.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(releve), "corrections ponctuelles ;", sum(len(v) for v in typo.values()), "catégories typo")
