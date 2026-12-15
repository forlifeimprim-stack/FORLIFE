# Rapport T01 : correction et vérification du texte (Amenan)

## STATUT

TERMINÉ. Les quatre critères de fin sont remplis. Le texte des citations bibliques n'a pas pu être comparé à la NFC (inaccessible en ligne) : les 132 citations sont listées pour contrôle par l'auteur.

## RÉSUMÉ

Le manuscrit est propre : aucune faute d'orthographe ni d'accord trouvée à la lecture complète des 22 fichiers, aucun tiret de ponctuation. Dix corrections ponctuelles ont été faites : trois points superflus après « ? », une locution (« régler son compte »), une majuscule (« une jeune Juive »), l'harmonisation « Internet », une référence fausse dans l'annexe (Néhémie 4.9 devient 4.3 en numérotation française) et trois faits corrigés (« grand recâblage » chez Haidt, coautrice de Dolto, titre exact de Chapman). Toute la typographie française a été appliquée (2 345 apostrophes, 1 354 espaces fines ou insécables). Toutes les références bibliques correspondent au passage évoqué. Les numéros d'urgence et le 116 sont exacts au 15/12/2026. Tous les renvois entre chapitres collent aux chapitres réels.

## FICHIERS

- `manuscrit/*-corrige.md` : 22 copies corrigées ; mêmes lignes que les originaux, structure Markdown intacte.
- `charte/style.md` : feuille de style complétée.
- `charte/lexique.txt` : mots ivoiriens, lieux, personnages, auteurs cités, sigles, noms bibliques.
- `corrections/releve.md` : 10 corrections (fichier, ligne, avant, après, règle), décompte typographique par fichier, faits vérifiés avec sources datées, renvois internes.
- `corrections/versets.md` : 132 citations (fichier, ligne, citation, référence, statut, note) et allusions sans guillemets.
- `corrections/questions.md` : 11 questions à l'auteur (Q1 à Q11).
- `corrections/comparaison.html` : comparaison mot à mot pour l'auteur.
- `corrections/ensemble-suggestions.md` et 10 fichiers `corrections/<chapitre>-suggestions.md` : tics et maladresses, sans toucher au texte.
- `corrections/outils/` : scripts de la recette (`corriger.py`, `releve.py`, `versets.py`, `comparaison.py`, `orthographe.py`).

## VÉRIFICATIONS

- `ls manuscrit/*-corrige.md | wc -l` : 22.
- `grep -n "—\|–" manuscrit/*-corrige.md` : aucune ligne (code 1). Même contrôle sur `charte/` et `corrections/` : aucune ligne.
- `grep -n "\[À COMPLÉTER\|\[À VÉRIFIER" manuscrit/*-corrige.md` : aucune ligne.
- `cmp` des 22 originaux de `.edition/manuscrit/` avec `../manuscrit/` : identiques, rien n'a été modifié.
- Contrôle de structure (script) : même nombre de lignes, mêmes titres `#`, `##`, `###`, mêmes « ⁂ », même nombre d'astérisques par ligne dans chaque paire original et copie.
- Contrôle des restes : aucune espace ordinaire avant ; : ! ? » ni après « dans les copies, aucune apostrophe droite.
- Recette rejouée depuis `.edition/` : sorties identiques (md5).
- Orthographe : lecture complète, plus un passage de pyspellchecker (dictionnaire français). Le dictionnaire LibreOffice n'a pas pu être téléchargé (dépôt GitHub bloqué par le réseau) ; aucun correcteur grammatical disponible (LanguageTool bloqué). Les 71 mots inconnus signalés sont des mots ivoiriens, des noms ou des anglicismes voulus.
- Faits vérifiés le 15/12/2026 : Haidt et le terme « Grand Recâblage » (Livres Hebdo, 19/01/2025) ; Dolto (catalogue Nantilus) ; Chapman (La Procure) ; 116 (AIP, 26/10/2026) ; 110, 111, 170, 185, 180 (Affaires mondiales Canada, SPF Affaires étrangères Belgique, guide du Québec à Abidjan, France Diplomatie) ; grossesses en milieu scolaire (Burkina24, APA News, 2025).
- Bible : bibleserver.com, bible.com et les sites bibliques sont refusés au téléchargement direct ; via l'outil de lecture web, la NFC n'est servie nulle part, seule la BFC 1997 l'est. Trois contrôles faits sur la BFC 1997 : Néhémie 4.3 (numérotation), Malachie 3.24 (24 versets), Luc 2.52.
- Page `comparaison.html` ouverte dans Chrome sans interface et regardée en capture : lisible, 10 lignes modifiées affichées.

## HYPOTHÈSES

- La NFC suit la numérotation française de la BFC (Malachie 3.24, Néhémie 4.3, titres de psaumes comptés). Le texte NFC lui-même n'a pas été vu.
- Apostrophe typographique ’ adoptée dans les copies (règle ajoutée à la charte).
- Pas de point après une citation finie par « ? », selon l'usage typographique courant.
- « Une jeune Juive » : « juive » lu comme nom. Si l'auteur l'entend comme adjectif (« une jeune fille juive »), revenir à la minuscule.
- Le « je vais réfléchir » de l'ado (chap. 12) et les « ne » explétifs sont gardés : ils se défendent et relèvent de la voix de l'auteur. Ils sont mis en suggestion.

## POINTS OUVERTS ET RISQUES

- Citations bibliques : 132 « non vérifiables » ; une vingtaine reprennent la Segond 1910 et diffèrent donc probablement de la NFC (Q1). Le livre ne doit pas partir en impression avant ce contrôle ; pour le PDF de lecture, le risque est seulement que des citations ne correspondent pas à la NFC. Solution plus rapide : autoriser bibleserver.com dans les réglages réseau de la session.
- Malachie 3.24 : si la NFC dit « réconciliera les pères avec leurs enfants » (comme la BFC 1997), l'épigraphe de la cinquième partie et deux passages s'appuient sur un mot absent (Q2).
- Points de fond laissés à l'auteur : « Tu es mon enfant bien-aimé » (Q3), versets cités deux fois avec des mots différents (Q4), « la racine » ou « une racine » (Q5), graphie des noms bibliques (Q6), « Quatre chantiers » après cinq éléments (Q7), « la moitié de sa fortune » (Q8).
- Accord de Bibli'O pour la reproduction des citations : toujours à demander avant impression commerciale (fiche projet).
- Les numéros d'urgence changent : la mention « Numéros à vérifier avant chaque réimpression » est conservée.
- Pour Affoué (T02) : les copies contiennent des espaces U+202F et U+00A0 ; la police et le moteur de composition doivent les rendre (EB Garamond les contient). Les épigraphes sont sur deux lignes sans ligne vide : en Markdown standard, elles fusionnent en un seul paragraphe ; prévoir un saut de ligne forcé à la composition.

## PART GÉNÉRÉE PAR IA

Aucun texte nouveau dans le livre. Les seules modifications du texte de l'auteur sont les dix corrections du relevé (quelques mots, dont l'ajout du nom « Catherine Dolto-Tolitch » et le changement de « Néhémie 4.9 » en « 4.3 »), plus la typographie. Ces corrections ont été faites par un agent IA. Les documents de travail (charte, relevé, questions, suggestions) ne vont pas dans le livre.

## SUITE PROPOSÉE

1. L'auteur répond aux questions Q1 à Q11, en commençant par le contrôle des citations sur sa NFC (ou autorise bibleserver.com pour que l'équipe le fasse).
2. Amenan reporte ses réponses dans les copies `-corrige.md` et met à jour `versets.md` (statut « conforme » ou « corrigé »).
3. T02 (Affoué) peut commencer la composition sur les copies `-corrige.md` sans attendre : les changements à venir porteront sur des mots dans des citations, pas sur la structure.
