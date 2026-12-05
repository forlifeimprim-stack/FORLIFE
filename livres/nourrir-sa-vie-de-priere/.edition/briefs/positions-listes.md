# Tâche : positions des listes déplacées (livre « Nourrir sa vie de prière »)

Tu travailles pour l'équipe édition (direction : Akissi), dans le rôle d'Amenan, correctrice. Tu ne modifies aucun texte : tu rends seulement un fichier JSON de positions. Aucun courriel, aucune publication. Rapport en français, sans tiret cadratin ni émoji.

## Le problème
Le texte vient d'une extraction PDF. Dans l'original, les listes à puces ont perdu leurs puces, et l'extraction a envoyé les éléments de liste de chaque page à la fin de cette page, juste après la dernière ligne du texte courant (cette dernière ligne peut être une phrase coupée qui continue page suivante, ou une étiquette d'encadré comme « P O U R M É D I T E R »). Il faut dire, pour chaque page, quelles lignes sont des éléments de liste déplacés et où les remettre.

Chaque page est listée ainsi : `## page F | début page suivante : '...'`, puis une ligne par ligne visuelle, précédée de son indice (0, 1, 2...). Une ligne du texte courant justifié fait environ 50 à 65 caractères. Les mots coupés ont déjà été recollés (une ligne peut donc être plus longue).

## Ce que tu rends, pour chaque page listée
- `deplacements` : liste de blocs déplacés. Chaque bloc : `{"debut": i, "fin": j, "apres": k}` où i..j (inclus) sont les lignes du bloc d'éléments déplacés, et k l'indice de la ligne après laquelle il faut les remettre (en général la phrase d'introduction de la même page qui finit par « : » et qui, dans le brut, est suivie d'un paragraphe sans rapport, ou l'intitulé « Prière » / « Orientation de prière » d'une journée dans les annexes). `"apres": -1` signifie : en tête de page (la liste continue celle qui finissait au bas de la page précédente). Si la page contient deux listes déplacées, donne deux blocs, dans l'ordre.
- `en_place` : plages `[i, j]` de lignes qui sont des éléments de liste déjà à la bonne place (questions juste après l'étiquette « P O U R M É D I T E R », liste qui suit directement son introduction en bas de page, liste de jours « Jour 1 : Psaume 46. »...). Ne mets pas ici les blocs déplacés.
- Une page sans liste : `{"deplacements": [], "en_place": []}`.

Indices : ceux affichés dans le listing. Un élément de liste peut tenir sur plusieurs lignes. Les citations bibliques entre « » qui suivent « nous lisons : » ne sont pas des listes. Les sections numérotées (« 5. Une invitation : ... ») sont des titres, pas des listes.

## Exemples réels
Page 52 : 4 « Voici une proposition : », 5 « Avant de commencer, choisis... » (paragraphe), ..., 18 « d’aborder la prière. Note aussi le moment de la journée » (fin du texte courant, la phrase continue page suivante), 19 à 24 « Deux minutes pour remercier Dieu. » ... « devant Lui. » → `{"deplacements": [{"debut": 19, "fin": 24, "apres": 4}], "en_place": []}`.
Page 29 : 12 « Voici quelques repères pour reprendre le chemin : », 13 « 5. Une invitation : Seigneur, apprends-moi à prier » (titre de section suivante), 14 « Dans Luc 11:1, un disciple demande à Jésus : » (fin du texte courant ; la citation est page suivante), 15 à 23 éléments « Commence petit. ... » → `{"deplacements": [{"debut": 15, "fin": 23, "apres": 12}], "en_place": []}`.

## Sortie
Écris un seul objet JSON valide, clés = numéros de page en chaîne : `{"52": {...}, "53": {...}}`, dans le fichier indiqué par ta tâche. Vérifie qu'il se charge avec `python3 -c "import json; json.load(open('...'))"`. Ta réponse finale : nombre de pages traitées, nombre de blocs déplacés, et les pages où tu as hésité (avec la raison en une ligne).
