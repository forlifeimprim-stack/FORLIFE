# FORLIFE COM' — Synthèse du prévisionnel financier (2027-2029)

Fichier source : `Previsionnel_FORLIFE_COM.xlsx`. Le classeur contient 5 517 formules et zéro erreur après recalcul LibreOffice.
Montants en FCFA hors taxes, sauf la trésorerie, qui est en TTC. Chiffres du **scénario central**. Démarrage en janvier 2027.

## 1. Chiffres clés par année

| Indicateur | An 1 (2027) | An 2 (2028) | An 3 (2029) |
|---|---:|---:|---:|
| **Chiffre d'affaires HT** | **25 882 316** | **64 249 284** | **122 359 003** |
| · SaaS (École, Gestion, Connect) | 5 882 316 (23 %) | 25 849 284 (40 %) | 50 409 003 (41 %) |
| · Projets entreprises | 15 000 000 (58 %) | 23 400 000 (36 %) | 36 000 000 (29 %) |
| · Projets publics (État, collectivités) | 3 750 000 (14 %) | 12 000 000 (19 %) | 30 000 000 (25 %) |
| · Formation | 1 250 000 (5 %) | 3 000 000 (5 %) | 5 950 000 (5 %) |
| MRR de décembre | 1 270 554 | 2 628 635 | 4 899 685 |
| ARR de décembre | 15 246 644 | 31 543 615 | 58 796 215 |
| Clients SaaS actifs en décembre (écoles / PME / Connect) | 41 (16 / 15 / 9) | 78 (31 / 31 / 17) | 133 (49 / 52 / 32) |
| Charges de personnel (salaires et charges patronales) | 14 749 450 | 27 626 550 | 45 826 050 |
| **EBE** | **−515 279** | **15 695 299** | **36 247 526** |
| Marge d'EBE | −2,0 % | 24,4 % | 29,6 % |
| Dotations aux amortissements | 2 140 000 | 2 753 333 | 3 353 333 |
| **Résultat net** (label start-up : impôt = 0) | **−2 110 386** | **13 755 605** | **33 977 350** |
| Résultat net sans le label (impôt théorique) | −5 110 386 | 10 755 605 | 25 483 012 |
| CAF | −1 210 966 | 15 268 358 | 36 090 103 |
| **Trésorerie en fin d'année** | **3 941 183** | **10 373 428** | **32 071 110** |
| Trésorerie minimale de l'année | 1 054 579 (août 2027) | 3 154 675 | 9 030 130 |
| Seuil de rentabilité (CA HT) | 28 323 599 (non atteint) | 47 995 794 (fin septembre 2028) | 80 809 928 (fin août 2029) |
| Effectif en décembre (y compris 2 stagiaires) | 7 | 9 | 11 |
| Autonomie financière (capitaux propres / total du bilan) | 15 % | 62 % | 87 % |

Le premier EBE mensuel positif arrive en **juin 2027**. Dans le scénario central, la trésorerie reste positive les 36 mois, et
l'entreprise est rentable dès l'**année 2**. Les bilans prévisionnels sont équilibrés : l'écart est de 0 en fin d'année 1, 2 et 3.

## 2. Scénarios

Le sélecteur se trouve dans `Hypothèses!D5`. Les valeurs ci-dessous sont figées dans l'onglet Scénarios.

| Scénario | CA An1 / An2 / An3 | Résultat net An1 / An2 / An3 | Trésorerie minimale sur 36 mois |
|---|---|---|---|
| Prudent | 20,8 M / 51,0 M / 96,3 M | −6,5 M / +7,5 M / +19,0 M | **−5,1 M** (2028) |
| Central | 25,9 M / 64,2 M / 122,4 M | −2,1 M / +13,8 M / +34,0 M | +1,05 M (août 2027) |
| Ambitieux | 32,5 M / 81,4 M / 156,0 M | +3,7 M / +28,2 M / +61,5 M | +2,3 M |

Leviers du scénario prudent :
- nouveaux clients SaaS × 0,8 et churn × 1,3 ;
- projets × 0,85 et paniers × 0,95 ;
- délai de paiement des clients publics de 150 jours ;
- recrutements des années 2 et 3 reportés de 6 mois.

Même avec le report des recrutements, le scénario prudent a besoin d'environ **5 à 6 M de financement supplémentaire**
(découvert, ligne de crédit ou subvention complémentaire). Ce montant est à prévoir dans les discussions avec la banque.

## 3. Hypothèses majeures

- **Investissement de 15 000 000 conforme au cadrage**, à 1 près pour chaque poste :
  - 6 900 000 d'immobilisations : mobilier 1,2 M, informatique 3,2 M, MVP 2,5 M ;
  - 3 100 000 de charges de lancement : constitution 0,6 M, forfait cloud et API prépayé 1,5 M, marketing 1,0 M ;
  - 5 000 000 de fonds de roulement.
- **Financement conforme au cadrage** :
  - apport du fondateur de 2 M (1 M de capital et 1 M de compte courant) ;
  - prêt d'honneur de 3 M, à 0 %, remboursé de 2029 à 2031 ;
  - subvention de 4 M, encaissée en mars 2027 ;
  - emprunt de 6 M.
- **Emprunt** : 6 000 000 sur 36 mois, au taux de **11 %**, avec un différé de 6 mois pendant lequel seuls les intérêts sont payés.
  Ensuite, 30 mensualités de 229 668. Le coût total est de 1 280 051, frais de dossier de 1 % compris.
- **Amortissements** linéaires, en années pleines : informatique 3 ans, mobilier 5 ans, logiciel immobilisé 3 ans.
  La subvention est traitée en subvention d'investissement : 1 240 580 par an sont virés au résultat.
- **Prix du SaaS** (HT, par mois) :

  | Produit | An 1 | An 2 | An 3 |
  |---|---:|---:|---:|
  | École | 50 000 | 55 000 | 60 000 |
  | Gestion | 15 000 | 17 000 | 20 000 |
  | Connect | 25 000 | 25 000 | 28 000 |

  Les frais de mise en service sont offerts en année 1.
- **Churn mensuel** : 1 % pour École, avec 5 % de plus en juillet (fin de l'année scolaire) ; 3 % pour Gestion et Connect.
- **Saisonnalité scolaire** : 3 écoles pilotes converties en mai 2027 et 15 écoles abonnées à la rentrée de septembre 2027.
  Les signatures sont concentrées d'août à octobre.
- **Projets** : panier moyen entreprise de 750 k puis 900 k puis 1 M ; panier public de 1,9 M puis 3 M puis 5 M ;
  formation de 250 k à 350 k par session.
- **Encaissements** :
  - SaaS au comptant (Mobile Money) ;
  - projets entreprises : 50 % d'acompte et le solde à 30 jours ;
  - marchés publics : aucune avance et paiement à **120 jours** (90 jours dans le scénario ambitieux, 150 jours dans le prudent).
- **Équipe, conforme au cadrage** :
  - en 2027 : le fondateur (150 k brut), 2 développeurs, un designer, un chargé de support et 2 stagiaires ;
  - à partir de 2028 : un commercial (janvier) et un développeur mobile (juillet) ;
  - à partir de 2029 : un chef de projet et un DevOps.
- **Charges patronales** :
  - CNPS retraite employeur de 7,7 % ;
  - prestations familiales, maternité et accident du travail : 7,75 %, sur un salaire plafonné à 70 000 ;
  - contributions employeur de 2,8 % ;
  - CMU de 500 par salarié et par mois.
- **TVA de 18 %** :
  - exigible à l'encaissement et reversée le mois suivant ;
  - 60 % des charges externes portent une TVA récupérable.

## 4. Fiscalité (vérifications sur le web, décembre 2026)

| Point | Retenu dans le modèle | Source / statut |
|---|---|---|
| Label start-up numérique | Exonération de l'impôt sur les bénéfices pendant **3 ans** (2027 à 2029). Interrupteur dans `Hypothèses`, section 8 | Loi n° 2023-901 du 23/11/2023 ; annexe fiscale 2026 (JO du 31/12/2025) : exonération totale de l'impôt sur les bénéfices (réel) ou de la cotisation forfaitaire (microentreprise) pendant 3 ans après la labellisation, plus exonération de la TOB et de l'IRC sur les intérêts. Le dispositif exclut la zone franche VITIB. Sources : [Sika Finance](https://www.sikafinance.com/marches/cote-divoire-un-coup-de-pouce-fiscal-pour-accelerer-lessor-des-startups_59008), [Deloitte](https://blog.avocats.deloitte.fr/cote-divoire-les-principales-mesures-de-la-loi-de-finances-pour-2026/), [APA News](https://fr.apanews.net/?p=276548), [texte de la loi (UVCI)](https://uvci.edu.ci/portail/externes/documents/textes_officiels/loi-2023-901-promotion-des-startups-numeriques1.pdf). **À vérifier** : article exact, couverture de l'IMF |
| Régime fiscal | **Réel simplifié (RSI) sur option** : TVA facturable, exigée par les clients publics et les grandes entreprises | Le CA (25 à 142 M TTC) relève normalement de la microentreprise (50 à 200 M TTC, 7 % ou 5 % avec un CGA, selon l'annexe 2021). L'option pour le RSI est ouverte à tous depuis l'annexe 2024 ([allAfrica](https://fr.allafrica.com/stories/202401170300.html), [Connection ivoirienne](https://connectionivoirienne.net/2021/03/12/deux-nouveaux-regimes-dimposition-en-cote-divoire-impots/)). **Seuils 2026-2027 à vérifier** |
| Impôt sur les bénéfices | 25 %, avec imputation des déficits | Selon la consigne. Calculé « pour mémoire » malgré l'exonération du label |
| IMF | 0,5 % du CA, minimum de 3 000 000 | **À vérifier** pour le RSI. Utilisé seulement si le label n'est pas obtenu |
| Patente | Exonération la 1re année, puis 0,5 % du CA N−1 et 18,5 % de la valeur locative | **À vérifier** auprès de la DGI |
| CNPS | Voir la section 3 | [CLEISS, taux au 01/01/2025](https://www.cleiss.fr/docs/cotisations/cotedivoire.html), [guide du cotisant CNPS](https://www.cnps.ci/wp-content/uploads/2021/04/GUIDE-DU-COTISANT.pdf). **À revérifier** pour 2027, notamment le plafond de 70 000 alors que le SMIG est de 75 000 |
| Taux de l'emprunt | 11 % | Tarifs BICICI de janvier 2026 : moyen terme PME ≈ 9 %, crédit de trésorerie 14,5 % ([BICICI](https://bicici.ci/documents/d/website-bicici/01-bicici-conditions_pme_janvier-2026-091226)) ; taux de l'usure dans l'[avis BCEAO 007-12-2025](https://www.bceao.int/index.php/fr/reglementations/avis-no007-12-2025-aux-etablissements-de-credit-et-aux-institutions-de). **À vérifier** selon la garantie |

## 5. Écarts au cadrage

1. **CA légèrement supérieur aux objectifs** : 25,9 M, 64,2 M et 122,4 M, soit +3,5 %, +7 % et +2 %. Le CA est calculé
   à partir des volumes et des prix, et non imposé. La part du SaaS en année 1 est de 23 % au lieu de 20 %, parce que l'objectif
   de 15 écoles en septembre 2027 génère à lui seul environ 4 M. En année 3, la part du SaaS est de 41 % au lieu de 40 %.
2. **Apport de 2 M** : il est réparti entre 1 M de capital (montant du cadrage pour une SARLU) et 1 M de compte courant d'associé.
3. **Subvention** : elle est comptabilisée en subvention d'investissement et non en produit d'exploitation, pour rester
   prudent et conforme au SYSCOHADA. Elle est supposée encaissée en mars 2027.
4. **Calendrier des embauches** : certains recrutements sont décalés pour que la trésorerie reste positive.
   - En 2027 : 2e développeur en avril, designer en mai, 2e stagiaire en septembre.
   - En 2028 : développeur mobile en juillet.
   Les postes et les années de recrutement restent ceux du cadrage.
5. **Onglet supplémentaire** « Calculs mensuels » (CA et charges par mois, en HT). Il alimente le compte de résultat,
   la trésorerie et le point mort. Le plan de trésorerie couvre **36 mois** et non 12 : l'année 1 est mise en évidence et
   la suite sert au tableau de bord et aux bilans de contrôle.
6. **Investissements complémentaires autofinancés**, hors budget de 15 M : 2,0 M en 2028 et 1,8 M en 2029.
7. **Simplification du sélecteur** : il est placé dans l'onglet Hypothèses, parce que toutes les saisies (en bleu) doivent
   y figurer. L'onglet Scénarios l'affiche et présente le comparatif figé des 3 scénarios.

## 6. Points à vérifier en priorité

- Obtention effective du label, son calendrier et le point de départ des 3 ans. Sans label, le résultat net est réduit
  de 3,0 M en 2028 et de 8,5 M en 2029.
- Choix entre microentreprise et réel simplifié avec l'expert-comptable, et application de la TVA aux abonnements des écoles.
- Délais de paiement effectifs du Trésor et des mairies. Chaque mois supplémentaire immobilise environ 1 M en 2028
  et 3 M en 2029. Possibilité d'une avance de démarrage sur les marchés publics.
- Taux et garantie du prêt bancaire, et différé du prêt d'honneur.
- Date de versement de la subvention : elle est indispensable en mars 2027, sinon la trésorerie devient négative au printemps 2027.
- Taux de la CNPS, de l'ITS patronal, de la FDFP et de la CMU, et niveaux de salaires du marché.
- Coûts réels des SMS et de l'API WhatsApp (Meta) par client.

## 7. Mettre à jour le comparatif des scénarios

Le tableau B de l'onglet Scénarios contient des valeurs figées. Pour le mettre à jour après une modification des hypothèses :
1. Choisir chaque scénario dans `Hypothèses!D5`.
2. Relever la partie A de l'onglet Scénarios.
3. Recopier les valeurs dans le tableau B.
