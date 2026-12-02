# FORLIFE COM' — Plan de mise en œuvre des 90 premiers jours

**Période :** lundi 14 décembre 2026 → vendredi 19 mars 2027 (14 semaines)  
**Référence :** `00_CADRAGE_HYPOTHESES.md` — montants en FCFA HT ; « à vérifier » = hypothèse à confirmer.  
**Version tableur + Gantt jusqu'à décembre 2027 :** `Retroplanning_FORLIFE_COM.xlsx` (même source de données).

## 1. Ce que les 90 jours doivent produire

| # | Résultat attendu au 19 mars 2027 | Indicateur de réussite |
|---|---|---|
| 1 | Société créée et en règle | RCCM, DFE, CNPS, compte bancaire, comptes marchands Mobile Money, déclarations ARTCI déposées |
| 2 | Financement de démarrage sécurisé | ≥ 5 000 000 encaissés (apport + love money), 5 dossiers de subvention/concours, dossier bancaire déposé |
| 3 | Équipe en place | 2 développeurs, 1 designer, 1 chargé·e support, 2 stagiaires |
| 4 | Outils opérationnels | GitHub, cloud (préproduction + production), WhatsApp Business API, agrégateur Mobile Money, SMS |
| 5 | FORLIFE École v0.9 en production | 3 écoles pilotes paramétrées, 1er paiement Mobile Money réel, bulletins du 2e trimestre générés |
| 6 | FORLIFE Gestion en construction | Sprint 1 livré ; 10 PME pilotes engagées par lettre |
| 7 | Porte ouverte à la mairie | Audience obtenue, note de proposition de démonstrateur remise |

## 2. Responsables

| Code | Rôle |
|---|---|
| KKE | Kouadio Koffi Elisée, fondateur |
| DEV1 | Développeur·se full-stack n° 1 (lead technique) |
| DEV2 | Développeur·se full-stack n° 2 |
| DES | Designer UI/UX & marketing |
| SUP | Chargé·e support & implantation |
| CPT | Comptable externe |
| STG | Stagiaires (ESATIC, UVCI, INP-HB) |
| NOT | Notaire / conseil juridique |

> Le fondateur porte seul les semaines 1 à 4. Le développeur n° 1 et le designer arrivent le 11 janvier, le développeur n° 2 le 1er février, le/la chargé·e support le 1er mars.

## 3. Plan semaine par semaine

Chaque tâche apparaît dans la semaine où elle **démarre** ; la colonne « Fin » indique sa date d'achèvement. Les jalons sont en gras.

### Semaine 1 — du 14/12 au 18/12/2026 · Décider et lancer

**Objectif :** Forme juridique arbitrée, offres d'emploi publiées, local identifié, plan de trésorerie prêt.

| ID | Tâche | Resp. | Fin | Budget | Livrable |
|---|---|---|---|---:|---|
| A1 | Arbitrer SARLU ou SAS (rendez-vous notaire + comptable, simulation coûts et entrée d'investisseurs) | KKE + CPT | 18/12 | — | Note de décision signée (forme, capital, répartition) |
| A2 | Vérifier la disponibilité du nom « FORLIFE COM' » (CEPICI) et faire une recherche d'antériorité OAPI | KKE | 18/12 | — | Certificat de disponibilité + rapport de recherche |
| B1 | Plan de trésorerie 12 mois + tableau de suivi des financements | KKE + CPT | 18/12 | — | Fichier trésorerie partagé |
| C1 | Publier les offres (2 développeurs, designer) : LinkedIn, Educarriere, Emploi.ci, écoles, groupes tech | KKE | 25/12 | 50 000 | Offres en ligne + 60 candidatures visées |
| D1 | Choisir le local (bureau à Bingerville ou coworking), caution, aménagement, mobilier | KKE | 08/01 | 1 200 000 | Bail signé, 6 postes de travail installés |
| J1 | Comité hebdomadaire (lundi 8 h) : avancement, trésorerie, risques | KKE | 19/03 | — | Compte rendu d'une page chaque lundi |
| | **Total engagé dans la semaine** | | | **1 250 000** | |

### Semaine 2 — du 21/12 au 25/12/2026 · Constituer la société

**Objectif :** Statuts rédigés, capital déposé, premiers entretiens. Semaine courte (Noël) : prévoir les rendez-vous notaire avant le 24.

| ID | Tâche | Resp. | Fin | Budget | Livrable |
|---|---|---|---|---:|---|
| A3 | Rédiger les statuts, déposer le capital (1 000 000) en banque, déclaration notariée de souscription | KKE + NOT | 08/01 | 200 000 | Statuts signés + attestation de dépôt du capital |
| B2 | Apport du fondateur : 2 000 000 (dont 1 000 000 de capital) | KKE | 08/01 | — | Virement sur le compte de la société |
| B3 | Love money / prêt d'honneur (objectif 3 000 000) : 15 contacts, rencontres, conventions de prêt écrites | KKE | 29/01 | — | Conventions signées (montant, durée, différé) |
| C2 | Tri, tests techniques, entretiens (évaluateur technique externe pour les développeurs) | KKE | 08/01 | 100 000 | Grilles d'entretien remplies, 2 finalistes par poste |
| E1 | Noms de domaine (.ci et .com), messagerie professionnelle, gestionnaire de mots de passe | KKE | 25/12 | 100 000 | Domaines enregistrés, comptes nominatifs |
| G1 | Cartographie : 60 écoles privées (Bingerville, Abidjan Est) et 100 PME (effectif, contact, outil actuel) | STG + KKE | 15/01 | 50 000 | Fichier de prospection qualifié |
| | **Total engagé dans la semaine** | | | **450 000** | |

*En cours :* C1, D1, J1.

### Semaine 3 — du 28/12 au 01/01/2027 · Équiper

**Objectif :** Achat du matériel, cartographie des écoles et PME. Administrations au ralenti (Nouvel An) : avancer sur ce qui ne dépend que de nous.

| ID | Tâche | Resp. | Fin | Budget | Livrable |
|---|---|---|---|---:|---|
| D2 | Acheter 4 ordinateurs (16 Go, SSD 512 Go), 2 smartphones de test (Android entrée et milieu de gamme), onduleurs | KKE | 08/01 | 3 200 000 | Matériel inventorié, garanties enregistrées |
| | **Total engagé dans la semaine** | | | **3 200 000** | |

*En cours :* A3, B2, B3, C2, D1, G1, J1.

### Semaine 4 — du 04/01 au 08/01/2027 · Recruter et écouter

**Objectif :** Choix des recrues, comptable mandaté, début des entretiens de découverte. Les écoles reprennent les cours : premiers rendez-vous.

| ID | Tâche | Resp. | Fin | Budget | Livrable |
|---|---|---|---|---:|---|
| A8 | Lettre de mission du comptable externe (SYSCOHADA, régime fiscal, déclarations mensuelles) | CPT | 15/01 | — | Lettre de mission signée (75 000 / mois, budget fonds de roulement) |
| B4 | Candidatures concours, subventions et incubateurs (objectif 4 000 000 ; calendriers à vérifier) | KKE + DES | 26/02 | 50 000 | 5 dossiers déposés + pitch deck |
| C5 | Conventions de stage : 2 stagiaires développement (gratification 60 000 / mois) | KKE | 22/01 | — | 2 conventions signées (budget MVP) |
| D3 | Internet fibre + routeur 4G de secours (2 opérateurs) | KKE | 08/01 | — | Connexion active (60 000 / mois, fonds de roulement) |
| F1 | Découverte terrain : 10 entretiens directeurs d'école + 10 patrons de PME, collecte de bulletins, reçus et factures | KKE + DES | 22/01 | 100 000 | Synthèse des besoins + 20 fiches d'entretien |
| H1 | Étude de la mairie de Bingerville : services (état civil, taxes, urbanisme), organigramme, programme triennal, élus clés | KKE | 29/01 | — | Fiche « compte » mairie |
| | **Total engagé dans la semaine** | | | **150 000** | |

*En cours :* A3, B2, B3, C2, D1, D2, G1, J1.

### Semaine 5 — du 11/01 au 15/01/2027 · Immatriculer et accueillir

**Objectif :** Dépôt CEPICI, arrivée du développeur n° 1 et du designer, premières visites d'écoles.

| ID | Tâche | Resp. | Fin | Budget | Livrable |
|---|---|---|---|---:|---|
| A4 | Immatriculation au guichet unique CEPICI : RCCM, DFE / IDU, immatriculation employeur CNPS | KKE | 22/01 | 100 000 | RCCM, DFE, numéro employeur CNPS |
| C3 | Prise de poste du développeur n° 1 (lead technique) | DEV1 | 15/01 | — | Contrat signé, accès ouverts, plan 30 jours |
| C4 | Prise de poste du designer UI/UX & marketing (mi-temps jusqu'en avril) | DES | 15/01 | — | Contrat signé |
| E2 | Organisation GitHub (dépôts privés, protections de branches, GitHub Projects), Figma | DEV1 | 15/01 | 50 000 | Organisation créée, règles de revue actives |
| G2 | Visites et démonstrations sur maquettes : 25 écoles (après la reprise des cours) | KKE | 19/02 | 200 000 | 25 démos, 3 conventions pilotes écoles signées |
| | **Total engagé dans la semaine** | | | **350 000** | |

*En cours :* A8, B3, B4, C5, F1, G1, H1, J1.

### Semaine 6 — du 18/01 au 22/01/2027 · Poser le socle

**Objectif :** Socle technique et cloud, maquettes, identité des produits ; RCCM attendu en fin de semaine.

| ID | Tâche | Resp. | Fin | Budget | Livrable |
|---|---|---|---|---:|---|
| A4J | **JALON — Société immatriculée** | KKE | 22/01 | — | RCCM en main |
| E3 | Cloud : serveurs préproduction et production, stockage des sauvegardes, supervision | DEV1 | 29/01 | 300 000 | Environnements opérationnels + procédure de restauration testée |
| F2 | Spécifications validées + maquettes Figma des parcours clés (École puis Gestion) | DES + DEV1 | 05/02 | — | Maquettes cliquables validées par 2 écoles et 2 PME |
| F3 | Socle technique : dépôt, intégration continue, authentification, multi-établissements, rôles, journal d'audit | DEV1 | 05/02 | 300 000 | Socle déployé en préproduction (revue d'architecture externe) |
| I1 | Identité des produits : logos FORLIFE École / Gestion / Connect, déclinaison de la charte | DES | 29/01 | — | Kit de marque |
| | **Total engagé dans la semaine** | | | **600 000** | |

*En cours :* A4, B3, B4, C5, F1, G2, H1, J1.

### Semaine 7 — du 25/01 au 29/01/2027 · Ouvrir les comptes

**Objectif :** Banque, comptes marchands, WhatsApp Business et agrégateur Mobile Money (possibles grâce au RCCM), dépôt OAPI.

| ID | Tâche | Resp. | Fin | Budget | Livrable |
|---|---|---|---|---:|---|
| A5 | Compte bancaire professionnel + comptes marchands Orange Money, MTN MoMo, Moov Money, Wave | KKE | 05/02 | 50 000 | RIB + identifiants marchands |
| A6 | Dépôt de la marque FORLIFE (classe 42, puis 9 et 35) à l'OAPI via un mandataire agréé | KKE + NOT | 05/02 | 250 000 | Récépissé de dépôt OAPI |
| E4 | WhatsApp Business Platform (API Cloud Meta) : vérification d'entreprise, numéro dédié, modèles de messages | DEV1 + KKE | 19/02 | 100 000 | Modèles approuvés, envoi test réussi |
| E5 | Agrégateur Mobile Money : comparer CinetPay, PayDunya et alternatives (frais, délais de reversement, API), KYC, bac à sable | KKE + DEV1 | 12/02 | — | Grille comparative + compte marchand validé |
| | **Total engagé dans la semaine** | | | **400 000** | |

*En cours :* B3, B4, E3, F2, F3, G2, H1, I1, J1.

### Semaine 8 — du 01/02 au 05/02/2027 · Renforcer l'équipe

**Objectif :** Développeur n° 2, recrutement support, courrier à la mairie, prospection PME, kit commercial.

| ID | Tâche | Resp. | Fin | Budget | Livrable |
|---|---|---|---|---:|---|
| A7 | Déclarations ARTCI des traitements de données (élèves mineurs, clients PME) + registre des traitements | KKE + DEV1 | 19/02 | — | Récépissés ARTCI (frais à vérifier, pris sur la réserve) |
| C6 | Prise de poste du développeur n° 2 | DEV2 | 05/02 | — | Contrat signé |
| C7 | Recrutement du / de la chargé·e support & implantation | KKE | 19/02 | 30 000 | Contrat signé, prise de poste le 1er mars |
| E6 | Fournisseur SMS (comparatif local), achat d'un premier lot de crédits SMS | DEV1 | 12/02 | 150 000 | Compte SMS + nom d'expéditeur FORLIFE validé |
| G3 | Prospection PME : 40 rencontres (Bingerville, Riviera, Anyama, Grand-Bassam) | KKE + SUP | 12/03 | 150 000 | 10 lettres d'engagement pilotes PME |
| H2 | Courrier de demande d'audience au Maire (copie Secrétaire général) + plaquette GovTech | KKE + DES | 05/02 | 30 000 | Courrier déposé avec accusé |
| I2 | Kit commercial : plaquettes, vidéo de démo (voix off FOR LIFE), page produits sur le site | DES | 19/02 | 300 000 | Plaquettes imprimées + vidéo 90 s + page web |
| | **Total engagé dans la semaine** | | | **660 000** | |

*En cours :* A5, A6, B4, E4, E5, F2, F3, G2, J1.

### Semaine 9 — du 08/02 au 12/02/2027 · Construire (sprint 1)

**Objectif :** Premier sprint FORLIFE École, contrats types, réseaux sociaux, dossier bancaire.

| ID | Tâche | Resp. | Fin | Budget | Livrable |
|---|---|---|---|---:|---|
| A9 | Contrat d'abonnement SaaS, CGU / CGV, accord de traitement des données (DPA), convention pilote | KKE + NOT | 26/02 | 150 000 | 4 modèles de contrats relus par un juriste |
| B5 | Dossier de crédit bancaire / microfinance de 6 000 000 avec garantie (fonds de garantie à vérifier) | KKE + CPT | 19/03 | 75 000 | Dossier complet déposé dans 2 établissements |
| F4 | MVP FORLIFE École — sprint 1 : élèves, classes, inscriptions, frais de scolarité | DEV1 + DEV2 + STG | 19/02 | 360 000 | Démo de fin de sprint |
| I3 | Lancement des réseaux sociaux (12 premières publications, LinkedIn inclus) | DES + KKE | 19/03 | 150 000 | 12 publications, 300 abonnés LinkedIn visés |
| | **Total engagé dans la semaine** | | | **735 000** | |

*En cours :* A7, B4, C7, E4, E5, E6, G2, G3, I2, J1.

### Semaine 10 — du 15/02 au 19/02/2027 · Signer les pilotes

**Objectif :** 3 conventions écoles signées, dossier label, inscription aux marchés publics.

| ID | Tâche | Resp. | Fin | Budget | Livrable |
|---|---|---|---|---:|---|
| A10 | Dossier de demande du label « start-up numérique » (texte, organisme et pièces à vérifier) | KKE | 12/03 | — | Dossier déposé + accusé de réception |
| G2J | **JALON — 3 écoles pilotes signées** | KKE | 19/02 | — | 3 conventions |
| H3 | Rencontre exploratoire : écouter les irritants (état civil, recouvrement des taxes de marché) | KKE | 05/03 | — | Compte rendu + interlocuteur technique désigné |
| H4 | Inscription fournisseur et veille des marchés publics (DGMP / SIGMAP, ARMP — à vérifier) | KKE | 26/02 | — | Compte fournisseur + alerte hebdomadaire |
| | **Total engagé dans la semaine** | | | **—** | |

*En cours :* A7, A9, B4, B5, C7, E4, F4, G2, G3, I2, I3, J1.

### Semaine 11 — du 22/02 au 26/02/2027 · Encaisser (sprint 2)

**Objectif :** Paiement Mobile Money et relances parents, démonstrateur FORLIFE Connect. Congés de février possibles : vérifier les dates.

| ID | Tâche | Resp. | Fin | Budget | Livrable |
|---|---|---|---|---:|---|
| F5 | MVP FORLIFE École — sprint 2 : paiement Mobile Money, reçus, relances SMS / WhatsApp parents | DEV1 + DEV2 + STG | 05/03 | — | Paiement réel de bout en bout en préproduction |
| F10 | FORLIFE Connect : démonstrateur WhatsApp (FAQ + prise de commande) à partir du moteur existant | KKE + DEV2 | 12/03 | — | Démo vidéo de 2 minutes |
| | **Total engagé dans la semaine** | | | **—** | |

*En cours :* A9, A10, B4, B5, G3, H3, H4, I3, J1.

### Semaine 12 — du 01/03 au 05/03/2027 · Faire venir le marché

**Objectif :** Arrivée du support, petit-déjeuner du numérique, sprint 1 FORLIFE Gestion, rencontre mairie.

| ID | Tâche | Resp. | Fin | Budget | Livrable |
|---|---|---|---|---:|---|
| F7 | MVP FORLIFE Gestion — sprint 1 : clients, produits, stock, devis et factures | DEV2 + STG | 12/03 | — | Démo de fin de sprint |
| I4 | « Petit-déjeuner du numérique » à Bingerville : 30 directeurs d'école et patrons de PME | KKE + DES | 05/03 | 250 000 | 30 participants, 10 rendez-vous de démo |
| | **Total engagé dans la semaine** | | | **250 000** | |

*En cours :* A10, B5, F5, F10, G3, H3, I3, J1.

### Semaine 13 — du 08/03 au 12/03/2027 · Déployer chez les pilotes

**Objectif :** Onboarding des 3 écoles, bulletins (sprint 3), tests terrain, revue de financement.

| ID | Tâche | Resp. | Fin | Budget | Livrable |
|---|---|---|---|---:|---|
| B6 | **JALON — Revue de financement : go / no-go sur les embauches suivantes** | KKE | 12/03 | — | Décision écrite |
| F6 | MVP FORLIFE École — sprint 3 : notes, moyennes, bulletins PDF, mode hors-ligne de la saisie | DEV1 + DEV2 + STG | 19/03 | — | Bulletins du 2e trimestre générés pour 1 école |
| F8 | Tests terrain : réseau 3G faible, Android d'entrée de gamme, coupures ; tests de sécurité de base | DEV1 + SUP | 19/03 | 200 000 | Rapport de tests + correctifs |
| G4 | Onboarding des 3 écoles : import Excel des élèves, paramétrage des frais, formation secrétariat et comptabilité | SUP + DEV2 | 19/03 | 100 000 | 3 écoles paramétrées, 1er paiement Mobile Money encaissé |
| G5 | Comité de pilotage pilotes (hebdomadaire) + enquête de satisfaction | KKE + SUP | 19/03 | — | Comptes rendus hebdomadaires |
| H5 | Note de proposition d'un démonstrateur gratuit de 3 mois (rendez-vous état civil ou recouvrement taxes) | KKE + DEV1 | 19/03 | — | Note de 4 pages remise à la mairie |
| | **Total engagé dans la semaine** | | | **300 000** | |

*En cours :* A10, B5, F7, F10, G3, I3, J1.

### Semaine 14 — du 15/03 au 19/03/2027 · Mettre en production et faire le bilan

**Objectif :** FORLIFE École v0.9 en production, note de proposition à la mairie, bilan des 90 jours.

| ID | Tâche | Resp. | Fin | Budget | Livrable |
|---|---|---|---|---:|---|
| F9 | **JALON — FORLIFE École v0.9 en production pour les 3 écoles pilotes** | DEV1 | 19/03 | — | Mise en production |
| J2 | **JALON — Bilan des 90 jours et plan du trimestre suivant** | KKE | 19/03 | — | Bilan présenté à l'équipe et aux financeurs |
| | **Total engagé dans la semaine** | | | **—** | |

*En cours :* B5, F6, F8, G4, G5, H5, I3, J1.

## 4. Budget des 90 jours

### 4.1 Dépenses ponctuelles par lot (somme des tâches ci-dessus)

| Lot | Montant |
|---|---:|
| A — Juridique & administratif | 750 000 |
| B — Financement | 125 000 |
| C — Recrutement & équipe | 180 000 |
| D — Bureau & poste de travail | 4 400 000 |
| E — Outils & intégrations | 700 000 |
| F — Produit & MVP | 960 000 |
| G — Pilotes écoles & PME | 500 000 |
| H — Secteur public (mairie) | 30 000 |
| I — Marketing & communication | 700 000 |
| J — Pilotage | — |
| **Total dépenses ponctuelles** | **8 345 000** |

### 4.2 Charges courantes sur la période (prélevées sur le fonds de roulement)

| Poste | Montant |
|---|---:|
| Développeur·se n° 1 : 400 000 brut / mois × 2,3 mois | 920 000 |
| Designer mi-temps : 150 000 / mois × 2,3 mois | 345 000 |
| Développeur·se n° 2 : 350 000 / mois × 1,6 mois | 560 000 |
| Chargé·e support : 200 000 / mois × 0,7 mois | 140 000 |
| Charges sociales patronales CNPS ≈ 17 % (taux à vérifier) | 335 000 |
| Comptable externe : 75 000 / mois × 3 | 225 000 |
| Loyer bureau ou coworking : 150 000 / mois × 3 | 450 000 |
| Internet fibre + 4G de secours : 60 000 / mois × 3 | 180 000 |
| **Total charges courantes** | **3 155 000** |

**Besoin total sur 90 jours : 11 500 000 FCFA**, dont 4 400 000 d'investissements (bureau et matériel) qui servent toute l'année.

### 4.3 Rattachement au budget de démarrage de 15 000 000

| Poste du cadrage | Budget total | Engagé sur 90 jours | Tâches |
|---|---:|---:|---|
| Constitution, marque OAPI, label | 600 000 | 600 000 | A3, A4, A5, A6, A10 |
| Bureau / coworking + mobilier | 1 200 000 | 1 200 000 | D1 |
| Ordinateurs + smartphones de test | 3 200 000 | 3 200 000 | D2 |
| Cloud, domaines, licences, API (12 mois) | 1 500 000 | 700 000 | E1 à E6 |
| Développement des MVP | 2 500 000 | 960 000 | F1, F3, F4 (stagiaires), F8 |
| Marketing de lancement, démonstrations, salons | 1 000 000 | 700 000 | I2, I3, I4 |
| Fonds de roulement (4 mois) | 5 000 000 | 4 140 000 | Charges courantes + A9, B, C, G, H |
| **Total** | **15 000 000** | **11 500 000** | |

### 4.4 Trésorerie : le point d'attention n° 1

Sur les 90 jours, seuls l'**apport du fondateur (2 000 000)** et la **love money (objectif 3 000 000)** sont réalistes ; subventions et crédit bancaire arrivent rarement avant 3 à 6 mois. Il faut donc **séquencer les dépenses** :

| Si au 15 janvier 2027… | Alors |
|---|---|
| ≥ 5 000 000 encaissés | Plan nominal ci-dessus. |
| entre 3 000 000 et 5 000 000 | Coworking au lieu d'un bureau aménagé (économie ≈ 800 000) ; 2 ordinateurs achetés au lieu de 4 (les suivants en avril) ; designer en freelance au forfait. |
| < 3 000 000 | Report du développeur n° 2 et du support à avril ; MVP FORLIFE École seul ; pilotes PME décalés au trimestre suivant ; recherche active de 2 projets sur mesure (sites web) pour financer la masse salariale. |

Les **projets sur mesure** (sites vitrines 350 000 à 800 000) sont le levier de trésorerie le plus rapide : viser **2 projets signés avant fin février** avec les contacts existants de l'ancienne activité.

## 5. Dépendances critiques

```
Statuts + capital (A3) ──► RCCM / DFE (A4) ──► Compte bancaire + comptes marchands (A5)
                                         ├──► Vérification Meta / WhatsApp API (E4)
                                         ├──► KYC agrégateur Mobile Money (E5) ──► Sprint 2 paiement (F5)
                                         └──► Dossier label (A10), dossier bancaire (B5), compte fournisseur public (H4)
Recrutement dev n° 1 (C3) ──► Socle technique (F3) ──► Sprints École (F4–F6) ──► Production pilotes (F9)
Découverte terrain (F1) ──► Maquettes (F2) ──► Démos écoles (G2) ──► 3 conventions pilotes (G2J) ──► Onboarding (G4)
```

**Conséquence :** tout retard sur le RCCM décale l'API WhatsApp et le paiement Mobile Money. Parade : en attendant, développer contre les **bacs à sable** des agrégateurs et un numéro WhatsApp de test, et déposer le dossier CEPICI dès le 11 janvier avec toutes les pièces.

## 6. Calendrier extérieur à intégrer

- **Fêtes de fin d'année** (24 déc. → 2 janv.) : administrations et banques au ralenti ; écoles en congé (dates officielles du ministère de l'Éducation nationale à vérifier).
- **Reprise des cours début janvier** : 2e trimestre — le bon moment pour montrer la gestion des scolarités (2e tranche) et les bulletins du trimestre.
- **Congés de février / Pâques** (à vérifier sur le calendrier scolaire 2026-2027) : éviter d'y placer l'onboarding des écoles.
- **Bulletins du 2e trimestre** (fin mars) : objectif « bulletins générés par FORLIFE École » chez au moins 1 pilote.
- **Concours et appels à candidatures** (Tony Elumelu Foundation, Orange Corners, programmes nationaux d'appui aux start-ups…) : calendriers 2027 à vérifier dès la semaine 1.

## 7. Principaux risques et parades

| Risque | Probabilité | Impact | Parade |
|---|---|---|---|
| Financement en retard | Élevée | Fort | Séquencement (§ 4.4), projets sur mesure, love money formalisée tôt |
| Recrutement d'un développeur peu autonome | Moyenne | Fort | Test technique réel + évaluateur externe ; période d'essai ; revue de code systématique |
| Délai RCCM / KYC Meta ou agrégateur | Moyenne | Moyen | Bacs à sable, dossiers préparés à l'avance, 2 agrégateurs en parallèle |
| Écoles réticentes à confier les paiements | Moyenne | Fort | Pilote gratuit, l'argent va directement sur le compte de l'école via l'agrégateur, reçus automatiques |
| Périmètre du MVP qui gonfle | Élevée | Moyen | MoSCoW strict (voir `Specs_MVP.md`) ; toute demande « Could » repoussée après le 19 mars |
| Coupures d'électricité / internet | Moyenne | Moyen | Onduleurs, 4G de secours, mode hors-ligne de la saisie |
| Exigences réglementaires mal connues (ARTCI, DGI, label) | Moyenne | Moyen | Rendez-vous ARTCI et CEPICI dès janvier ; juriste pour les contrats |

## 8. Rituels de pilotage

- **Lundi 8 h — comité hebdomadaire (30 min)** : tâches de la semaine, trésorerie (solde, encaissements attendus), 3 risques.
- **Vendredi 16 h — démo** (dès le 12 février) : ce qui a été livré, montré à l'équipe ; une fois sur deux, ouvert à une école pilote.
- **Tableau de bord** : nombre de démos, conventions pilotes signées, montant levé, avancement des sprints (GitHub Projects).
- **19 mars 2027 — bilan des 90 jours** devant l'équipe et les prêteurs de love money.
