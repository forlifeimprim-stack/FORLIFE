"""Reconstitue le texte structuré du livre (HTML) à partir des pages pré-nettoyées (brut/pages.json)
et des positions de listes (brut/positions-*.json) : paragraphes, titres, encadrés, prières,
citations, listes, tableaux et plan du cas pratique, typographie française."""
import html, json, pathlib, re

EDITION = pathlib.Path(__file__).resolve().parent.parent
BRUT = EDITION / "manuscrit" / "brut"
PAGES = {int(k): v for k, v in json.load((BRUT / "pages.json").open()).items()}
POSITIONS = {}
for fichier in sorted(BRUT.glob("positions-*.json")):
    POSITIONS.update({int(k): v for k, v in json.load(fichier.open()).items()})
# Listes à cheval sur deux pages que la relecture des positions n'avait pas couvertes :
# le début reste en bas de la page N, la suite repoussée en bas de la page N+1 remonte en tête.
POSITIONS.update({
    50: {"en_place": [[19, 21]], "deplacements": []},
    239: {"en_place": [[22, 25]], "deplacements": []},
    240: {"en_place": [], "deplacements": [{"debut": 22, "fin": 25, "apres": -1}]},
    258: {"en_place": [[18, 26]], "deplacements": []},
    259: {"en_place": [], "deplacements": [{"debut": 26, "fin": 26, "apres": -1}]},
    266: {"en_place": [], "deplacements": [{"debut": 23, "fin": 26, "apres": -1}]},
})
ORDRE = list(range(5, 13)) + list(range(15, 352))
REPERE = "\u2063"

TITRES = {
    "Introduction": "La prière, souffle de la vie spirituelle",
    "Partie I": "Poser les fondements d’une vie de prière",
    "Chapitre 1": "Quand la prière devient une corvée",
    "Chapitre 2": "Comprendre ce qu’est vraiment prier",
    "Chapitre 3": "Le cœur de celui qui prie",
    "Partie II": "Apprendre à grandir dans la prière",
    "Chapitre 4": "Créer une discipline aimante",
    "Chapitre 5": "Le Saint-Esprit, partenaire et enseignant",
    "Chapitre 6": "La Parole de Dieu, carburant de la prière",
    "Partie III": "Découvrir les dimensions profondes de la prière",
    "Chapitre 7": "La prière de puissance et d’autorité",
    "Chapitre 8": "La prière d’intercession\u00a0: porter les fardeaux des autres",
    "Chapitre 9": "La prière d’écoute et de contemplation",
    "Partie IV": "Construire une vie nourrie de prière",
    "Chapitre 10": "La prière comme style de vie",
    "Chapitre 11": "Les fruits d’une vie de prière",
    "Cas pratique": "Une heure dans le tabernacle",
    "Conclusion": "De la graine à la flamme",
    "Annexe 1": "Parcours de prière et de méditation sur 30 jours",
    "Annexe 2": "Modèles de prières inspirés des Écritures",
    "Annexe 3": "Prières pour le matin et le soir",
    "Annexe 4": "Orientations pour l’intercession",
    "Annexe 5": "Journal personnel de prière",
}

EXO = "E X E R C I C E P R A T I Q U E \u00a0 : "
ENCADRES = {  # étiquette espacée -> (classe, libellé, titre, ligne espacée suivante à absorber)
    "P R I È R E": ("priere", "Prière", None, None),
    "P R I È R E D ’ O U V E R T U R E": ("priere", "Prière d’ouverture", None, None),
    "M O D È L E D E P R I È R E": ("priere modele", "Modèle de prière", None, None),
    "P O U R M É D I T E R": ("encadre mediter", "Pour méditer", None, None),
    "E X E R C I C E P R A T I Q U E": ("encadre exercice", "Exercice pratique", None, None),
    EXO + "P R I E R A V E C L’ A I D E D U": ("encadre exercice", "Exercice pratique", "Prier avec l’aide du Saint-Esprit", "S A I N T - E S P R I T"),
    EXO + "S E P T J O U R S D E P R I È R E": ("encadre exercice", "Exercice pratique", "Sept jours de prière avec les Écritures", "A V E C L E S É C R I T U R E S"),
    EXO + "É V A L U E R L E S F R U I T S D E": ("encadre exercice", "Exercice pratique", "Évaluer les fruits de sa vie de prière", "S A V I E D E P R I È R E"),
    EXO + "M O N H O R A I R E D ’ A M O U R": ("encadre exercice", "Exercice pratique", "Mon horaire d’amour", None),
    EXO + "R E S P I R E R D I E U": ("encadre exercice", "Exercice pratique", "Respirer Dieu", None),
    "P R I È R E F I N A L E \u00a0 : S E I G N E U R , R E N D S - M O I": ("priere finale", "Prière finale", "Seigneur, rends-moi fidèle jusqu’à brûler pour Toi", "F I D È L E J U S Q U ’ À B R Û L E R P O U R T O I"),
}
RUBRIQUES = {"Méditation", "Prière", "Orientation de prière", "Orientation pour la prière", "Déclaration de foi",
             "Action du jour", "Ce que dit l’Écriture", "Ce que tu fais pendant ce temps", "Modèle de page",
             "Ce que cela signifie en Christ", "Sujets"}
MOTIF_TITRE = re.compile(r"(\d+\. [A-ZÀ-ÝÉ]|(Jour|Semaine) \d+ ?: |(Lundi|Mardi|Mercredi|Jeudi|Vendredi|Samedi|Dimanche) ?: |Lecture biblique|Versets? d’appui)")
REFERENCE = re.compile(r"(Lecture biblique|Versets? d’appui|Texte biblique)\s*\u00a0?:")
FIN_PHRASE = re.compile(r"[.!?…;:][»)\]\s\u00a0\u202f]*$")
FIN_ELEMENT = re.compile(r"[.!?…;][»)\]\s\u00a0\u202f]*$")
ESPACEE = re.compile(r"(?:\S ){2,}\S")


def longueur(ligne):
    return len(ligne.split(REPERE)[-1])


def lettres_espacees(ligne):
    """« C H A P I T R E 1 0 » -> « Chapitre 10 »."""
    mots = re.split(r" {2,}", ligne)
    compact = "".join(ligne.split(" "))
    for prefixe, nom in (("CHAPITRE", "Chapitre"), ("PARTIE", "Partie"), ("ANNEXE", "Annexe")):
        if compact.startswith(prefixe):
            return f"{nom} {compact[len(prefixe):]}"
    return {"INTRODUCTION": "Introduction", "CASPRATIQUE": "Cas pratique", "CONCLUSION": "Conclusion"}.get(compact)


# Remplacements faits à la main : tableaux et plan du cas pratique (texte de l'auteur, mis en colonnes).
TABLEAU_PALIERS = [["Étape", "15 min", "30 min", "45 min", "60 min et plus"],
    ["La porte", "1 min", "2 min", "3 min", "5 min"], ["L’autel d’airain", "2 min", "5 min", "7 min", "10 min"],
    ["La cuve d’airain", "2 min", "3 min", "5 min", "8 min"], ["Le chandelier d’or", "1 min", "3 min", "5 min", "10 min"],
    ["La table des pains de proposition", "2 min", "5 min", "8 min", "10 min"],
    ["L’autel des parfums", "3 min", "6 min", "9 min", "12 min"], ["Le voile", "1 min", "1 min", "1 min", "2 min"],
    ["Le lieu très saint", "2 min", "4 min", "6 min", "10 min"], ["Le retour au quotidien", "1 min", "1 min", "1 min", "3 min"],
    ["Total", "15 min", "30 min", "45 min", "70 min"]]
TABLEAU_PARCOURS = [["Étape", "Lieu", "Ce que tu fais", "Durée"],
    ["1. La porte", "Entrée du parvis", "Tu entres avec louange et actions de grâces (Psaume 100:4)", "5 min"],
    ["2. L’autel d’airain", "Parvis", "Tu regardes la croix, tu confesses, tu te consacres (1 Jean 1:9 ; Romains 12:1)", "10 min"],
    ["3. La cuve d’airain", "Parvis", "Tu te laisses sonder et purifier par la Parole (Psaume 139:23-24)", "8 min"],
    ["4. Le chandelier d’or", "Lieu saint", "Tu parcours les sept lampes et demandes la lumière du Saint-Esprit (Ésaïe 11:2)", "10 min"],
    ["5. La table des pains de proposition", "Lieu saint", "Tu te nourris de la Parole (Matthieu 4:4)", "10 min"],
    ["6. L’autel des parfums", "Lieu saint, devant le voile", "Tu intercèdes et tu adores (Psaume 141:2)", "12 min"],
    ["7. Le voile", "Passage vers le lieu très saint", "Tu entres par le sang de Jésus (Hébreux 10:19-20)", "2 min"],
    ["8. Le lieu très saint", "Arche et propitiatoire", "Tu adores en silence et tu écoutes (Psaume 46:11)", "10 min"],
    ["9. Le retour au quotidien", "Sortie vers ta journée", "Tu repars avec une décision et la bénédiction (Nombres 6:24-26)", "3 min"],
    ["Total", "", "", "70 min"]]
REMPLACEMENTS = {  # page : (première ligne, dernière ligne incluse, bloc)
    238: (0, 22, ("figure", "plan")),
    241: (17, 27, ("tableau", "paliers")),
    243: (2, 40, ("tableau", "parcours")),
    244: (0, 25, ("rien", None)),
}


def lignes_de_page(folio):
    lignes = list(PAGES[folio])
    sortie = [(l, "txt") for l in lignes]
    pos = POSITIONS.get(folio, {})
    for a, b in pos.get("en_place", []):
        for i in range(a, b + 1):
            sortie[i] = (sortie[i][0], "el")
    deplaces = set()
    blocs = {}
    for bloc in pos.get("deplacements", []):
        elements = [(lignes[i], "el") for i in range(bloc["debut"], bloc["fin"] + 1)]
        deplaces.update(range(bloc["debut"], bloc["fin"] + 1))
        blocs.setdefault(bloc["apres"], []).extend(elements)
    nouvelles = list(blocs.get(-1, []))
    for i, item in enumerate(sortie):
        if i not in deplaces:
            nouvelles.append(item)
        nouvelles.extend(blocs.get(i, []))
    if folio in REMPLACEMENTS:
        debut, fin, bloc = REMPLACEMENTS[folio]
        cible = [l for l, _ in sortie[debut:fin + 1]]
        idx = [k for k, (l, _) in enumerate(nouvelles) if l in cible]
        assert len(idx) == len(cible), folio
        nouvelles = nouvelles[:idx[0]] + ([(bloc, "special")] if bloc[0] != "rien" else []) + nouvelles[idx[-1] + 1:]
    return nouvelles


flux = []
for folio in ORDRE:
    if folio == 295:
        flux.append((("partie", "Annexes"), "special"))
    flux.extend(lignes_de_page(folio))


def mesure_locale(i):
    longueurs = [longueur(l) for l, k in flux[max(0, i - 6):i + 7] if k == "txt" and isinstance(l, str)
                 and longueur(l) < 75 and not ESPACEE.fullmatch(l)]
    return max(longueurs) if longueurs else 60


blocs = []
paragraphe = []
encadre = None
lettrine = None
annexe_1 = False
apres_lettrine = 0


def titre_probable(j):
    if j >= len(flux) or flux[j][1] != "txt" or not isinstance(flux[j][0], str):
        return False
    l = flux[j][0].replace(REPERE, "").replace("\u00a0", " ").replace("\u202f", " ")
    return l in RUBRIQUES or bool(MOTIF_TITRE.match(l))


def vider():
    global paragraphe
    if paragraphe:
        texte = " ".join(paragraphe)
        if texte.startswith("«") and (len(blocs) and blocs[-1][0] == "p" and blocs[-1][1].rstrip().endswith(":")) and texte.rstrip(" .,").endswith("»"):
            blocs.append(("citation", texte))
        elif re.match(r"(Lecture biblique|Versets? d’appui|Texte biblique|Verset clé)\s*\u00a0?:", texte):
            blocs.append(("p-ref", texte))
        else:
            blocs.append(("p", texte))
        paragraphe = []
        if encadre and encadre.startswith("priere") and re.search(r"Amen\s*\.?\s*$", texte):
            fermer_encadre()


def fermer_encadre():
    global encadre
    if encadre:
        blocs.append(("fin-encadre", None))
        encadre = None


def suivante_txt(i):
    j = i + 1
    while j < len(flux) and not isinstance(flux[j][0], str):
        return None
    return flux[j] if j < len(flux) else None


i = 0
while i < len(flux):
    ligne, nature = flux[i]
    if nature == "special":
        vider()
        fermer_encadre()
        if ligne[0] == "partie":
            blocs.append(("h1", "partie", None, "Annexes"))
        else:
            blocs.append(ligne)
        i += 1
        continue
    brute = ligne.replace(REPERE, "")
    if nature == "el":
        vider()
        elements = []
        while i < len(flux) and flux[i][1] == "el":
            texte = flux[i][0].replace(REPERE, "")
            if elements and not FIN_ELEMENT.search(elements[-1]):
                elements[-1] += " " + texte
            else:
                elements.append(texte)
            i += 1
        blocs.append(("ul", elements))
        continue
    if re.fullmatch(r"_+", brute):
        vider()
        blocs.append(("ligne-ecriture", None))
        i += 1
        continue
    champ = re.fullmatch(r"(.+?)\s*_{4,}", brute)
    if champ:
        vider()
        blocs.append(("champ", champ.group(1)))
        i += 1
        continue
    if re.fullmatch(r"[A-ZÀ-ÝÉÈÊ]", brute):
        lettrine = brute
        apres_lettrine = 3
        i += 1
        continue
    if brute in ENCADRES:
        vider()
        fermer_encadre()
        classe, libelle, titre, suite = ENCADRES[brute]
        blocs.append(("encadre", classe, libelle, titre))
        encadre = classe
        i += 1
        if suite and i < len(flux) and flux[i][0] == suite:
            i += 1
        continue
    etiquette = lettres_espacees(brute) if ESPACEE.fullmatch(brute) else None
    if etiquette:
        vider()
        fermer_encadre()
        titre = TITRES[etiquette]
        i += 1
        lu = ""
        while i < len(flux) and isinstance(flux[i][0], str):
            essai = (lu + " " + flux[i][0].replace(REPERE, "")).strip()
            if titre.replace("\u00a0", " ").startswith(essai.replace("\u00a0", " ")):
                lu = essai
                i += 1
            else:
                break
        classe = "partie" if etiquette.startswith("Partie") else "chapitre"
        blocs.append(("h1", classe, etiquette, titre))
        annexe_1 = etiquette == "Annexe 1"
        continue
    if brute in ("Dédicace", "Remerciements", "Avant-propos") and not paragraphe:
        vider()
        blocs.append(("h1", "liminaire", None, brute))
        i += 1
        continue
    if lettrine:
        brute = lettrine + brute
        ligne = lettrine + ligne
        lettrine = None
    pres_lettrine = apres_lettrine > 0
    apres_lettrine = max(0, apres_lettrine - 1)
    suivante = flux[i + 1] if i + 1 < len(flux) else (None, None)
    suite_txt = suivante[1] == "txt" and isinstance(suivante[0], str)
    mesure = mesure_locale(i)
    # Titres : uniquement en début de paragraphe, hors encadré de prière.
    if not paragraphe and not pres_lettrine and not (encadre or "").startswith("priere"):
        texte_titre = brute
        norme = brute.replace("\u00a0", " ").replace("\u202f", " ")
        suivante_norme = (suivante[0] or "").replace(REPERE, "").replace("\u00a0", " ") if isinstance(suivante[0], str) else ""
        absorbe = 0
        if suite_txt and (re.match(r"[a-zà-ÿ]", suivante[0]) or len(brute) > 45) and longueur(suivante[0]) < 40 and not FIN_PHRASE.search(suivante[0]) \
                and re.match(r"\d+\. |Semaine \d", norme) and not MOTIF_TITRE.match(suivante_norme) and suivante_norme not in RUBRIQUES:
            texte_titre = brute + " " + suivante[0].replace(REPERE, "")
            absorbe = 1
        apres = flux[i + 1 + absorbe] if i + 1 + absorbe < len(flux) else (None, None)
        apres_debut = isinstance(apres[0], str) and (apres[0][:1].isupper() or apres[0][:1] in "«0123456789" or apres[1] != "txt")
        sans_ponctuation = not re.search(r"[.,;:!…»]$", texte_titre) or texte_titre.endswith("?")
        if texte_titre == "Modèle de page":
            fermer_encadre()
            blocs.append(("encadre", "journal", "Modèle de page", None))
            encadre = "journal"
            i += 1
            continue
        if texte_titre in RUBRIQUES:
            vider()
            blocs.append(("h4", texte_titre))
            i += 1
            continue
        titre_norme = texte_titre.replace("\u00a0", " ").replace("\u202f", " ")
        numerote = re.match(r"\d+\. \S", titre_norme) and not re.search(r"[.,;:]$", titre_norme) and len(texte_titre) < 95
        semaine = re.match(r"Semaine \d+ ?: ", titre_norme) and annexe_1 and not titre_norme.endswith(".")
        jour = re.match(r"Jour \d+ ?: ", titre_norme) and annexe_1 and sans_ponctuation
        phrase_coupee = isinstance(apres[0], str) and len(apres[0]) < 20 and bool(FIN_PHRASE.search(apres[0]))
        court = sans_ponctuation and not texte_titre.endswith("?") and longueur(ligne) < 0.8 * mesure and len(texte_titre) < 70 \
            and apres_debut and not phrase_coupee and not re.match(r"(Lecture biblique|Versets? d’appui)", texte_titre)
        if numerote or semaine:
            fermer_encadre()
            blocs.append(("h2", texte_titre))
            i += 1 + absorbe
            continue
        if jour or (court and not encadre):
            blocs.append(("h3", texte_titre))
            i += 1 + absorbe
            continue
    paragraphe.append(brute)
    # Fin de paragraphe : ponctuation finale et le mot suivant aurait tenu sur la ligne.
    if not suite_txt:
        if not (suivante[1] == "el" and not FIN_PHRASE.search(brute)):
            vider()
    else:
        mot = suivante[0].replace(REPERE, "").split(" ")[0]
        if REFERENCE.match(brute) or (titre_probable(i + 1) and (FIN_PHRASE.search(brute) or brute in RUBRIQUES)):
            vider()
        elif pres_lettrine:
            pass
        elif FIN_PHRASE.search(brute) and longueur(ligne) + 1 + len(mot) < mesure - 1:
            vider()
        elif brute.rstrip().endswith(":") and suivante[0].startswith("«"):
            vider()
        elif paragraphe and paragraphe[0].startswith("«") and re.search(r"»[.,;]?$", brute) and \
                len(blocs) and blocs[-1][0] == "p" and blocs[-1][1].rstrip().endswith(":"):
            vider()
    i += 1
vider()
fermer_encadre()


def typo(t):
    t = t.replace(REPERE, "").replace("'", "’").replace("...", "…")
    t = re.sub(r"[ \u00a0\u202f]+", " ", t).strip()
    t = re.sub(r" ?([;!?])", "\u202f\\1", t)
    t = re.sub(r"\u202f([;!?])\u202f([;!?])", "\u202f\\1\\2", t)
    t = re.sub(r"(?<=\S) ?:(?=\s|$|»)", "\u00a0:", t)
    t = re.sub(r"« ?", "«\u202f", t)
    t = re.sub(r" ?»", "\u202f»", t)
    t = re.sub(r"(\d) (?=(?:min|minutes|jours?|heures?|semaines?|ans|versets|coudées|étapes|fois)\b)", "\\1\u00a0", t)
    t = re.sub(r"\b([123]) (?=[A-ZÉ][a-zé]+ \d)", "\\1\u00a0", t)
    t = re.sub(r"(?<=[A-Za-zÀ-ÿ]) (?=\d+(?::\d|\b))", "\u00a0", t)
    t = re.sub(r" ([,.])", "\\1", t)
    return t


def e(t):
    return html.escape(typo(t), quote=False)


def ident(texte):
    base = re.sub(r"[^a-z0-9]+", "-", texte.lower().translate(str.maketrans("àâäéèêëîïôöùûüçœ’", "aaaeeeeiioouuuco-"))).strip("-")
    return base[:48]


PLAN_SVG = (EDITION / "charte" / "plan-tabernacle.svg")
morceaux = []
section_ouverte = False
ids = set()
for bloc in blocs:
    t = bloc[0]
    if t == "h1":
        _, classe, etiquette, titre = bloc
        if section_ouverte:
            morceaux.append("</section>")
        i_d = ident(etiquette or titre)
        while i_d in ids:
            i_d += "-b"
        ids.add(i_d)
        attr = f' data-label="{etiquette}"' if etiquette else ""
        morceaux.append(f'<section class="{classe}" id="{i_d}">')
        label = f'<span class="etiquette">{e(etiquette)}</span>' if etiquette else ""
        morceaux.append(f'<h1 class="{classe}"{attr}>{label}<span class="titre">{e(titre)}</span></h1>')
        section_ouverte = True
    elif t in ("h2", "h3", "h4"):
        morceaux.append(f"<{t}>{e(bloc[1])}</{t}>")
    elif t == "p":
        morceaux.append(f"<p>{e(bloc[1])}</p>")
    elif t == "p-ref":
        libelle, _, reste = typo(bloc[1]).partition("\u00a0:")
        morceaux.append(f'<p class="reference"><span class="libelle">{html.escape(libelle)}</span>\u00a0:{html.escape(reste)}</p>')
    elif t == "citation":
        morceaux.append(f'<blockquote><p>{e(bloc[1])}</p></blockquote>')
    elif t == "ul":
        morceaux.append("<ul>" + "".join(f"<li>{e(x)}</li>" for x in bloc[1]) + "</ul>")
    elif t == "encadre":
        _, classe, libelle, titre = bloc
        morceaux.append(f'<div class="{classe}"><p class="encadre-libelle">{e(libelle)}</p>')
        if titre:
            morceaux.append(f'<p class="encadre-titre">{e(titre)}</p>')
    elif t == "ligne-ecriture":
        morceaux.append('<p class="ligne-ecriture"></p>')
    elif t == "champ":
        morceaux.append(f'<p class="champ"><span>{e(bloc[1])}</span></p>')
    elif t == "fin-encadre":
        morceaux.append("</div>")
    elif t == "figure":
        legende = ["La porte du parvis", "L’autel d’airain", "La cuve d’airain", "Le chandelier", "La table des pains de proposition",
                   "L’autel des parfums", "Le voile", "L’arche et le propitiatoire"]
        morceaux.append('<figure class="plan">' + PLAN_SVG.read_text() +
                        f'<figcaption>{e("Le chemin du parvis au lieu très saint")}</figcaption>'
                        '<ol class="legende">' + "".join(f"<li>{e(x)}</li>" for x in legende) + '</ol></figure>')
    elif t == "tableau":
        lignes = TABLEAU_PALIERS if bloc[1] == "paliers" else TABLEAU_PARCOURS
        tete = "".join(f"<th>{e(c)}</th>" for c in lignes[0])
        corps = "".join("<tr" + (' class="total"' if r[0] == "Total" else "") + ">" + "".join(f"<td>{e(c)}</td>" for c in r) + "</tr>" for r in lignes[1:])
        morceaux.append(f'<table class="{bloc[1]}"><thead><tr>{tete}</tr></thead><tbody>{corps}</tbody></table>')
if section_ouverte:
    morceaux.append("</section>")

# Mots coupés en fin de page ou en fin de ligne que le recollage automatique a mal rejoints,
# et fiche mémo du cas pratique dont le titre s'était fondu dans le paragraphe.
CORRECTIONS = [
    ("une conversa34 tion,", "une conversation,"),
    ("Celui qui inter141 cède", "Celui qui intercède"),
    ("laissestu", "laisses-tu"),
    ("à demimot", "à demi-mot"),
    ("les hautparleurs", "les haut-parleurs"),
    ("où Il se tient. Fiche mémo Recopie cette fiche et glisse-la dans ta Bible.</p>",
     'où Il se tient.</p>\n<div class="encadre fiche"><p class="encadre-libelle">Fiche mémo</p><p class="encadre-titre">Recopie cette fiche et glisse-la dans ta Bible.</p>'),
    ("les plus fréquentes. Quand les distractions arrivent Elles viendront", "les plus fréquentes.</p>\n<h3>Quand les distractions arrivent</h3>\n<p>Elles viendront"),
    ("regardée à deux. Quand le temps déborde Si tu restes", "regardée à deux.</p>\n<h3>Quand le temps déborde</h3>\n<p>Si tu restes"),
    ("ce qui a été lourd. Prières du matin Dans Psaume", "ce qui a été lourd.</p>\n<h2>Prières du matin</h2>\n<p>Dans Psaume"),
    ("<h3>Prières du soir</h3>", "<h2>Prières du soir</h2>"),
    ("Psaume\u00a0139:23-24.</li><li>Action\u00a0:", "Psaume\u00a0139:23-24. Action\u00a0:"),
    ("reprends au palier précédent, sans te condamner.</p>\n</section>", "reprends au palier précédent, sans te condamner.</p></div>\n</section>"),
]
livre = "\n".join(morceaux)
for avant, apres in CORRECTIONS:
    assert livre.count(avant) == 1, avant
    livre = livre.replace(avant, apres)
# Retrait du cas pratique « Une heure dans le tabernacle » (décision de l'auteur, 05/12/2026 :
# il fera l'objet d'un livre à part), et des passages qui y renvoyaient.
debut_cas = livre.index('<section class="chapitre" id="cas-pratique">')
livre = livre[:debut_cas] + livre[livre.index("<section", debut_cas + 10):]
debut_ap = livre.index("<p>Avant la conclusion, tu trouveras un chapitre différent des autres.")
fin_ap = livre.index("un jour de congé ou une veillée.</p>\n", debut_ap) + len("un jour de congé ou une veillée.</p>\n")
livre = livre[:debut_ap] + livre[fin_ap:]
RETRAIT_CAS_PRATIQUE = [
    ("<p>Le cas pratique de ce livre t’invitera justement à consacrer au moins une heure au Seigneur. Mais une heure n’a de valeur",
     "<p>Une heure de prière n’a de valeur"),
    ("<p>Pour t’aider à entrer dans cette pratique, la page qui suit te propose un cas pratique, «\u202fUne heure dans le tabernacle\u202f»\u00a0: une heure de prière vécue pas à pas sur le modèle du tabernacle, du parvis jusqu’au lieu très saint.</p>\n", ""),
    ("ce livre t’a laissé deux outils.</p>", "ce livre t’a laissé un outil.</p>"),
    ("<h2>5. Des outils pour continuer</h2>", "<h2>5. Un outil pour continuer</h2>"),
    ("<p>Le second est le parcours de prière", "<p>C’est le parcours de prière"),
    ("l’autel des holocaustes, que tu as rencontré dans le cas pratique.", "l’autel des holocaustes."),
    ("<p>Le cas pratique «\u202fUne heure dans le tabernacle\u202f», placé avant la conclusion de ce livre, te guide étape par étape dans un temps de prière d’au moins une heure qui suit ce chemin, du parvis jusqu’au lieu très saint. Aujourd’hui, mets-le en pratique.",
     "<p>Aujourd’hui, consacre au moins une heure à la prière en suivant ce chemin, du parvis jusqu’au lieu très saint."),
    ("<li>Relis le cas pratique et prévois un moment", "<li>Prévois un moment"),
]
debut_conc = livre.index("<p>Le premier est le cas pratique")
livre = livre[:debut_conc] + livre[livre.index("\n<p>", debut_conc) + 1:]
for avant, apres in RETRAIT_CAS_PRATIQUE:
    assert livre.count(avant) == 1, avant
    livre = livre.replace(avant, apres)
assert "cas pratique" not in livre.lower(), "renvoi au cas pratique restant"
# Une phrase qui continue après deux points ne doit pas ouvrir un nouveau paragraphe.
livre = re.sub(r"\u00a0:</p>\n<p>(?=[a-zà-ÿ])", "\u00a0: ", livre)

# Annexe 2 : quatre titres de prières fondus dans le paragraphe qui les suit, et une question
# du chapitre 3 coupée en deux puces.
for titre in ("Pour connaître Dieu davantage (Éphésiens 1:17-19)", "Enraciné dans l’amour de Christ (Éphésiens 3:14-19)",
              "Marcher d’une manière digne du Seigneur (Colossiens 1:9-12)", "Remettre ses inquiétudes à Dieu (Philippiens 4:6-7)"):
    avant = f"<p>{titre} Dans "
    assert livre.count(avant) == 1, titre
    livre = livre.replace(avant, f"<h3>{titre}</h3>\n<p>Dans ")
avant = "continuerais-tu à Le chercher ?</li><li>Pourquoi ?</li>"
assert livre.count(avant) == 1, avant
livre = livre.replace(avant, "continuerais-tu à Le chercher ? Pourquoi ?</li>")

# Ajouts inspirés de Tommy Tenney (accord de l'auteur du 05/12/2026). Ils restent dans un fichier
# à part pour que l'auteur puisse les relire, les réécrire ou les retirer sans toucher à ce script.
for ancien, nouveau in (("<h2>6. Continue à nourrir la flamme</h2>", "<h2>7. Continue à nourrir la flamme</h2>"),
                        ("<h2>5. Un outil pour continuer</h2>", "<h2>6. Un outil pour continuer</h2>"),
                        ("<h2>4. Laisse la prière façonner ton quotidien</h2>", "<h2>5. Laisse la prière façonner ton quotidien</h2>")):
    assert livre.count(ancien) == 1, ancien
    livre = livre.replace(ancien, nouveau)


def italique(t):
    return re.sub(r"\*(.+?)\*", r"<em>\1</em>", e(t))


def ajout_html(lignes):
    sortie_html, puces, priere = [], [], False
    for ligne in lignes + [""]:
        if puces and not ligne.startswith("- "):
            sortie_html.append("<ul>" + "".join(f"<li>{italique(l)}</li>" for l in puces) + "</ul>")
            puces = []
        if not ligne:
            continue
        if ligne.startswith("- "):
            puces.append(ligne[2:])
        elif ligne == "[priere]":
            sortie_html.append('<div class="priere"><p class="encadre-libelle">Prière</p>')
            priere = True
        elif ligne == "[/priere]":
            sortie_html.append("</div>")
            priere = False
        elif ligne.startswith("### "):
            sortie_html.append(f"<h3>{italique(ligne[4:])}</h3>")
        elif ligne.startswith("## "):
            sortie_html.append(f"<h2>{italique(ligne[3:])}</h2>")
        elif ligne.startswith("> "):
            sortie_html.append(f"<blockquote><p>{italique(ligne[2:])}</p></blockquote>")
        elif ligne.startswith("= "):
            sortie_html.append(f'<p class="biblio">{italique(ligne[2:])}</p>')
        else:
            sortie_html.append(f"<p>{italique(ligne)}</p>")
    assert not priere, "encadré de prière non fermé"
    return "\n".join(sortie_html) + "\n"


def bornes_section(ident_section):
    debut = livre.index(f'id="{ident_section}">')
    fin = livre.find("<section", debut)
    return debut, (len(livre) if fin == -1 else fin)


texte_ajouts = (EDITION / "manuscrit" / "ajouts-tenney.txt").read_text()
for bloc in re.split(r"^@ ", texte_ajouts, flags=re.M)[1:]:
    entete, *lignes = bloc.rstrip("\n").split("\n")
    cible, action, *repere = [m.strip() for m in entete.split("|")]
    if cible == "fin-du-livre":
        page = (f'<section class="liminaire" id="{ident(action)}">\n<h1 class="liminaire"><span class="titre">{e(action)}</span></h1>\n'
                + ajout_html(lignes) + "</section>")
        livre = livre.rstrip("\n") + "\n" + page
        continue
    debut, fin = bornes_section(cible)
    if action == "question":
        boite = livre.index('<div class="encadre mediter">', debut, fin)
        pos = livre.index("</ul>", boite, fin)
        livre = livre[:pos] + f"<li>{italique(lignes[0])}</li>" + livre[pos:]
    else:
        repere = re.sub(r"(?<=[A-Za-zÀ-ÿ]) (?=\d)", " ", repere[0])
        assert livre.count(repere, debut, fin) == 1, (cible, repere)
        pos = livre.index(repere, debut, fin)
        livre = livre[:pos] + ajout_html(lignes) + livre[pos:]
sortie = EDITION / "manuscrit" / "livre-corps.html"
sortie.write_text(livre)
compte = {k: sum(1 for b in blocs if b[0] == k) for k in ("h1", "h2", "h3", "h4", "p", "ul", "citation", "encadre")}
print(sortie, compte)
