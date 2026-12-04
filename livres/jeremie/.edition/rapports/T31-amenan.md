# Rapport T31 : relecture du chapitre 13, de la phrase ajoutée à la conclusion et de la ligne modifiée de l'annexe

Amenan, lectrice et correctrice. 4 décembre 2026.

## Statut

TERMINÉ.

## Résumé

J'ai lu en entier le chapitre 13 (`14b-ch13-accomplissement-corrige.md`, 3 795 mots), ainsi que les deux retouches de T30 dans la conclusion et dans l'annexe « Le livre de Jérémie remis dans l'ordre ». Le texte est propre : aucune faute d'orthographe ni d'accord, et les noms sont conformes au lexique. Les translittérations reprennent les formes déjà fixées en T24 (*nâthash*, *nâthats*, *ʼâbad*, *hâraç*, *bânâh*, *nâṭaʻ*, *shâqad*, *shâqêd*), et le chapitre ne contient aucun « ᵉ ».

J'ai fait deux corrections dans le chapitre 13. Ligne 63, une phrase avait deux deux-points ; le premier devient un point. Ligne 150, une question d'étude séparait des chapitres différents par une virgule (« Jérémie 18:7-10, 24:6 et 42:10 ») ; ils sont désormais séparés par des points-virgules. J'ai aussi posé deux espaces insécables (« 1 Corinthiens », « 2 Corinthiens »). La conclusion et l'annexe n'appelaient aucune correction.

## Fichiers

- `manuscrit/14b-ch13-accomplissement-corrige.md` : corrigé en place. La version d'avant est gardée dans `corrections/avant-T31/`.
- `corrections/corriger_T31.py` : même méthode que T24, limitée aux trois fichiers. Le script ne s'applique qu'une fois. `corriger_lot.py` n'a pas été relancé.
- `corrections/releve-T31.md` : trois lignes de relevé.
- `corrections/comparaison-T31.html` : comparaison mot à mot.
- `corrections/suggestions-T31.md` : sept points, dont la mention « l'outil de l'équipe » dans un encadré destiné au lecteur.
- `charte/lexique.txt` : Apollos ajouté (Actes 18:24). Le lexique compte 212 entrées, toutes vérifiées.

## Vérifications

- `controle_versets.py` :
  - chapitre 13 : 47 citations conformes, 0 écart, 0 référence introuvable (137 renvois valides) ;
  - conclusion : 15 citations conformes, 0 écart ;
  - annexes : 25 citations conformes, 0 écart.
- Sur les trois fichiers : 0 tiret U+2014 ou U+2013, et plus aucune espace ordinaire devant « : ; ! ? ».
- spylls : les seuls mots inconnus sont Apollos (vérifié dans la LSG), Strong, Brown-Driver-Briggs, Segond et les classes Pandoc.
- Le chapitre compte cinq questions d'étude, conformément à la règle de l'avant-propos.
- Le chapitre 13 ne contient aucune marque [À VÉRIFIER] ni [À COMPLÉTER]. La prière porte en commentaire « prière proposée par la plume, à valider par l'auteur ».
- Non vérifié : le rendu composé. Le PDF n'a pas été recomposé ; c'est à Affoué de le faire.

## Hypothèses

- « Contexte historique » est gardé comme étiquette de l'encadré sur l'hébreu, par cohérence avec les autres chapitres. Un autre titre est proposé en suggestion.

## Points ouverts et risques

- Pour Konan ou Akissi : retirer de l'encadré la mention « consultés avec l'outil de l'équipe », destinée à l'équipe et non au lecteur. Écrire aussi « En Jérémie 12 » à la ligne 53, où la confusion avec le chapitre 12 du livre est la plus probable.
- Pour Affoué : le tableau de synthèse a trois colonnes mais porte la classe `tableau-ordre`, prévue pour cinq colonnes.
- Pour l'auteur : la prière du chapitre 13 reste à valider.

## Part générée par IA

Le chapitre 13 est un texte généré par IA (Konan, T30), à déclarer. Ma correction n'ajoute aucun mot.

## Suite proposée

1. Akissi tranche les suggestions.
2. Affoué recompose avec le chapitre 13.
3. Je fais un tour d'épreuves sur les pages du nouveau chapitre.
