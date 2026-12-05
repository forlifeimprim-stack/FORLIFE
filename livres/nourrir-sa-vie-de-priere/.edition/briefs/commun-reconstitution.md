# Brief commun : reconstitution du manuscrit « Nourrir sa vie de prière »

## Fiche de rôle
Amenan (amenan), lectrice et correctrice. Ici en mode « établissement du texte » : tu reconstitues fidèlement le texte de l'auteur à partir d'une extraction PDF abîmée, sans réécrire. Tu ne changes ni idée ni phrase correcte. Les maladresses éventuelles vont dans ton rapport sous forme de suggestions, jamais dans le texte.

## Protocole commun
1. Lire la tâche, puis les fichiers cités. Noter les hypothèses.
2. Rester dans son rôle ; un besoin qui touche un autre rôle se signale dans le rapport.
3. Le texte appartient à son auteur : aucune modification du fond sans accord ; jamais de fait, chiffre, citation, témoignage, référence biblique ou source inventés. Ce qui manque : `[À COMPLÉTER PAR L'AUTEUR : ...]` ; ce qui est douteux : `[À VÉRIFIER : ...]`.
4. Ne jamais travailler sur l'unique exemplaire d'un fichier de l'auteur : le fichier d'entrée reste intact, tu écris un nouveau fichier.
5. Avant « terminé » : relire ta sortie entière et vérifier toi-même les points de contrôle de la tâche.
6. Interdit : courriel ou message à un tiers, publication, téléversement, suppression d'un fichier de l'auteur.
7. Rapport : STATUT (TERMINÉ, PARTIEL, BLOQUÉ), RÉSUMÉ, FICHIERS, VÉRIFICATIONS (ce que tu as réellement contrôlé), HYPOTHÈSES, POINTS OUVERTS ET RISQUES, PART GÉNÉRÉE PAR IA (ici : aucune, sauf mention), SUITE PROPOSÉE.

## Règles d'écriture (pour ton rapport ; dans le texte de l'auteur, seule la règle des tirets s'applique)
N'utilise jamais le tiret cadratin ni le tiret demi-cadratin comme ponctuation. Aucun émoji. Gras au plus une fois par paragraphe. Pas de majuscule à chaque mot dans les titres français ; guillemets « ». Réponds dès la première phrase, sans résumé final ni question finale. Évite : crucial, essentiel, primordial, incontournable, robuste, fluide, optimiser, levier, au cœur de, témoigne de, écosystème, paysage, naviguer. Pas de « Ce n'est pas X, c'est Y », pas de question rhétorique suivie de sa réponse.

## L'entrée
Fichier `lot-N.txt` : texte extrait du PDF d'origine du livre (14 x 21 cm). Chaque page commence par `=== page F ===` (F = folio d'origine). Une ligne du fichier = une ligne visuelle de la page imprimée. Déjà fait par script : titres courants et folios retirés ; mots coupés en fin de ligne recollés (trait d'union rétabli dans les composés comme « c'est-à-dire », « apprends-moi ») ; mot coupé en bas de page recollé avec la page suivante. Les numéros de page `=== page F ===` ne doivent pas apparaître dans ta sortie.

## Les défauts à réparer
1. Paragraphes perdus. Rejoins les lignes d'un même paragraphe avec une espace. Repère : le texte est justifié sur environ 55 à 65 caractères ; une ligne nettement plus courte qui finit par une ponctuation finale termine un paragraphe. Juge au sens dans les cas douteux. Un paragraphe peut continuer d'une page à la suivante.
2. Listes déplacées. Dans le PDF d'origine, les listes à puces ont perdu leurs puces et l'extraction a envoyé tous les éléments de liste d'une page à la fin de cette page (juste avant `=== page suivante ===`), ou juste après une étiquette d'encadré. Remets chaque liste à sa place, en général juste après la phrase d'introduction de la même page qui finit par « : » et qui est suivie, dans le brut, d'un paragraphe sans rapport. Chaque élément sur sa propre ligne `- ` (une liste numérotée `1.` si les éléments sont numérotés). Un élément peut s'étendre sur plusieurs lignes du brut. Une liste peut être coupée entre deux pages : sa première partie est en fin de page N, la suite en fin de page N+1.
   Exemple réel (page 52) : le brut contient « Voici une proposition : » suivi de « Avant de commencer, choisis un moment fixe... », et en fin de page « Deux minutes pour remercier Dieu. / Trois minutes pour lire un passage biblique. / Trois minutes pour parler à Dieu de ce que tu as / lu. / Deux minutes pour rester en silence et réfléchir / devant Lui. ». Sortie attendue : « Voici une proposition : » puis les quatre éléments en liste, puis « Avant de commencer... ».
   Autre exemple (page 51) : juste après l'étiquette « P O U R M É D I T E R » viennent « choisir un moment de la journée où tu es plus éveillé, / plutôt que la dernière minute avant de dormir ; / lire à haute voix pour garder ton attention ; / te coucher un peu plus tôt si tu veux prier tôt le matin. » : ces trois éléments appartiennent à la liste annoncée plus haut dans la page (phrase finissant par « : », avant « Ces gestes sont simples »). Les questions qui suivent l'étiquette sont, elles, la liste de l'encadré « Pour méditer ».
3. Lettrines. En début de chapitre, la première lettre du texte est isolée sur une ligne au-dessus de l'étiquette et du titre (« L » ... « a vie chrétienne commence »). Recolle-la au premier mot.
4. Étiquettes en lettres espacées (« P R I È R E », « C H A P I T R E 3 », « P O U R M É D I T E R »...). Reconstitue-les et traduis-les en structure (ci-dessous). Une étiquette peut se poursuivre sur la ligne suivante, elle aussi espacée (« M O D È L E D E P R I È R E » puis « S A I N T - E S P R I T » : comprends le libellé au sens).
5. Titres sur plusieurs lignes : un titre de chapitre ou de section peut être coupé en deux lignes ; rejoins-le.

## Le format de sortie : Markdown Pandoc
- Liminaires : `# Dédicace {.liminaire}`, `# Remerciements {.liminaire}`, `# Avant-propos {.liminaire}`.
- Parties : `# Poser les fondements d’une vie de prière {.partie data-label="Partie I"}` puis le texte d'introduction de la partie s'il existe. Séparateur des annexes : `# Annexes {.partie}`.
- Chapitres : `# Quand la prière devient une corvée {.chapitre data-label="Chapitre 1"}`. Même forme pour `data-label="Introduction"`, `"Cas pratique"`, `"Conclusion"`, `"Annexe 1"`...
- Sections : `## 1. Pourquoi avons-nous parfois du mal à prier ?` (garde la numérotation de l'auteur). Niveau inférieur : `###`.
- Citation biblique présentée en bloc dans l'original (lignes qui commencent par « et forment un passage à part) : `> « Ainsi donc, frères, ... »`. Une citation courte dans une phrase reste dans le paragraphe.
- Encadrés : 
  ```
  ::: {.encadre data-label="Pour méditer"}
  - Première question ?
  - Deuxième question ?
  :::
  ```
  `data-label="Exercice pratique"` pour les exercices (si l'exercice a un titre comme « Dix minutes avec Dieu. », écris-le en premier paragraphe en gras : `**Dix minutes avec Dieu.**`). Un encadré se termine là où reprend le texte courant ou à la section suivante.
- Prières : `::: {.priere data-label="Prière"}` ... `:::` ; le libellé reprend l'étiquette en minuscules normales : « Prière », « Modèle de prière », « Prière d’ouverture », « Prière finale », etc. Garde les paragraphes de la prière, et « Amen. » s'il est présent.
- Tableaux : tableau Markdown à barres verticales quand le brut montre clairement des colonnes (durées, étapes, jours).
- Schéma ou plan dessiné dont il ne reste que des libellés épars : `::: {.schema data-label="Plan du tabernacle"}` avec les libellés en liste, dans l'ordre, et signale-le dans le rapport.
- Pages de journal à remplir (lignes de soulignés) : `::: {.journal}` ; chaque libellé (« Date : », « Ce que Dieu me montre : ») en paragraphe, chaque ligne d'écriture en paragraphe ne contenant que `[]{.ligne}`.
- Ne mets ni italique ni gras ailleurs que ci-dessus (l'original les a perdus ; on ne les invente pas). Ne t'occupe pas des espaces insécables ni des apostrophes : un script les traite.
- Le sommaire n'est pas à reproduire.

## Fidélité
Le texte reste celui de l'auteur, mot pour mot, dans l'ordre (à part le déplacement des listes). Un script comparera chaque mot de ta sortie au brut : tout mot ajouté, perdu ou modifié sera relevé. Une coquille évidente (lettre manquante, accord fautif) peut être corrigée, mais chaque correction doit figurer dans ton rapport (page, avant, après). Si une phrase te paraît tronquée ou un passage manquant, ne complète pas : mets `[À VÉRIFIER : ...]` et signale-le.
