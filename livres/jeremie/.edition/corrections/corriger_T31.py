#!/usr/bin/env python3
"""Correction du chapitre 13 et des retouches de T30 (T31), faite en place dans manuscrit/*-corrige.md.

  python3 corrections/corriger_T31.py        (depuis .edition/, une seule fois)

Même méthode que corriger_T24.py ; corriger_lot.py ne doit pas être relancé. Ce script applique les corrections à la copie telle qu'elle est, garde la version
d'avant dans corrections/avant-T31/, puis écrit le relevé et la page de comparaison.
"""
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from corriger_lot import PAGE, comparaison_html, typographier  # noqa: E402

EDITION = Path(__file__).resolve().parent.parent
MANUSCRIT = EDITION / "manuscrit"
CORRECTIONS = EDITION / "corrections"
SAUVEGARDE = CORRECTIONS / "avant-T31"
FICHIERS = ["14b-ch13-accomplissement", "15-conclusion", "16-annexes"]
ESPACE = "[   ]"

# (fichier, motif regex qui doit trouver exactement une occurrence, remplacement, règle)
CORRECTIONS_LUES = [
    ("14b-ch13-accomplissement",
     r"Le verbe revient au moment où Dieu promet de ne plus le faire" + ESPACE + r": il dit des exilés" + ESPACE + ":",
     "Le verbe revient au moment où Dieu promet de ne plus le faire. Il dit des exilés\u00a0:",
     "ponctuation : deux deux-points dans la même phrase ; le premier devient un point"),
    ("14b-ch13-accomplissement", r"Lis Jérémie 18:7-10, 24:6 et 42:10\.",
     "Lis Jérémie 18:7-10\u202f; 24:6\u202f; 42:10.",
     "style.md § 3 : chapitres différents séparés par un point-virgule"),
]
EXPOSANT_E = "typographie : « ᵉ » (U+1D49) absent des polices du livre ; remplacé par un « e » en exposant Markdown"


def appliquer(nom, texte, releve):
    for fichier, motif, remplacement, regle in CORRECTIONS_LUES:
        if fichier != nom:
            continue
        trouves = list(re.finditer(motif, texte))
        if len(trouves) != 1:
            sys.exit(f"{nom} : motif « {motif} » trouvé {len(trouves)} fois au lieu d'une")
        m = trouves[0]
        releve.append((texte[:m.start()].count("\n") + 1, m.group(0), remplacement, regle))
        texte = texte[:m.start()] + remplacement + texte[m.end():]
    for m in reversed(list(re.finditer(r"(?<!\*)\*([^*\n]*ᵉ[^*\n]*)\*(?!\*)", texte))):
        nouveau = "*" + m.group(1).replace("ᵉ", "^e^") + "*"
        releve.append((texte[:m.start()].count("\n") + 1, m.group(0), nouveau, EXPOSANT_E))
        texte = texte[:m.start()] + nouveau + texte[m.end():]
    return texte


def main():
    if SAUVEGARDE.exists():
        sys.exit("corrections/avant-T31/ existe déjà : le script a déjà été appliqué.")
    SAUVEGARDE.mkdir()
    sections, lignes_releve, total_typo = [], [], 0
    for chemin in [MANUSCRIT / f"{n}-corrige.md" for n in FICHIERS]:
        nom = chemin.stem.removesuffix("-corrige")
        avant = chemin.read_text(encoding="utf-8")
        shutil.copy2(chemin, SAUVEGARDE / chemin.name)
        releve = []
        texte = appliquer(nom, avant, releve)
        typo = {}
        lignes = []
        for numero, ligne in enumerate(texte.split("\n"), start=1):
            nouvelle, regles = typographier(ligne)
            for regle in regles:
                typo.setdefault(regle, []).append(numero)
            lignes.append(nouvelle)
        texte = "\n".join(lignes)
        if texte == avant:
            continue
        chemin.write_text(texte, encoding="utf-8")
        sections.append(comparaison_html(nom, avant, texte))
        for ligne, a, b, regle in sorted(releve):
            lignes_releve.append(f"| {nom}.md | {ligne} | {a} | {b} | {regle} |")
        for regle, numeros in typo.items():
            total_typo += len(numeros)
            lignes_releve.append(f"| {nom}.md | {', '.join(map(str, sorted(set(numeros))))} | espace ordinaire "
                                 f"| espace insécable ({len(numeros)} ligne(s)) | {regle} |")
    nav = " ".join(f'<a href="#{s.split(chr(34))[1]}">{s.split(chr(34))[1][:2]}</a>' for s in sections)
    (CORRECTIONS / "comparaison-T31.html").write_text(
        PAGE.format(nav=nav, sections="\n".join(sections), lot="T31 (chapitre 13)", date="4 décembre 2026"),
        encoding="utf-8")
    entete = ["# Relevé des corrections T31 (chapitre 13, conclusion, annexe)", "",
              "Établi par Amenan le 4 décembre 2026. Généré par `corrections/corriger_T31.py`, appliqué en place "
              "aux copies `manuscrit/*-corrige.md` ; la version d'avant est gardée dans `corrections/avant-T31/`. "
              "Numéros de ligne : ceux de la copie avant correction.", "",
              "| Fichier | Ligne | Avant | Après | Règle |", "|---|---|---|---|---|"]
    (CORRECTIONS / "releve-T31.md").write_text("\n".join(entete + lignes_releve) + "\n", encoding="utf-8")
    print(f"{len(sections)} fichiers modifiés, {len(lignes_releve)} lignes de relevé, {total_typo} lignes de typographie")


if __name__ == "__main__":
    main()
