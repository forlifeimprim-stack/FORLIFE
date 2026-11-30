# Budget estimatif de « Carnet Vital CI »

Rédigé par Samuel (contrôleur) le 30 novembre 2026, tâche T06. Document de travail à valider par la cheffe de projet et le porteur.

Les phases 1 à 3 (étude, produit minimum, pilote) coûteraient entre 237 914 600 et 538 127 150 FCFA hors taxes, imprévus de 10 % compris. Sur les cinq phases, la fourchette va de 1 485 314 600 à 7 534 127 150 FCFA, mais les phases 4 et 5 sont des ordres de grandeur à refaire après le pilote. En régime de croisière, l'exploitation nationale coûterait entre 263 271 800 et 612 915 600 FCFA par an.

La fourchette est large parce que trois paramètres ne sont pas encore connus : le niveau de salaire que le maître d'ouvrage acceptera, le tarif réel d'un hébergement souverain (aucun hébergeur ivoirien ne publie de grille) et la part du matériel que le ministère fournit déjà grâce au dossier patient informatisé (DPI) déployé par la DISD. Ce dernier point peut faire baisser fortement les phases 4 et 5.

## Conventions et hypothèses de calcul

Les montants sont en FCFA (XOF), sans décimales, hors taxes. Le régime de TVA applicable à un marché public de ce type est « à vérifier ».

Les montants en euros sont convertis à la parité fixe de 655,957 FCFA pour 1 euro (BCEAO), puis arrondis au millier. Le dollar valait entre 583,75 et 601,25 FCFA en novembre 2026 selon les cours BCEAO ; les équivalents en dollars ci-dessous utilisent 595 FCFA (Hypothèse, valeur médiane de ces cours).

Le coût employeur d'un salarié est pris égal à 1,25 fois le salaire brut. Hypothèse : charges patronales et avantages courants, taux CNPS exact « à vérifier ».

Durées retenues, en l'absence de `.projet/planning.md` au moment de la rédaction : phase 1, 6 mois ; phase 2, 9 mois (milieu de la fourchette 8 à 10 mois) ; phase 3, 6 mois ; phase 4, 12 mois ; phase 5, deux à trois ans. Si le planning d'Houphouet retient d'autres durées, le poste personnel se recalcule au prorata.

Périmètre du pilote (contexte, H10) : un CHU d'Abidjan, le SAMU, une compagnie du GSPM, une antenne CNTS. Hypothèse de parc pilote : 60 smartphones (secouristes et équipes mobiles) et 40 tablettes (urgences, CNTS), environ 300 personnes formées.

Les imprévus sont fixés à 10 % du sous-total de chaque phase, le haut de la fourchette demandée, parce que l'hébergement souverain et les connecteurs avec la CNAM, l'ONECI et le CNTS n'ont aucun prix de référence.

La rémunération propre de FOR LIFE en tant que porteur n'est pas incluse. Elle relève d'une négociation avec le ministère.

## Repères de prix utilisés

| Élément | Repère | Valeur retenue | Source |
|---|---|---|---|
| Chef de projet informatique | 800 000 à 1 400 000 FCFA brut par mois (« chef de projet IT ») | 800 000 à 1 400 000 | Africarrières [S1] |
| Développeur confirmé (web, mobile, back) | Développeur web 150 000 à 1 420 000, mobile 200 000 à 1 984 000 (GSA 2024/2025) ; programmeur C# 168 184 à 1 298 402 brut (Paylab) | 500 000 à 1 000 000 | [S2], [S3] |
| Administrateur systèmes, DevOps | 2 637 744 à 7 357 644 FCFA brut par an (Paylab, soit environ 220 000 à 613 000 par mois) ; 400 000 à 900 000 par mois (Africarrières) | 400 000 à 900 000 | [S4], [S1] |
| Architecte informatique | 223 024 à 2 156 739 FCFA brut par mois (Paylab) | 700 000 à 1 500 000 | [S5] |
| Analyste, testeur | Bas des grilles développeur ci-dessus | 300 000 à 600 000 | Hypothèse dérivée de [S2] |
| Médecin référent clinique, responsable sécurité (RSSI) | Aucune grille fiable trouvée | 1 000 000 à 1 500 000 (médecin) ; 800 000 à 1 500 000 (RSSI) | Hypothèse : profils rares, alignés sur le haut des grilles informatiques |
| Agent d'accompagnement terrain | Aucune grille trouvée | 250 000 à 400 000 | Hypothèse : profil technicien ou infirmier détaché |
| Smartphone Android d'entrée de gamme | Galaxy A16 environ 70 000 ; Galaxy A17 et Tecno Spark 20 environ 85 000 (Jumia CI, prix indicatifs) | 70 000 à 85 000 | [S6] |
| Tablette Android | Aucun prix en FCFA trouvé à Abidjan ; Tab A9 lancée à 169 CHF en Suisse en 2023 | 120 000 à 180 000 | Hypothèse, à confirmer par devis ; repère [S7] |
| Étui de protection | 5 420 à 7 000 FCFA (Jumia CI) | 5 420 à 7 000 | [S8] |
| Serveur dédié (environnements hors production) | 50 500 FCFA par mois (RISE-S) à 232 500 FCFA par mois, OVHcloud, vitrine Afrique | 50 500 à 232 500 | [S9] |
| Colocation ou cloud souverain en Côte d'Ivoire | Pas de tarif public (CenterServ, PAIX, Raxio, MainOne : devis) | 1 500 000 à 4 000 000 par mois pour deux sites | Hypothèse, à remplacer par devis [S10] |
| Test d'intrusion d'une application web | 8 900 à 34 600 € par application (Opsio) ; 5 000 à 15 000 € HT pour 5 à 10 jours (Kolonell) | 5 838 000 à 22 696 000 | [S11], [S12] |
| Consultant international (interopérabilité FHIR) | Taux journaliers d'experts sécurité en France 800 à 2 500 € (Opsio), aucun repère propre à FHIR | 600 à 1 000 € par jour | Hypothèse, prudente par rapport à [S11] |

Les serveurs OVHcloud ne sont pas forcément situés en Côte d'Ivoire. Ils ne servent ici qu'aux environnements de développement et de recette, avec des données fictives. La production doit être hébergée dans le pays (H8).

## Phase 1 : étude et conception (6 mois)

Personnel (coût employeur) : chef de projet 6 mois-personne, 6 000 000 à 10 500 000 ; architecte 6 mois, 5 250 000 à 11 250 000 ; médecin référent à mi-temps (3 mois), 3 750 000 à 5 625 000 ; analyste fonctionnel 6 mois, 2 250 000 à 4 500 000. Total 17 250 000 à 31 875 000.

Prestataires : étude juridique et préparation du dossier ARTCI par un cabinet, 5 000 000 à 15 000 000 (Hypothèse, aucun barème public trouvé ; les éventuels frais de dossier ARTCI sont « à vérifier ») ; expertise d'interopérabilité de 20 à 40 jours à 600 à 1 000 € par jour, 7 871 000 à 26 238 000 (Hypothèse sur le taux) ; ateliers et enquête terrain sur les quatre sites pilotes, 4 000 000 à 8 000 000 (Hypothèse). Total 16 871 000 à 49 238 000.

Matériel : 4 ordinateurs portables à 400 000 à 700 000 pièce, 1 600 000 à 2 800 000 (Hypothèse). Licences : outils collaboratifs et de maquettage, 500 000 à 1 500 000 (Hypothèse). Hébergement : un serveur de maquette pendant 6 mois, 303 000 à 804 000 [S9]. Déplacements : 2 000 000 à 4 000 000 (Hypothèse). Formation : 0 à 1 000 000 (Hypothèse, initiation FHIR de l'équipe). Communication : ateliers de restitution et dossier imprimé, 1 500 000 à 3 000 000 (Hypothèse).

## Phase 2 : réalisation du produit minimum (9 mois)

Personnel : chef de projet 9 mois, 9 000 000 à 15 750 000 ; architecte 9 mois, 7 875 000 à 16 875 000 ; quatre développeurs (deux back, un web, un mobile), 36 mois-personne, 22 500 000 à 45 000 000 ; un DevOps 9 mois, 4 500 000 à 10 125 000 ; un testeur 9 mois, 3 375 000 à 6 750 000 ; médecin référent à mi-temps, 5 625 000 à 8 437 500 ; RSSI à mi-temps, 4 500 000 à 8 437 500. Total 57 375 000 à 111 375 000.

Prestataires : test d'intrusion externe en boîte grise (web, API, application mobile), 5 838 000 à 22 696 000 [S11] ; développement des connecteurs côté partenaires (CNAM, ONECI, CNTS), 10 000 000 à 30 000 000 (Hypothèse, dépend des interfaces existantes) ; revue indépendante de sécurité clinique, 3 000 000 à 8 000 000 (Hypothèse) ; conception UX et tests avec des soignants, 3 000 000 à 6 000 000 (Hypothèse). Total 21 838 000 à 66 696 000.

Matériel : 6 ordinateurs portables, 2 400 000 à 4 200 000 (Hypothèse) ; 6 smartphones de test, 420 000 à 510 000 [S6] ; 2 tablettes de test, 240 000 à 360 000 (Hypothèse). Total 3 060 000 à 5 070 000.

Licences : socle logiciel libre envisagé (base de données, serveur FHIR, gestion des identités), donc pas de licence de base ; dépôt de code, supervision et suivi des tickets, 1 000 000 à 3 000 000 (Hypothèse). Hébergement : deux serveurs d'entrée de gamme à trois serveurs haut de gamme pendant 9 mois, 909 000 à 6 277 500 [S9]. Déplacements : 2 000 000 à 4 000 000 (Hypothèse). Formation de l'équipe (sécurité, FHIR) : 1 000 000 à 3 000 000 (Hypothèse). Communication : 1 000 000 à 2 000 000 (Hypothèse).

## Phase 3 : pilote (6 mois)

Personnel : chef de projet 6 mois, 6 000 000 à 10 500 000 ; architecte à mi-temps, 2 625 000 à 5 625 000 ; deux développeurs, 7 500 000 à 15 000 000 ; DevOps, 3 000 000 à 6 750 000 ; testeur à mi-temps, 1 125 000 à 2 250 000 ; médecin référent à mi-temps, 3 750 000 à 5 625 000 ; RSSI à mi-temps, 3 000 000 à 5 625 000 ; quatre agents d'accompagnement sur les sites, 24 mois-personne, 7 500 000 à 12 000 000. Total 34 500 000 à 63 375 000.

Prestataires : évaluation indépendante du pilote, 5 000 000 à 12 000 000 (Hypothèse) ; second test d'intrusion avant extension, 5 838 000 à 22 696 000 [S11]. Total 10 838 000 à 34 696 000.

Matériel : 60 smartphones, 4 200 000 à 5 100 000 [S6] ; 40 tablettes, 4 800 000 à 7 200 000 (Hypothèse) ; 100 étuis, 542 000 à 700 000 [S8] ; 10 onduleurs ou batteries de secours pour les postes fixes, 1 500 000 à 3 000 000 (Hypothèse, motivée par les délestages) ; impression de cartes d'urgence à QR code pour les patients du pilote, 1 000 000 à 3 000 000 (Hypothèse). Total 12 042 000 à 19 000 000.

Licences : gestion de flotte mobile (MDM) pour 100 appareils à 2 000 à 5 000 FCFA par appareil et par mois, 1 200 000 à 3 000 000 (Hypothèse) ; outils, 500 000 à 1 500 000 (Hypothèse). Total 1 700 000 à 4 500 000.

Hébergement et télécoms : production souveraine sur deux sites, 1 500 000 à 4 000 000 par mois, soit 9 000 000 à 24 000 000 (Hypothèse [S10]) ; mise en service, 2 000 000 à 5 000 000 (Hypothèse) ; module matériel de sécurité ou service de gestion de clés et certificats, 3 000 000 à 10 000 000 (Hypothèse) ; SMS et USSD pour le mode dégradé, 500 000 à 2 000 000 (Hypothèse) ; forfaits de données pour 100 terminaux à 5 000 à 10 000 FCFA par mois, 3 000 000 à 6 000 000 (Hypothèse). Total 17 500 000 à 47 000 000.

Déplacements : 3 000 000 à 6 000 000 (Hypothèse). Formation : 300 personnes à 15 000 à 30 000 FCFA par personne (salle, supports, pause), 4 500 000 à 9 000 000, plus formation de formateurs, 1 000 000 à 2 000 000 ; total 5 500 000 à 11 000 000 (Hypothèse). Communication auprès des patients et des services : 3 000 000 à 8 000 000 (Hypothèse).

## Synthèse des phases 1 à 3 par poste

| Poste | Phase 1 bas | Phase 1 haut | Phase 2 bas | Phase 2 haut | Phase 3 bas | Phase 3 haut | Total bas | Total haut |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Personnel | 17 250 000 | 31 875 000 | 57 375 000 | 111 375 000 | 34 500 000 | 63 375 000 | 109 125 000 | 206 625 000 |
| Prestataires | 16 871 000 | 49 238 000 | 21 838 000 | 66 696 000 | 10 838 000 | 34 696 000 | 49 547 000 | 150 630 000 |
| Matériel | 1 600 000 | 2 800 000 | 3 060 000 | 5 070 000 | 12 042 000 | 19 000 000 | 16 702 000 | 26 870 000 |
| Licences | 500 000 | 1 500 000 | 1 000 000 | 3 000 000 | 1 700 000 | 4 500 000 | 3 200 000 | 9 000 000 |
| Hébergement et télécoms | 303 000 | 804 000 | 909 000 | 6 277 500 | 17 500 000 | 47 000 000 | 18 712 000 | 54 081 500 |
| Déplacements | 2 000 000 | 4 000 000 | 2 000 000 | 4 000 000 | 3 000 000 | 6 000 000 | 7 000 000 | 14 000 000 |
| Formation | 0 | 1 000 000 | 1 000 000 | 3 000 000 | 5 500 000 | 11 000 000 | 6 500 000 | 15 000 000 |
| Communication | 1 500 000 | 3 000 000 | 1 000 000 | 2 000 000 | 3 000 000 | 8 000 000 | 5 500 000 | 13 000 000 |
| Sous-total | 40 024 000 | 94 217 000 | 88 182 000 | 201 418 500 | 88 080 000 | 193 571 000 | 216 286 000 | 489 206 500 |
| Imprévus 10 % | 4 002 400 | 9 421 700 | 8 818 200 | 20 141 850 | 8 808 000 | 19 357 100 | 21 628 600 | 48 920 650 |
| Total | 44 026 400 | 103 638 700 | 97 000 200 | 221 560 350 | 96 888 000 | 212 928 100 | 237 914 600 | 538 127 150 |

Soit environ 400 000 à 904 000 dollars. Le personnel représente 50 % (bas) à 42 % (haut) du sous-total ; le haut de fourchette est surtout tiré par les prestataires et l'hébergement souverain.

## Phases 4 et 5 : ordres de grandeur

La phase 4 (extension régionale, 12 mois) suppose deux régions sanitaires, 500 à 1 500 terminaux et 1 500 à 4 000 personnes formées (Hypothèse). Fourchettes par poste : personnel (équipe produit sur 12 mois et 10 à 20 accompagnants) 115 000 000 à 270 000 000 ; terminaux 40 000 000 à 225 000 000 ; hébergement et forfaits de données 54 000 000 à 240 000 000 ; formation 22 500 000 à 120 000 000 ; prestataires (test d'intrusion annuel, intégration aux logiciels hospitaliers, évaluation) 20 000 000 à 60 000 000 ; licences MDM 12 000 000 à 90 000 000 ; déplacements 10 000 000 à 25 000 000 ; communication 10 000 000 à 30 000 000. Sous-total 283 500 000 à 1 060 000 000, imprévus 28 350 000 à 106 000 000, total 311 850 000 à 1 166 000 000 FCFA.

La phase 5 (généralisation) est estimée entre 3 et 5 fois la phase 4, étalée sur deux à trois ans, soit 935 550 000 à 5 830 000 000 FCFA (Hypothèse). Ce multiplicateur ne repose sur aucun recensement : le nombre d'établissements à équiper, la part déjà équipée par le DPI (203 établissements selon la presse en juillet 2026 [S13]) et la couverture réseau doivent être établis pendant la phase 1.

| Phase | Bas | Haut |
|---|---:|---:|
| Phases 1 à 3 (détaillées) | 237 914 600 | 538 127 150 |
| Phase 4 (fourchette) | 311 850 000 | 1 166 000 000 |
| Phase 5 (fourchette) | 935 550 000 | 5 830 000 000 |
| Total phases 1 à 5 | 1 485 314 600 | 7 534 127 150 |

Comparaison avec des projets voisins, dont le périmètre est plus large (dossier médical complet ou numérisation de tout le système) : numérisation de la santé au Rwanda estimée à 34,3 millions de dollars (environ 20 milliards de FCFA) [S14] ; dossier médical électronique au Cameroun porté de 13,3 à 19,3 milliards de FCFA [S14] ; programme sénégalais de six projets numériques à 30 milliards de FCFA [S15] ; projet e-Health de Maurice à environ 13 millions de dollars [S14]. Ces montants viennent d'articles de presse et ne sont pas comparables ligne à ligne. Ils indiquent seulement que le haut de notre fourchette reste en dessous des programmes nationaux complets, ce qui est cohérent si Carnet Vital CI s'appuie sur le DPI existant au lieu de le refaire.

## Coût d'exploitation annuel en régime de croisière

Hypothèse : couverture nationale, parc de 3 000 terminaux dont 1 000 terminaux mobiles avec forfait (les établissements utilisant leur propre connexion), renouvellement d'un quart du parc par an.

| Poste annuel | Bas | Haut | Base |
|---|---:|---:|---|
| Équipe d'exploitation et de maintenance (chef de produit, 3 développeurs, 2 DevOps, RSSI et médecin à mi-temps, 4 agents de support) | 75 000 000 | 139 500 000 | Grilles ci-dessus, coût employeur |
| Hébergement souverain sur deux sites | 24 000 000 | 60 000 000 | Hypothèse [S10] |
| SMS, USSD, notifications | 2 000 000 | 10 000 000 | Hypothèse |
| Test d'intrusion et audit annuels | 5 838 000 | 22 696 000 | [S11] |
| Licences et MDM | 10 000 000 | 40 000 000 | Hypothèse |
| Renouvellement de 750 terminaux | 52 500 000 | 135 000 000 | [S6] et hypothèse tablette |
| Formation continue des nouveaux agents | 10 000 000 | 30 000 000 | Hypothèse |
| Forfaits de données pour 1 000 terminaux mobiles | 60 000 000 | 120 000 000 | Hypothèse |
| Sous-total | 239 338 000 | 557 196 000 | |
| Imprévus 10 % | 23 933 800 | 55 719 600 | |
| Total annuel | 263 271 800 | 612 915 600 | |

Pour situer l'ordre de grandeur, la presse rapporte un budget 2026 du ministère de la Santé de 808 milliards de FCFA [S16] ; l'exploitation représenterait 0,03 % à 0,08 % de ce montant. Le chiffre de 808 milliards n'a pas été vérifié dans la loi de finances.

## Pistes de financement

La piste la plus directe est le financement Banque mondiale approuvé le 30 avril 2026 : 225 millions de dollars pour la santé, la nutrition et la petite enfance, dont une plateforme nationale de santé numérique, cofinancé par le Mécanisme de financement mondial (GFF) [S17]. Carnet Vital CI aurait plus de chances en s'inscrivant comme composante de cette plateforme, via la DISD, qu'en demandant un financement séparé.

| Source | Ce que la recherche confirme | Pertinence pour Carnet Vital CI | Sources |
|---|---|---|---|
| Budget de l'État (MSHPCMU, DISD) | Le ministère déploie le DPI et le SIH par la DISD ; budget 2026 du ministère rapporté à 808 milliards de FCFA | Forte : maître d'ouvrage naturel, financement des coûts récurrents | [S13], [S16] |
| Banque mondiale | 225 millions de dollars approuvés le 30 avril 2026, avec plateforme nationale de santé numérique ; projet d'accélération digitale (PADCI) de 152 millions de dollars, hors santé | Forte | [S17], [S18] |
| CNAM | Gère la CMU ; l'identifiant CMU doit devenir le numéro de sécurité sociale unique. Aucun financement de projet e-santé par la CNAM trouvé | Moyenne : intérêt possible (examens redondants, fraude), à vérifier | [S19] |
| Fonds mondial | Allocation d'environ 293 millions d'euros pour la Côte d'Ivoire (rapport 2023) ; les subventions peuvent financer les systèmes d'information sanitaire (volet SRPS). Aucun financement d'un dossier d'urgence trouvé | Faible à moyenne : volets laboratoire et qualité des données, à vérifier avec le CCM | [S20], [S21] |
| Gavi | Stratégie d'information sanitaire numérique 2022 à 2025, centrée sur la vaccination | Faible, sauf volet carnet de vaccination | [S22] |
| OMS | Cadre de coopération 2026 à 2030 en préparation ; programme UE et OMS de 8 millions d'euros pour la transformation numérique en Afrique subsaharienne (2025 à 2028), sans mention explicite de la Côte d'Ivoire | Appui technique (normes, gouvernance) plutôt que financement | [S23], [S24] |
| Union européenne | Via le programme UE et OMS ci-dessus ; financement bilatéral e-santé en Côte d'Ivoire non trouvé | À vérifier | [S24] |
| BAD | Prêt du 30 janvier 2025 pour l'administration électronique (PARAE, 60 milliards de FCFA, cofinancement État). Aucun projet e-santé BAD trouvé | Faible, sauf brique d'identité ou d'interopérabilité de l'administration | [S25] |
| Coopération bilatérale | Partenariat de la DISD avec l'AP-HP pour le DPI (presse) | Appui technique | [S13] |
| Partenariat public-privé | CDC-CI Capital a investi 350 millions de FCFA dans l'entreprise e-santé ADES en octobre 2025, via un fonds financé par la Banque mondiale (PCCET) ; Santé CIV relie le paiement des soins aux opérateurs de paiement mobile | Possible pour les terminaux, la connectivité ou l'exploitation, sous réserve que l'État reste propriétaire des données (H2) | [S25], [S26] |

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
- [S14] Osiris et Ecomatin, coûts de projets voisins : https://www.osiris.sn/le-rwanda-numerisera-entierement-son-systeme-de-sante-d-ici-2024.html ; https://ecomatin.net/le-gouvernement-en-quete-dune-expertise-etrangere-pour-operationnaliser-la-digitalisation-des-dossiers-medicaux ; https://www.wearetech.africa/fr/fils/actualites/tech/maurice-accelere-la-numerisation-de-son-systeme-de-sante-avec-le-projet-e-health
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
