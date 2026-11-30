# Budget estimatif de « Carnet Vital CI »

Rédigé par Samuel (contrôleur) le 30 novembre 2026, tâche T06. Version alignée sur `.projet/planning.md` (Houphouet) et `.projet/charte.md` (Aundjuè). Document de travail à valider par la cheffe de projet et le porteur.

Les phases 1 à 3 (cadrage, produit minimum, pilote, soit M1 à M27) coûteraient entre 347 154 500 et 872 168 550 FCFA hors taxes, imprévus de 10 % compris. Sur les phases 1 à 5 (M1 à M62), la fourchette va de 1 594 554 500 à 5 993 658 550 FCFA ; les phases 4 et 5 sont des ordres de grandeur à refaire après le pilote. Une fois la généralisation terminée, l'exploitation coûterait entre 395 986 800 et 1 718 745 600 FCFA par an. La phase 0 (présentation au ministère) est à la charge du porteur et chiffrée à part.

Le bas de chaque fourchette correspond à la durée de base du planning et aux prix bas ; le haut correspond à la durée engagée (marges de phase consommées) et aux prix hauts. Les imprévus de 10 % couvrent donc l'incertitude sur les prix, et la marge de délai est déjà dans le haut de fourchette.

Trois paramètres expliquent l'écart : les salaires que le maître d'ouvrage acceptera, le tarif réel d'un hébergement souverain (aucun hébergeur ivoirien ne publie de grille) et le coût récurrent des terminaux (gestion de flotte et forfaits de données), qui domine le haut de fourchette des phases 4 et 5. La part du matériel déjà fournie par le dossier patient informatisé (DPI) de la DISD peut faire baisser fortement ces deux dernières phases.

## Conventions et hypothèses de calcul

Les montants sont en FCFA (XOF), sans décimales, hors taxes. Le régime de TVA applicable à ce marché est « à vérifier ». Les montants en euros sont convertis à la parité fixe de 655,957 FCFA pour 1 euro (BCEAO [S27]), arrondis au millier. Les équivalents en dollars utilisent 595 FCFA (Hypothèse : valeur médiane des cours BCEAO de novembre 2026, entre 583,75 et 601,25).

Coût employeur = 1,25 fois le salaire brut (Hypothèse : charges patronales et avantages courants, taux CNPS exact « à vérifier »).

Durées et effectifs : ceux du planning. Phase 1, M1 à M7 (6 mois de base, 7 engagés, 6,8 ETP) ; phase 2, M8 à M17 (8 et 10 mois, 17,3 ETP) ; phase 3, M18 à M27 (8 et 10 mois, 15,3 ETP) ; phase 4, M28 à M41 (12 et 14 mois, 25,5 ETP) ; phase 5, M42 à M62 (18 et 21 mois, 31,5 ETP). Le volet institutionnel (M2 à M12) est couvert par le juriste compté dans les phases 1 et 2.

Périmètre du pilote : cinq structures (un CHU d'Abidjan, le SAMU, une compagnie du GSPM, une antenne du CNTS, une pharmacie ou un laboratoire, objectif O5 de la charte). Hypothèse de parc pilote : 60 smartphones et 40 tablettes, environ 300 personnes formées.

Support 24 h sur 24 dès le pilote, à la demande de la cheffe de projet : 3 ETP en astreinte tournante pendant le pilote (effectif du planning), 6 en phase 4, 10 en phase 5 et en exploitation. Hypothèse de salaire : 250 000 à 400 000 FCFA brut, majoré de 20 % pour les nuits, week-ends et astreintes, soit 300 000 à 480 000 (majoration réglementaire « à vérifier »). Avec 3 ETP, il s'agit d'une astreinte joignable par téléphone, pas d'une présence permanente : couvrir 168 heures par semaine sur place demande au moins 5 ETP (Hypothèse : environ 40 heures par personne et par semaine, plus les congés). Ce point est signalé en risque R19 (`.projet/risques.md`).

La rémunération propre de FOR LIFE en tant que porteur n'est pas incluse ; elle relève de la contractualisation (tâche T1.2 du planning).

## Repères de prix utilisés

| Élément | Repère | Valeur retenue (brut mensuel ou prix unitaire) | Source |
|---|---|---|---|
| Chef de projet informatique | 800 000 à 1 400 000 FCFA brut par mois (« chef de projet IT ») | 800 000 à 1 400 000 | Africarrières [S1] |
| Développeurs back-end, web, mobile | Développeur web 150 000 à 1 420 000, mobile 200 000 à 1 984 000 (GSA 2024/2025) ; programmeur C# 168 184 à 1 298 402 brut (Paylab) | 500 000 à 1 000 000 | [S2], [S3] |
| DevOps, administrateur de bases de données | Administrateur systèmes 2 637 744 à 7 357 644 FCFA brut par an (Paylab, environ 220 000 à 613 000 par mois) ; 400 000 à 900 000 par mois (Africarrières) | 400 000 à 900 000 | [S4], [S1] |
| Architecte | 223 024 à 2 156 739 FCFA brut par mois (Paylab) | 700 000 à 1 500 000 | [S5] |
| Analyste métier, testeur | Bas des grilles développeur | 300 000 à 600 000 | Hypothèse dérivée de [S2] |
| Coordinateur de déploiement | Aucune grille trouvée | 500 000 à 900 000 | Hypothèse, entre analyste et chef de projet |
| Designer UI/UX | Aucune grille fiable trouvée | 400 000 à 800 000 | Hypothèse |
| Médecin référent, responsable sécurité, juriste données | Aucune grille fiable trouvée | 1 000 000 à 1 500 000 (médecin) ; 800 000 à 1 500 000 (sécurité, juriste) | Hypothèse : profils rares, alignés sur le haut des grilles informatiques |
| Formateurs | Aucune grille trouvée | 300 000 à 500 000 | Hypothèse |
| Support 24 h sur 24 | Aucune grille trouvée | 300 000 à 480 000 (majoration de 20 % incluse) | Hypothèse |
| Smartphone Android d'entrée de gamme | Galaxy A16 environ 70 000 ; Galaxy A17 et Tecno Spark 20 environ 85 000 (Jumia CI, prix indicatifs) | 70 000 à 85 000 | [S6] |
| Tablette Android | Aucun prix en FCFA trouvé à Abidjan ; Tab A9 lancée à 169 CHF en Suisse en 2023 | 120 000 à 180 000 | Hypothèse, à confirmer par devis ; repère [S7] |
| Étui de protection | 5 420 à 7 000 FCFA (Jumia CI) | 5 420 à 7 000 | [S8] |
| Ordinateur portable de travail | Aucun repère relevé | 400 000 à 700 000 | Hypothèse |
| Serveur dédié (environnements hors production) | 50 500 FCFA par mois (RISE-S) ; 134 000 et 232 500 FCFA par mois pour des gammes supérieures (OVHcloud, vitrine Afrique) | 50 500 à 232 500 par mois | [S9] |
| Production souveraine en Côte d'Ivoire (deux sites) | Pas de tarif public (CenterServ, PAIX, Raxio, MainOne : sur devis) | 1 500 000 à 4 000 000 par mois pendant le pilote ; 2 000 000 à 5 000 000 ensuite | Hypothèse, à remplacer par devis [S10] |
| Test d'intrusion d'une application web | 8 900 à 34 600 € par application (Opsio) ; 5 000 à 15 000 € HT pour 5 à 10 jours (Kolonell) | 5 838 000 à 22 696 000 | [S11], [S12] |
| Expert international en interopérabilité FHIR | Taux journaliers d'experts sécurité en France 800 à 2 500 € (Opsio), aucun repère propre à FHIR | 600 à 1 000 € par jour | Hypothèse, prudente par rapport à [S11] |
| Gestion de flotte mobile (MDM) | Aucun tarif relevé | 2 000 à 5 000 FCFA par appareil et par mois | Hypothèse |
| Forfait de données par terminal | Aucun tarif relevé | 5 000 à 10 000 FCFA par mois | Hypothèse |
| Formation d'un utilisateur (salle, supports, pause) | Aucun barème relevé | 15 000 à 30 000 FCFA par personne | Hypothèse |

Les serveurs OVHcloud ne sont pas forcément situés en Côte d'Ivoire : ils ne servent qu'aux environnements de développement et de test, sur données synthétiques (hypothèse P2 du planning). La production est hébergée dans le pays (exigence E10 de la charte).

## Coût mensuel des équipes par phase

Calcul : somme des ETP du planning multipliés par le salaire brut de leur profil, puis coefficient employeur de 1,25.

| Phase | ETP | Brut mensuel bas | Brut mensuel haut | Coût employeur mensuel bas | Coût employeur mensuel haut |
|---|---:|---:|---:|---:|---:|
| 0. Présentation | 1,7 | 1 460 000 | 2 450 000 | 1 825 000 | 3 062 500 |
| 1. Cadrage | 6,8 | 4 470 000 | 8 170 000 | 5 587 500 | 10 212 500 |
| 2. Produit minimum | 17,3 | 8 940 000 | 17 250 000 | 11 175 000 | 21 562 500 |
| 3. Pilote | 15,3 | 7 190 000 | 13 240 000 | 8 987 500 | 16 550 000 |
| 4. Extension | 25,5 | 11 350 000 | 20 880 000 | 14 187 500 | 26 100 000 |
| 5. Généralisation | 31,5 | 13 300 000 | 24 000 000 | 16 625 000 | 30 000 000 |
| Exploitation pérenne | 23,2 | 9 710 000 | 17 800 000 | 12 137 500 | 22 250 000 |

L'équipe d'exploitation pérenne est une hypothèse du contrôleur : chef de produit 1, médecin 0,5, architecte 0,5, développeurs 4, DBA 1, DevOps 2, sécurité 1, testeur 1, juriste 0,2, formateurs 2, support 24 h sur 24 10.

## Phase 0 : présentation et accord de principe (M-2 à M0, à la charge du porteur)

1,7 ETP pendant 3 mois (base) à 6 mois (haut de la fourchette du planning) : 5 475 000 à 18 375 000 ; impression du dossier et déplacements, 1 000 000 à 3 000 000 (Hypothèse). Total 6 475 000 à 21 375 000 FCFA. Ce montant n'entre pas dans les totaux ci-dessous, puisqu'aucune dépense publique n'est engagée avant l'accord écrit (sortie de phase 0 du planning).

## Phase 1 : cadrage et conception détaillée (M1 à M7)

Personnel : 6 mois à 5 587 500, soit 33 525 000 ; 7 mois à 10 212 500, soit 71 487 500.

Prestataires : avis d'un cabinet local sur des points juridiques précis (le juriste données étant dans l'équipe), 2 000 000 à 6 000 000 (Hypothèse ; frais éventuels de la demande ARTCI sur Certinum « à vérifier ») ; expertise d'interopérabilité de 20 à 40 jours à 600 à 1 000 € par jour, 7 871 000 à 26 238 000 (Hypothèse sur le taux) ; ateliers terrain avec le SAMU, le GSPM, le CHU, le CNTS, la CNAM, les pharmacies et laboratoires (T1.3), 4 000 000 à 8 000 000 (Hypothèse). Total 13 871 000 à 40 238 000.

Matériel : 7 ordinateurs portables, 2 800 000 à 4 900 000 (Hypothèse). Licences : outils collaboratifs et de maquettage, 500 000 à 1 500 000 (Hypothèse). Hébergement : un serveur de maquette, 6 mois à 50 500 (303 000) à 7 mois à 134 000 (938 000) [S9]. Déplacements : 2 000 000 à 4 000 000 (Hypothèse). Formation (initiation FHIR) : 0 à 1 000 000 (Hypothèse). Communication (restitutions, dossier imprimé) : 1 500 000 à 3 000 000 (Hypothèse).

## Phase 2 : réalisation du produit minimum (M8 à M17)

Personnel : 8 mois à 11 175 000, soit 89 400 000 ; 10 mois à 21 562 500, soit 215 625 000.

Prestataires : audit de sécurité externe (T2.16), 3 000 000 à 10 000 000 (Hypothèse) ; test d'intrusion indépendant web, API et mobile (T2.17), 5 838 000 à 22 696 000 [S11] ; contre-test (T2.19), 1 000 000 à 3 000 000 (Hypothèse) ; développement des connecteurs côté CNAM, ONECI, CNTS et laboratoires, 10 000 000 à 30 000 000 (Hypothèse, dépend des interfaces existantes) ; revue indépendante de sécurité clinique, 3 000 000 à 8 000 000 (Hypothèse) ; tests d'usage sur le terrain, 1 000 000 à 3 000 000 (Hypothèse). Total 23 838 000 à 76 696 000.

Matériel : 11 ordinateurs portables supplémentaires, 4 400 000 à 7 700 000 (Hypothèse) ; 6 smartphones de test, 420 000 à 510 000 [S6] ; 2 tablettes de test, 240 000 à 360 000 (Hypothèse). Total 5 060 000 à 8 570 000.

Licences : socle logiciel libre envisagé, donc pas de licence de base ; dépôt de code, supervision et suivi des tickets, 1 000 000 à 3 000 000 (Hypothèse).

Hébergement : environnements de développement, test et préproduction, de deux serveurs d'entrée de gamme pendant 8 mois (808 000) à trois serveurs haut de gamme pendant 10 mois (6 975 000) [S9] ; mise en service de la production souveraine (T2.20), 2 000 000 à 5 000 000 (Hypothèse) ; location de la production de M12 à M15 (4 mois à 1 500 000, soit 6 000 000) ou jusqu'à M17 (6 mois à 4 000 000, soit 24 000 000) (Hypothèse) ; module matériel de sécurité ou service de gestion de clés et certificats, 3 000 000 à 10 000 000 (Hypothèse). Total 11 808 000 à 45 975 000.

Déplacements : 2 000 000 à 4 000 000 (Hypothèse). Formation : équipe (sécurité, FHIR) 1 000 000 à 3 000 000, formation des formateurs (T2.21) 1 000 000 à 2 000 000 ; total 2 000 000 à 5 000 000 (Hypothèse). Communication : 1 000 000 à 2 000 000 (Hypothèse).

## Phase 3 : pilote et évaluation (M18 à M27)

Personnel : 8 mois à 8 987 500, soit 71 900 000 ; 10 mois à 16 550 000, soit 165 500 000.

Prestataires : évaluation indépendante du pilote, 5 000 000 à 12 000 000 (Hypothèse) ; second test d'intrusion avant extension, 5 838 000 à 22 696 000 [S11]. Total 10 838 000 à 34 696 000.

Matériel : 60 smartphones, 4 200 000 à 5 100 000 [S6] ; 40 tablettes, 4 800 000 à 7 200 000 (Hypothèse) ; 100 étuis, 542 000 à 700 000 [S8] ; 10 onduleurs ou batteries de secours, 1 500 000 à 3 000 000 (Hypothèse, motivée par les délestages) ; cartes d'urgence à QR code pour les patients du pilote, 1 000 000 à 3 000 000 (Hypothèse) ; 3 téléphones d'astreinte, 210 000 à 255 000 [S6]. Total 12 252 000 à 19 255 000.

Licences : MDM pour 100 appareils, 8 mois à 2 000 (1 600 000) à 10 mois à 5 000 (5 000 000) ; outils, 500 000 à 1 500 000 ; outil de tickets du support 24 h sur 24, 500 000 à 1 500 000 (Hypothèses). Total 2 600 000 à 8 000 000.

Hébergement et télécoms : production sur deux sites, 8 mois à 1 500 000 (12 000 000) à 10 mois à 4 000 000 (40 000 000) ; SMS et USSD du mode dégradé, 500 000 à 2 000 000 ; forfaits de données pour 100 terminaux, 4 000 000 à 10 000 000 ; ligne téléphonique du support 24 h sur 24 à 50 000 à 150 000 par mois, 400 000 à 1 500 000 (Hypothèses). Total 16 900 000 à 53 500 000.

Déplacements : 3 000 000 à 7 000 000 (Hypothèse). Formation de 300 utilisateurs : 4 500 000 à 9 000 000 (Hypothèse). Communication auprès des patients et des services : 3 000 000 à 8 000 000 (Hypothèse).

Le support 24 h sur 24 du pilote coûte à lui seul 10 110 000 à 21 255 000 FCFA hors imprévus : 3 ETP (9 000 000 à 18 000 000, inclus dans le personnel), la ligne téléphonique, l'outil de tickets et les téléphones d'astreinte. Passer à une présence permanente de 5 ETP ajouterait 6 000 000 à 12 000 000 (Hypothèse, même grille).

## Synthèse des phases 1 à 3 par poste

| Poste | Phase 1 bas | Phase 1 haut | Phase 2 bas | Phase 2 haut | Phase 3 bas | Phase 3 haut | Total bas | Total haut |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Personnel | 33 525 000 | 71 487 500 | 89 400 000 | 215 625 000 | 71 900 000 | 165 500 000 | 194 825 000 | 452 612 500 |
| Prestataires | 13 871 000 | 40 238 000 | 23 838 000 | 76 696 000 | 10 838 000 | 34 696 000 | 48 547 000 | 151 630 000 |
| Matériel | 2 800 000 | 4 900 000 | 5 060 000 | 8 570 000 | 12 252 000 | 19 255 000 | 20 112 000 | 32 725 000 |
| Licences | 500 000 | 1 500 000 | 1 000 000 | 3 000 000 | 2 600 000 | 8 000 000 | 4 100 000 | 12 500 000 |
| Hébergement et télécoms | 303 000 | 938 000 | 11 808 000 | 45 975 000 | 16 900 000 | 53 500 000 | 29 011 000 | 100 413 000 |
| Déplacements | 2 000 000 | 4 000 000 | 2 000 000 | 4 000 000 | 3 000 000 | 7 000 000 | 7 000 000 | 15 000 000 |
| Formation | 0 | 1 000 000 | 2 000 000 | 5 000 000 | 4 500 000 | 9 000 000 | 6 500 000 | 15 000 000 |
| Communication | 1 500 000 | 3 000 000 | 1 000 000 | 2 000 000 | 3 000 000 | 8 000 000 | 5 500 000 | 13 000 000 |
| Sous-total | 54 499 000 | 127 063 500 | 136 106 000 | 360 866 000 | 124 990 000 | 304 951 000 | 315 595 000 | 792 880 500 |
| Imprévus 10 % | 5 449 900 | 12 706 350 | 13 610 600 | 36 086 600 | 12 499 000 | 30 495 100 | 31 559 500 | 79 288 050 |
| Total | 59 948 900 | 139 769 850 | 149 716 600 | 396 952 600 | 137 489 000 | 335 446 100 | 347 154 500 | 872 168 550 |

Soit environ 583 000 à 1 466 000 dollars. Le personnel représente 62 % (bas) à 57 % (haut) du sous-total.

## Phases 4 et 5 : ordres de grandeur

Phase 4 (extension régionale, M28 à M41). Hypothèse : deux vagues, 500 à 1 500 terminaux, 1 500 à 4 000 personnes formées. Personnel : 12 mois à 14 187 500 (170 250 000) à 14 mois à 26 100 000 (365 400 000). Terminaux 40 000 000 à 225 000 000 ; hébergement (2 000 000 à 5 000 000 par mois) et forfaits de données 54 000 000 à 280 000 000 ; formation 22 500 000 à 120 000 000 ; prestataires (test d'intrusion, intégration DHIS2 et logiciels hospitaliers, évaluation) 20 000 000 à 60 000 000 ; MDM et outils 13 000 000 à 108 000 000 ; déplacements 10 000 000 à 30 000 000 ; communication 10 000 000 à 30 000 000. Sous-total 339 750 000 à 1 218 400 000, imprévus 33 975 000 à 121 840 000, total 373 725 000 à 1 340 240 000 FCFA.

Phase 5 (généralisation, M42 à M62). Hypothèse : 2 000 à 6 000 terminaux supplémentaires, 5 000 à 15 000 personnes formées, 1 000 à 3 000 terminaux mobiles avec forfait. Personnel : 18 mois à 16 625 000 (299 250 000) à 21 mois à 30 000 000 (630 000 000). Terminaux 160 000 000 à 900 000 000 ; hébergement 36 000 000 à 105 000 000 ; forfaits de données 90 000 000 à 630 000 000 ; formation 75 000 000 à 450 000 000 ; prestataires (audits annuels, intégrations) 30 000 000 à 90 000 000 ; MDM 54 000 000 à 472 500 000 ; déplacements 20 000 000 à 60 000 000 ; communication nationale 30 000 000 à 100 000 000. Sous-total 794 250 000 à 3 437 500 000, imprévus 79 425 000 à 343 750 000, total 873 675 000 à 3 781 250 000 FCFA.

Ces deux phases ne reposent sur aucun recensement : le nombre d'établissements à équiper, la part déjà équipée par le DPI (203 établissements selon la presse en juillet 2026 [S13]) et la couverture réseau doivent être établis pendant la phase 1.

| Phase | Bas | Haut |
|---|---:|---:|
| Phases 1 à 3 (détaillées) | 347 154 500 | 872 168 550 |
| Phase 4 (fourchette) | 373 725 000 | 1 340 240 000 |
| Phase 5 (fourchette) | 873 675 000 | 3 781 250 000 |
| Total phases 1 à 5 | 1 594 554 500 | 5 993 658 550 |
| Pour mémoire, phase 0 (porteur) | 6 475 000 | 21 375 000 |

Comparaison avec des projets voisins, au périmètre plus large (dossier médical complet ou numérisation de tout le système) : numérisation de la santé au Rwanda estimée à 34,3 millions de dollars (environ 20 milliards de FCFA) [S14] ; dossier médical électronique au Cameroun porté de 13,3 à 19,3 milliards de FCFA [S14] ; programme sénégalais de six projets numériques à 30 milliards de FCFA [S15] ; projet e-Health de Maurice à environ 13 millions de dollars [S14]. Ces montants viennent d'articles de presse et ne se comparent pas ligne à ligne. Ils montrent que le haut de notre fourchette reste en dessous des programmes nationaux complets, ce qui est cohérent avec l'hypothèse A2 de la charte (couche d'urgence au-dessus des DPI existants, pas un nouveau DPI).

## Coût d'exploitation annuel en régime de croisière (après J6)

Hypothèse : parc national de 2 600 (bas) à 7 600 (haut) terminaux, dont 1 000 à 3 000 terminaux mobiles avec forfait, les établissements utilisant leur propre connexion ; renouvellement d'un quart du parc par an.

| Poste annuel | Bas | Haut | Base |
|---|---:|---:|---|
| Équipe d'exploitation, 23,2 ETP, dont support 24 h sur 24 de 10 ETP (45 000 000 à 72 000 000) | 145 650 000 | 267 000 000 | Grilles ci-dessus, coût employeur |
| Hébergement souverain sur deux sites | 24 000 000 | 60 000 000 | Hypothèse [S10] |
| SMS, USSD, notifications | 2 000 000 | 10 000 000 | Hypothèse |
| Test d'intrusion et audit de sécurité annuels (T5.4) | 8 838 000 | 32 696 000 | [S11] et hypothèse |
| MDM et outils | 63 400 000 | 459 000 000 | Hypothèse |
| Renouvellement d'un quart des terminaux | 45 500 000 | 342 000 000 | [S6] et hypothèse tablette |
| Formation continue des nouveaux agents | 10 000 000 | 30 000 000 | Hypothèse |
| Forfaits de données des terminaux mobiles | 60 000 000 | 360 000 000 | Hypothèse |
| Ligne téléphonique du support 24 h sur 24 | 600 000 | 1 800 000 | Hypothèse |
| Sous-total | 359 988 000 | 1 562 496 000 | |
| Imprévus 10 % | 35 998 800 | 156 249 600 | |
| Total annuel | 395 986 800 | 1 718 745 600 | |

Le haut de fourchette vient pour moitié de la gestion de flotte et des forfaits de données. Ce sont les deux lignes à négocier en premier : tarif MDM au volume, et accès gratuit à la plateforme chez les opérateurs mobiles (à étudier, piste PPP ci-dessous). La presse rapporte un budget 2026 du ministère de la Santé de 808 milliards de FCFA [S16] ; l'exploitation en représenterait 0,05 % à 0,21 %. Le chiffre de 808 milliards n'a pas été vérifié dans la loi de finances.

## Pistes de financement

La piste la plus directe est le financement Banque mondiale approuvé le 30 avril 2026 : 225 millions de dollars pour la santé, la nutrition et la petite enfance, dont une plateforme nationale de santé numérique, cofinancé par le Mécanisme de financement mondial (GFF) [S17]. Carnet Vital CI aurait plus de chances en s'inscrivant comme composante de cette plateforme, via la DISD, qu'en demandant un financement séparé. Le payeur reste une question ouverte de la charte (Q3).

| Source | Ce que la recherche confirme | Pertinence pour Carnet Vital CI | Sources |
|---|---|---|---|
| Budget de l'État (MSHPCMU, DISD) | Le ministère déploie le DPI et le SIH par la DISD ; budget 2026 du ministère rapporté à 808 milliards de FCFA | Forte : maître d'ouvrage, financement des coûts récurrents | [S13], [S16] |
| Banque mondiale | 225 millions de dollars approuvés le 30 avril 2026, avec plateforme nationale de santé numérique ; projet d'accélération digitale (PADCI) de 152 millions de dollars, hors santé | Forte | [S17], [S18] |
| CNAM | Gère la CMU ; l'identifiant CMU doit devenir le numéro de sécurité sociale unique. Aucun financement de projet e-santé par la CNAM trouvé | Moyenne : intérêt possible (examens redondants, fraude), à vérifier | [S19] |
| Fonds mondial | Allocation d'environ 293 millions d'euros pour la Côte d'Ivoire (rapport 2023) ; les subventions peuvent financer les systèmes d'information sanitaire (volet SRPS). Aucun financement d'un dossier d'urgence trouvé | Faible à moyenne : volets laboratoire et qualité des données, à vérifier avec le CCM | [S20], [S21] |
| Gavi | Stratégie d'information sanitaire numérique 2022 à 2025, centrée sur la vaccination | Faible, sauf volet carnet de vaccination | [S22] |
| OMS | Cadre de coopération 2026 à 2030 en préparation ; programme UE et OMS de 8 millions d'euros pour la transformation numérique en Afrique subsaharienne (2025 à 2028), sans mention explicite de la Côte d'Ivoire | Appui technique (normes, gouvernance) plutôt que financement | [S23], [S24] |
| Union européenne | Via le programme UE et OMS ci-dessus ; financement bilatéral e-santé en Côte d'Ivoire non trouvé | À vérifier | [S24] |
| BAD | Prêt du 30 janvier 2025 pour l'administration électronique (PARAE, 60 milliards de FCFA, cofinancement État). Aucun projet e-santé BAD trouvé | Faible, sauf brique d'identité ou d'interopérabilité de l'administration | [S25] |
| Coopération bilatérale | Partenariat de la DISD avec l'AP-HP pour le DPI (presse) | Appui technique | [S13] |
| Partenariat public-privé | CDC-CI Capital a investi 350 millions de FCFA dans l'entreprise e-santé ADES en octobre 2025, via un fonds financé par la Banque mondiale (PCCET) ; Santé CIV relie le paiement des soins aux opérateurs de paiement mobile | Possible pour les terminaux, la connectivité ou l'exploitation, sous réserve que l'État reste propriétaire des données (E13) | [S25], [S26] |

## Sources

Les pages ont été consultées par moteur de recherche le 30 novembre 2026. L'ouverture directe de plusieurs sites (banquemondiale.org, sikafinance.com, koaci.com) était bloquée depuis l'environnement de travail ; les chiffres qui en dépendent proviennent des extraits de résultats et sont à confirmer sur la page.

- [S1] Africarrières, grille des salaires Côte d'Ivoire : https://africarrieres.com/cote-divoire/fr/guide/marche-emploi/grille-salaires
- [S2] Digital Mag, grille des salaires du numérique (Grey Search Africa) : https://digitalmag.ci/cote-divoire-voici-la-grille-des-salaires-des-travailleurs-dans-le-secteur-du-numerique/
- [S3] Paylab, programmeur C# : https://www.paylab.com/ci/salaires/technologie-de-l-information/csharp-programmeur?lang=fr
- [S4] Paylab, administrateur systèmes : https://www.paylab.com/ci/salaryinfo/information-technology/systems-administrator
- [S5] Paylab, architecte informatique : https://www.paylab.com/ci/salaires/technologie-de-l-information/architecte-informatique?lang=fr
- [S6] Jumia CI, guide d'achat smartphones : https://www.jumia.ci/blog/?p=1 et https://www.jumia.ci/blog/?p=280
- [S7] Samsung Suisse, lancement Tab A9 : https://news.samsung.com/ch_fr/samsung-galaxy-tab-a9-et-galaxy-tab-a9-dans-les-magasins-suisses-des-aujourdhui
- [S8] Jumia CI, étuis Tab A9 : https://www.jumia.ci/generic-etui-de-protection-rabattable-support-cuir-pour-samsung-galaxy-tab-a9-a9-plus-11-2023-29642662.html et https://www.jumia.ci/generic-etui-arabat-samsung-galaxy-tab-a9-plus-11-anti-choc-30695490.html
- [S9] OVHcloud, serveurs dédiés (prix en FCFA) : https://www.ovhcloud.com/fr-sn/bare-metal/prices/
- [S10] Centres de données à Abidjan : https://www.datacentermap.com/ivory-coast/abidjan/ et https://datacenters.com/centerserv-abibjan
- [S11] Opsio, coût d'un test d'intrusion : https://opsiocloud.com/fr/knowledge-base/what-is-the-average-cost-of-a-pentest/
- [S12] Kolonell, prix d'un test d'intrusion d'application web : https://kolonell.com/fr/blog/test-intrusion-application-web-cout-2026
- [S13] Koaci, numérisation du système de santé (10 juillet 2026) : https://www.koaci.com/index.php/article/2026/07/10/cote-divoire/sante/cote-divoire-numerisation-du-systeme-de-sante-abidjan-devient-la-capitale-africaine-de-linnovation-medicale_198464.html ; Sika Finance, DPI : https://www.sikafinance.com/marches/cote-divoire-sante-le-dossier-patient-informatise-interconnecte-258-hopitaux_64481
- [S14] Osiris, Ecomatin et We Are Tech, coûts de projets voisins : https://www.osiris.sn/le-rwanda-numerisera-entierement-son-systeme-de-sante-d-ici-2024.html ; https://ecomatin.net/le-gouvernement-en-quete-dune-expertise-etrangere-pour-operationnaliser-la-digitalisation-des-dossiers-medicaux ; https://www.wearetech.africa/fr/fils/actualites/tech/maurice-accelere-la-numerisation-de-son-systeme-de-sante-avec-le-projet-e-health
- [S15] Osiris, programme sénégalais : https://www.osiris.sn/trente-milliards-pour-digitaliser-le-systeme-de-sante-senegalais.html
- [S16] Koaci, budget 2026 du ministère de la Santé : https://www.koaci.com/index.php/article/2026/04/10/cote-divoire/sante/cote-divoire-ministere-de-la-sante-808-milliards-pour-2026-et-cap-sur-une-gestion-plus-rigoureuse-pour-un-systeme-sanitaire-plus-performant_195734.html
- [S17] Banque mondiale, communiqué du 30 avril 2026 : https://www.banquemondiale.org/fr/news/press-release/2026/04/30/world-bank-approves-225-million-to-improve-health-nutrition-and-early-childhood-services-for-millions-in-cote-d-ivoire ; AllAfrica : https://fr.allafrica.com/stories/202605010470.html
- [S18] Osiris, PADCI : https://osiris.sn/cote-d-ivoire-152-millions-pour-accelerer-la-transformation-numeriqueh.html
- [S19] CNAM Côte d'Ivoire, présentation ID4Africa 2026 : https://id4africa.com/2026/files/T5-1-S3-3-CNAM-Cote-d_Ivoire-FINAL.pdf
- [S20] Fonds mondial, rapport du Bureau de l'Inspecteur général : https://www.theglobalfund.org/media/13521/oig_gf-oig-23-018_report_fr.pdf
- [S21] Fonds mondial, cadre d'amélioration de la qualité des données : https://resources.theglobalfund.org/media/15269/cr_2024-11-25-data-quality-improvement-framework_presentation_fr.pdf
- [S22] Gavi, stratégie d'information sanitaire numérique 2022 à 2025 : https://www.gavi.org/fr/actualites/librarie-de-documents/strategie-information-sanitaire-numerique-gavi-2022-2025
- [S23] OMS Afrique, cadre de coopération 2026 à 2030 : https://www.afro.who.int/fr/countries/cote-divoire/news/cadre-de-cooperation-oms-cote-divoire-2026-2030-innovation-et-alignement-strategique
- [S24] OMS Afrique, rapport de réunion (programme UE et OMS) : https://www.afro.who.int/sites/default/files/2025-10/Rapport%20de%20la%20r%C3%A9union_version%20finale.pdf
- [S25] Digital Mag, projets numériques et PARAE : https://digitalmag.ci/?p=44566 ; Koaci, CDC-CI Capital et ADES : https://www.koaci.com/article/2025/10/14/cote-divoire/sante/cote-divoire-e-sante-cdc-ci-capital-injecte-350-millions-fcfa-dans-ades-pour-moderniser-les-soins-connectes_191124.html
- [S26] FinDev Gateway, Santé CIV : https://www.findevgateway.org/fr/blog/2025/12/la-cote-divoire-franchit-une-etape-majeure-avec-sante-civ-la-plateforme-numerique-de
- [S27] BCEAO, cours de référence des devises : https://www.bceao.int/fr/cours/cours-de-reference-des-principales-devises-contre-franc-cfa
