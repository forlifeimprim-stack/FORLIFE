"""Pré-nettoyage déterministe du texte extrait du PDF d'origine (source-pdf.txt) :
retire titres courants et folios, recolle les mots coupés en fin de ligne (U+0002 et U+2010)
en rétablissant le trait d'union des mots composés, et découpe en lots alignés sur les chapitres."""
import collections, pathlib, re

MANUSCRIT = pathlib.Path(__file__).resolve().parent.parent / "manuscrit"
texte = (MANUSCRIT / "source-pdf.txt").open(newline="").read()
pages = texte.split("\n\n")

compte_titres = collections.Counter()
for p in pages:
    L = p.split("\r\n")
    if len(L) > 2 and L[-1].strip().isdigit():
        compte_titres[L[-2]] += 1
TITRES_COURANTS = {t for t, n in compte_titres.items() if n >= 2} | {"Sommaire"}

propre = re.sub(r"\w+[\x02‐]\r?\n?\w+", " ", texte)
MOTS = set(re.findall(r"[\wÀ-ÿœŒ’']+", propre.lower()))
COMPOSES = set(m.lower() for m in re.findall(r"[\wÀ-ÿœŒ]+(?:-[\wÀ-ÿœŒ]+)+", propre))
PRONOMS = {"moi", "toi", "nous", "vous", "le", "la", "les", "lui", "leur", "leurs", "y", "en", "même", "mêmes",
           "ci", "là", "il", "elle", "ils", "elles", "on", "t", "dire", "dessus", "dessous", "delà", "être"}

def recoller(gauche, droite):
    """Recolle la fin de `gauche` (mot coupé) avec le début de `droite`."""
    mg = re.search(r"([\wÀ-ÿœŒ’'-]*)$", gauche).group(1)
    md = re.match(r"([\wÀ-ÿœŒ’'-]*)", droite).group(1)
    base = mg.split("’")[-1].split("'")[-1].split("-")[-1]
    tete = md.split("-")[0]
    colle = (base + tete).lower()
    trait = (base + "-" + tete).lower()
    if droite[:1].isupper():
        sep = "-" if trait in COMPOSES or tete in {"Esprit", "Christ"} else None
    elif colle in MOTS and trait not in COMPOSES:
        sep = ""
    elif trait in COMPOSES or tete.lower() in PRONOMS:
        sep = "-"
    else:
        sep = ""
    return sep

def nettoyer_page(brut):
    L = brut.split("\r\n")
    if L and L[-1].strip().isdigit():
        L.pop()
    if L and L[-1] in TITRES_COURANTS:
        L.pop()
    elif L and "\x02" in L[-1]:
        g, d = L[-1].rsplit("\x02", 1)
        if d in TITRES_COURANTS:
            L[-1] = g + "\x02"
    lignes = []
    for ligne in L:
        morceaux = ligne.split("\x02")
        courant = morceaux[0]
        for suite in morceaux[1:]:
            if suite == "":
                courant += "⟨coupé⟩"
                continue
            sep = recoller(courant, suite)
            if sep is None:  # bloc déplacé collé après un mot coupé : le mot continue page suivante
                lignes.append(courant + "⟨coupé⟩")
                courant = suite
            else:
                courant += sep + "\u2063" + suite  # repère de fin de ligne visuelle (longueur réelle)
        lignes.append(courant)
    # coupures U+2010 entre deux lignes
    i = 0
    while i < len(lignes) - 1:
        if lignes[i].endswith("‐"):
            g = lignes[i][:-1]
            sep = recoller(g, lignes[i + 1]) or ""
            lignes[i] = g + sep + "\u2063" + lignes[i + 1]
            del lignes[i + 1]
        else:
            i += 1
    return lignes

nettoyees = {i: nettoyer_page(pages[i]) for i in range(len(pages))}
# mot coupé en bas de page : le recoller au premier mot de la page suivante
for i in range(len(pages) - 1):
    for j, ligne in enumerate(nettoyees[i]):
        if ligne.endswith("⟨coupé⟩"):
            suivante = nettoyees[i + 1]
            if suivante and re.match(r"[a-zà-ÿœ]", suivante[0]):
                premier, _, reste = suivante[0].partition(" ")
                g = ligne[: -len("⟨coupé⟩")]
                nettoyees[i][j] = g + (recoller(g, premier) or "") + premier
                suivante[0] = reste
                if not reste:
                    suivante.pop(0)

LOTS = {
    1: list(range(4, 12)) + list(range(14, 53)),   # liminaires, introduction, partie I, chapitre 1
    2: list(range(53, 88)),                         # chapitres 2 et 3
    3: list(range(88, 139)),                        # partie II, chapitres 4 à 6
    4: list(range(139, 196)),                       # partie III, chapitres 7 à 9
    5: list(range(196, 232)) + list(range(328, 351)),  # partie IV, chapitres 10 et 11 ; annexes 2 à 5
    6: list(range(232, 279)),                       # cas pratique
    7: list(range(279, 328)),                       # conclusion, prière finale, annexe 1
}
import json
json.dump({i + 1: nettoyees[i] for i in sorted(set(sum(LOTS.values(), [])))}, (MANUSCRIT / "brut" / "pages.json").open("w"), ensure_ascii=False)
for n, indices in LOTS.items():
    sortie = MANUSCRIT / "brut" / f"lot-{n}.txt"
    with sortie.open("w") as f:
        for i in indices:
            f.write(f"=== page {i + 1} ===\n" + "\n".join(nettoyees[i]) + "\n")
restes = sum(l.count("⟨coupé⟩") for v in nettoyees.values() for l in v)
print("titres courants :", len(TITRES_COURANTS), "| marques ⟨coupé⟩ restantes :", restes)
