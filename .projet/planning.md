# Feuille de route et planning de réalisation de « Carnet Vital CI »

Rédigé par Houphouet (planificateur) le 30 novembre 2026, tâche T05. Document de travail à valider par la cheffe de projet et le porteur. Le budget (Samuel) et l'architecture (Zana) sont hors de ce document : les effectifs indiqués ici servent d'entrée au budget, et le découpage des sprints sera ajusté quand l'architecture sera arrêtée.

## Conventions de lecture

Les mois sont relatifs. M1 est le mois de l'accord de principe du ministère (jalon J0). Les mois M-2 à M0 désignent la phase de présentation qui précède l'accord. Une tâche « M8 à M15 » commence au premier jour de M8 et se termine au dernier jour de M15.

Le planning engagé contient, à la fin de chaque phase, une marge visible (entre 17 % et 25 % de la durée de base de la phase). La marge absorbe les retards et ne reçoit aucun contenu supplémentaire. Si une phase finit dans sa durée de base, la phase suivante peut démarrer plus tôt sur décision du comité de pilotage.

Les durées administratives (conventions, autorisation de l'ARTCI, cycles de validation du ministère) sont des hypothèses, faute de délais officiels trouvés. Elles sont données en fourchette et marquées « Hypothèse ». Les responsables sont des rôles, jamais des noms.

Hypothèse P1 : chaque livrable soumis à l'administration (ministère, comité clinique, partenaires) passe par un cycle de validation de 4 à 6 semaines, compté comme une tâche à part entière.

Hypothèse P2 : la réalisation logicielle (phase 2) peut démarrer sur données synthétiques avant l'autorisation de l'ARTCI et avant la signature des conventions, grâce à des connecteurs simulés. Aucune donnée réelle de patient n'est traitée avant l'autorisation de l'ARTCI et le jalon Go pilote.

Hypothèse P3 : le ministère choisit un mode de contractualisation avec FOR LIFE (gré à gré, appel d'offres ou autre selon le code des marchés publics, à vérifier). Si un appel d'offres ouvert est exigé, la tâche T1.2 peut durer plus de 6 mois et FOR LIFE n'est pas assuré d'être retenu. Ce point est à trancher avec le porteur.

## Vue d'ensemble des phases

| Phase | Période engagée | Base | Marge | Fourchette de la base | Jalon de sortie |
|---|---|---|---|---|---|
| 0. Présentation et accord de principe | M-2 à M0 | 3 mois | aucune (hors maîtrise du projet) | 2 à 6 mois | J0 accord de principe (début M1) |
| 1. Cadrage et conception détaillée | M1 à M7 | 6 mois | 1 mois (17 %) | 5 à 9 mois | J1 Go réalisation (fin M7) |
| 1 bis. Volet institutionnel (conventions, ARTCI) | M2 à M12 | 9 mois | 2 mois | 7 à 14 mois | JA autorisation ARTCI, JC conventions signées |
| 2. Réalisation du produit minimum | M8 à M17 | 8 mois | 2 mois (25 %) | 7 à 11 mois | J3 Go pilote (fin M17) |
| 3. Pilote et évaluation | M18 à M27 | 8 mois | 2 mois (25 %) | 6 à 10 mois | J4 Go extension (fin M27) |
| 4. Extension régionale | M28 à M41 | 12 mois | 2 mois (17 %) | 9 à 18 mois | J5 Go généralisation (fin M41) |
| 5. Généralisation et exploitation pérenne | M42 à M62 | 18 mois | 3 mois (17 %) | 15 à 30 mois | J6 transfert et réception définitive (fin M62) |

Durée engagée depuis l'accord de principe : 62 mois, dont 52 mois de base et 10 mois de marge (19 % en moyenne). Selon les fourchettes, le programme complet tient entre 42 et 78 mois après J0. Les marges de phase 2 et 3 sont plus fortes parce que ces phases dépendent de systèmes tiers (CNAM, ONECI, CNTS) et d'un premier usage réel.

## Phase 0. Présentation et accord de principe (M-2 à M0)

Objectif : obtenir un accord de principe écrit du ministère chargé de la Santé, avec un point focal désigné. L'intitulé relevé en 2025 est « Ministère de la Santé, de l'Hygiène publique et de la Couverture maladie universelle » ; il doit être reconfirmé pour fin 2026.

Livrables : dossier de projet, support de présentation, note de synthèse d'une page, compte rendu des présentations, lettre ou note d'accord de principe.

Tâches principales : T0.1 à T0.5.

Acteurs : porteur FOR LIFE, chef de projet, médecin référent ; côté État, cabinet du ministre, direction chargée de l'informatique et de l'information sanitaire (DIIS ou équivalent, à vérifier) ; avis préalables de la CNAM, de l'ONECI, du CNTS, du SAMU et du GSPM.

Durée : 3 mois en base, de 2 à 6 mois selon l'obtention des audiences.

Entrée : dossier validé par le porteur (hypothèses H1 à H11 du contexte tranchées). Sortie (go/no go) : accord de principe écrit et point focal nommé. Sans accord écrit, aucune dépense de cadrage n'est engagée ; en cas de refus, on demande les motifs et on révise le dossier une fois avant d'abandonner.

## Phase 1. Cadrage et conception détaillée (M1 à M7)

Objectif : décrire précisément ce qui sera construit, avec qui, sous quelles règles, et lancer les démarches institutionnelles qui conditionnent le pilote.

Livrables : acte de gouvernance (comité de pilotage, comité technique, comité clinique), contrat ou convention entre le ministère et FOR LIFE, comptes rendus des ateliers terrain, spécifications fonctionnelles et contenu validé de la fiche d'urgence, dossier d'architecture et d'hébergement souverain (rédigé par l'équipe technique), analyse d'impact sur la protection des données (AIPD), plan de conduite du changement et de formation, backlog produit priorisé, dossier de demande d'autorisation à l'ARTCI, projets de conventions d'interconnexion.

Tâches principales : T1.1 à T1.10 (cadrage) et T1.11 à T1.19 (volet institutionnel).

Acteurs : maîtrise d'ouvrage ministère, chef de projet, médecin référent, analyste métier, architecte, responsable sécurité, juriste données ; SAMU, GSPM, CHU pilote, CNTS, CNAM, ONECI, ordres professionnels, pharmacies et laboratoires pour les ateliers.

Durée : 6 mois de base et 1 mois de marge (M7). Fourchette 5 à 9 mois, tirée par la contractualisation (T1.2). Le volet institutionnel se poursuit jusqu'à M12 en parallèle de la phase 2.

Entrée : J0. Sortie (J1 Go réalisation, fin M7) : contrat signé, spécifications validées par le comité clinique, architecture validée par le comité technique, AIPD terminée, demande ARTCI déposée, backlog priorisé. Si le contrat n'est pas signé, la phase 2 ne démarre pas ; si seules les conventions manquent, la phase 2 démarre avec des connecteurs simulés.

## Phase 2. Réalisation du produit minimum (M8 à M17)

Objectif : livrer une version utilisable au pilote, sécurisée et testée, avec la fiche d'urgence, la recherche par CMU ou NNI, le bris de glace, le groupe sanguin issu du CNTS et des laboratoires, et les prescriptions.

Livrables : application web pour les établissements, application Android pour les secouristes, interfaces avec CNAM, ONECI, CNTS et laboratoires, journal d'audit, rapport de recette métier, rapport d'audit de sécurité, rapport de test d'intrusion indépendant et rapport de contre-test, documentation d'exploitation, supports de formation, formateurs formés.

Tâches principales : T2.0 à T2.23 (sprints S0 à S15, détaillés plus bas).

Acteurs : équipe produit (voir effectifs), product owner médecin, comité clinique pour la recette, auditeur et testeur d'intrusion indépendants, exploitant du centre de données, CNAM, ONECI, CNTS et laboratoires pour les tests d'interfaces.

Durée : 8 mois de base (16 sprints de deux semaines et un mois de recette, d'audit et de corrections) et 2 mois de marge (M16 et M17). Fourchette 7 à 11 mois.

Entrée : J1. Sortie (J3 Go pilote, fin M17) : autorisation de l'ARTCI obtenue, conventions CNAM, ONECI, CNTS et établissements pilotes signées, recette métier prononcée, aucune vulnérabilité critique ou haute ouverte après contre-test, environnement de production souverain en service avec sauvegarde et reprise testées, formateurs formés. Si l'autorisation ARTCI manque, le pilote ne démarre pas, quel que soit l'état du logiciel.

## Phase 3. Pilote sur périmètre restreint et évaluation (M18 à M27)

Objectif : vérifier en conditions réelles que la fiche d'urgence est consultée en quelques secondes, qu'elle est juste, que le bris de glace est utilisé et contrôlé correctement, et que les équipes l'adoptent.

Périmètre proposé : un CHU d'Abidjan, le SAMU, une compagnie du GSPM, une antenne du CNTS, quelques pharmacies et laboratoires (choix des sites à faire en phase 1).

Livrables : sites équipés et utilisateurs formés, fiches initiales alimentées, rapports mensuels d'exploitation, revues mensuelles des bris de glace, rapport d'évaluation avec indicateurs, avis du comité clinique, décision ministérielle sur l'extension.

Tâches principales : T3.1 à T3.9.

Acteurs : sites pilotes, équipe produit réduite, support renforcé, formateurs, médecin référent, correspondant à la protection des données, comité de pilotage, ministère.

Durée : 8 mois de base (2 mois de préparation et d'alimentation, 4 mois d'exploitation, 1 mois d'évaluation, 1 mois de validation par le ministère) et 2 mois de marge. Fourchette 6 à 10 mois, l'exploitation pouvant durer de 3 à 6 mois.

Entrée : J3. Sortie (J4 Go extension, fin M27) : indicateurs du pilote atteints (cibles à fixer en phase 1 ; Hypothèse : temps d'affichage de la fiche, taux de fiches avec groupe sanguin sourcé, nombre d'incidents de sécurité, part des bris de glace justifiés, satisfaction des utilisateurs), aucun incident clinique imputable à la plateforme non traité, rapport validé par le ministère. Si les indicateurs ne sont pas atteints, le pilote est prolongé de 3 mois au plus avant nouvelle décision.

## Phase 4. Extension régionale (M28 à M41)

Objectif : étendre à plusieurs régions sanitaires en deux vagues, et compléter les interfaces (DHIS2, logiciels hospitaliers, mode dégradé USSD ou SMS si retenu).

Livrables : plan d'extension, AIPD et formalités ARTCI mises à jour si le périmètre change, conventions avec les établissements régionaux, sites déployés par vague, support régional, versions produit successives, bilan d'extension.

Tâches principales : T4.1 à T4.9.

Acteurs : comité de pilotage, directions régionales de la santé (intitulé à vérifier), établissements régionaux, compagnies GSPM et antennes CNTS régionales, équipe produit, formateurs, support.

Durée : 12 mois de base et 2 mois de marge. Fourchette 9 à 18 mois, selon le nombre de régions par vague (à décider à J4).

Entrée : J4. Sortie (J5 Go généralisation, fin M41) : deux vagues déployées, indicateurs stables par rapport au pilote, capacité d'infrastructure et de support démontrée pour la charge nationale estimée, texte d'encadrement de l'usage à l'étude.

## Phase 5. Généralisation nationale et exploitation pérenne (M42 à M62)

Objectif : couvrir le territoire, installer une exploitation durable et transférer les compétences aux équipes de l'État.

Livrables : plan de généralisation, déploiement national par vagues, structure d'exploitation (support, maintien en condition de sécurité, audits annuels), plan de transfert de compétences exécuté, documentation complète et plan de réversibilité, procès-verbal de réception définitive.

Tâches principales : T5.1 à T5.8.

Acteurs : ministère et sa direction informatique, CNAM, ONECI, CNTS, établissements publics et privés, équipe produit, formateurs, support, auditeurs indépendants.

Durée : 18 mois de base et 3 mois de marge. Fourchette 15 à 30 mois.

Entrée : J5. Sortie (J6, fin M62) : couverture nationale atteinte selon la définition retenue à J5, équipes de l'État autonomes sur l'exploitation courante (validé par un exercice de reprise mené par elles), réception définitive signée.

## Parcours de réalisation logicielle de la phase 2

Seize sprints de deux semaines, de M8 à M15, puis la marge de phase (M16 et M17). Le contenu suppose l'architecture proposée par l'équipe technique ; il sera revu quand `.equipe/architecture.md` sera disponible. Les sprints S0 à S11 construisent le produit, S12 et S13 le stabilisent pendant la recette et l'audit, S14 et S15 corrigent et préparent le pilote.

| Sprint | Mois | Backlog principal |
|---|---|---|
| S0 | M8 | Environnements de développement, test et préproduction ; chaîne d'intégration et de déploiement continus ; gestion des secrets ; jeux de données synthétiques ; maquettes validées par le product owner ; définition de « terminé » adoptée par l'équipe. |
| S1 | M8 | Comptes nominatifs des agents, authentification forte, rôles (secouriste, urgentiste, médecin, pharmacien, biologiste, agent CNTS, contrôleur) ; premier journal d'audit des accès. |
| S2 | M9 | Modèle patient au format HL7 FHIR ; identifiants CMU et NNI ; recherche par CMU ou NNI sur connecteurs simulés ; cas « non trouvé » et homonymes. |
| S3 | M9 | Fiche d'urgence en lecture : allergies, pathologies chroniques (drépanocytose, diabète, insuffisance rénale), traitements en cours dont anticoagulants, conduite à tenir et à éviter ; source et date affichées, mention « déclaratif » pour les données du patient. |
| S4 | M10 | Bris de glace : justification obligatoire, durée limitée, notification, journal non modifiable, écran de contrôle a posteriori. |
| S5 | M10 | Saisie et validation par un professionnel (diagnostics CIM-10, allergies), historique des versions, gestion du consentement et des droits d'accès. |
| S6 | M11 | Groupe sanguin depuis le CNTS et les laboratoires (FHIR Observation, LOINC) sur connecteurs simulés ; mention permanente « ne remplace pas le contrôle prétransfusionnel ». |
| S7 | M11 | Prescriptions et dispensations (classification ATC), lecture en pharmacie, alertes d'allergie et d'interaction de base (référentiel à choisir). |
| S8 | M12 | Historique des soins (consultations, hospitalisations, examens) ; lien avec l'existant de l'accueil hospitalier (tickets payés, soins correspondants), à préciser après les ateliers. |
| S9 | M12 | Application Android : fiche d'urgence en cache chiffré hors ligne, QR code de la fiche ; décision sur le canal USSD ou SMS (prototype ou report en phase 4). |
| S10 | M13 | Branchement réel aux environnements de test CNAM, ONECI, CNTS et laboratoires ; comportement en cas de panne d'un service tiers. Dépend de T1.18. |
| S11 | M13 | Tests de charge et en réseau dégradé, sauvegarde et restauration, plan de reprise testé, supervision ; gel fonctionnel en fin de sprint. |
| S12 | M14 | Durcissement de sécurité, revue de code orientée sécurité, analyse des dépendances. Démarrage de l'audit de sécurité externe et du test d'intrusion indépendant sur la version gelée en préproduction. Démarrage de la recette métier avec les cliniciens (scénarios SAMU, GSPM, urgences du CHU, CNTS, pharmacie). |
| S13 | M14 | Suite de la recette métier et de l'audit ; correction des anomalies de recette ; tableau de bord des indicateurs du pilote. |
| S14 | M15 | Correction des vulnérabilités relevées, contre-test par le prestataire indépendant, dossier de sécurité ; documentation d'exploitation et procédures de support. |
| S15 | M15 | Formation des formateurs, guides et vidéos courtes, répétition de mise en production, revue de préparation au Go pilote. |

Définition de « terminé » pour chaque élément du backlog :

1. Code relu par un second développeur et intégré dans la branche principale.
2. Tests unitaires et d'intégration écrits et passants (Hypothèse : couverture minimale de 70 % sur les modules qui touchent aux données de santé).
3. Aucune vulnérabilité critique ou haute signalée par l'analyse statique et l'analyse des dépendances.
4. Tout accès à une donnée personnelle laisse une trace dans le journal d'audit.
5. Fonctionne sur un téléphone Android d'entrée de gamme et en réseau dégradé (Hypothèse : appareil de référence à fixer en S0).
6. Échanges conformes aux profils FHIR retenus, testés sur données synthétiques uniquement.
7. Textes d'écran relus, documentation mise à jour.
8. Démontré au product owner (médecin référent) et accepté par lui à la revue de sprint.

Un sprint est clos quand tous ses éléments acceptés respectent ces huit points ; ce qui ne les respecte pas repart dans le backlog. La marge de phase (M16 et M17) correspond à quatre sprints de réserve.

## Tableau des tâches (exploitable en tableur)

Le bloc ci-dessous se colle tel quel dans un tableur (séparateur point-virgule). Durées en mois sauf mention contraire. Statuts : « En cours », « À faire ».

```csv
identifiant;tâche;lot;responsable;début;fin;durée;dépendances;statut
T0.1;Finaliser le dossier de projet et le support de présentation;L0 Présentation;Chef de projet FOR LIFE;M-2;M-2;1;aucune;En cours
T0.2;Demander et obtenir une audience au cabinet du ministre;L0 Présentation;Porteur FOR LIFE;M-2;M-1;1 à 3;T0.1;À faire
T0.3;Présenter au cabinet et à la direction informatique du ministère;L0 Présentation;Porteur et chef de projet;M-1;M-1;0,5;T0.2;À faire
T0.4;Présentations bilatérales CNAM, ONECI, CNTS, SAMU, GSPM;L0 Présentation;Chef de projet et médecin référent;M-1;M0;1 à 2;T0.3;À faire
T0.5;Intégrer les remarques, cycle de validation, accord écrit et point focal;L0 Présentation;Porteur FOR LIFE;M0;M0;1;T0.4;À faire
J0;Jalon accord de principe;Jalon;Ministère;M1;M1;0;T0.5;À faire
T1.1;Installer la gouvernance (comités de pilotage, technique, clinique);L1 Cadrage;Maîtrise d'ouvrage et chef de projet;M1;M2;2;J0;À faire
T1.2;Contractualisation ministère et FOR LIFE (mode de passation à vérifier);L1 Cadrage;Juriste et maîtrise d'ouvrage;M1;M6;2 à 6;J0;À faire
T1.3;Ateliers terrain SAMU, GSPM, CHU, CNTS, CNAM, pharmacies, laboratoires;L1 Cadrage;Analyste métier et médecin référent;M2;M3;2;T1.1;À faire
T1.4;Spécifications fonctionnelles et contenu de la fiche d'urgence;L1 Cadrage;Analyste métier et médecin référent;M3;M4;1,5;T1.3;À faire
T1.5;Cycle de validation des spécifications par le comité clinique;L1 Cadrage;Comité clinique;M5;M5;1;T1.4;À faire
T1.6;Dossier d'architecture et d'hébergement souverain;L1 Cadrage;Architecte;M3;M5;3;T1.3;À faire
T1.7;Analyse d'impact sur la protection des données (AIPD);L1 Cadrage;Juriste données et responsable sécurité;M4;M5;2;T1.4, T1.6;À faire
T1.8;Plan de conduite du changement et plan de formation;L1 Cadrage;Responsable formation;M5;M6;2;T1.5;À faire
T1.9;Backlog produit priorisé et plan de sprints;L1 Cadrage;Product owner et chef de projet;M6;M6;1;T1.5, T1.6;À faire
T1.10;Marge de phase 1 et revue Go réalisation (J1);L1 Cadrage;Comité de pilotage;M7;M7;1;T1.2, T1.7, T1.9, T1.16;À faire
T1.11;Convention CNAM (accès au référentiel CMU);L1I Institutionnel;Maîtrise d'ouvrage et juriste;M2;M8;4 à 9;T1.1;À faire
T1.12;Convention ONECI (vérification du NNI);L1I Institutionnel;Maîtrise d'ouvrage et juriste;M2;M8;4 à 9;T1.1;À faire
T1.13;Convention CNTS (groupe sanguin);L1I Institutionnel;Maîtrise d'ouvrage et juriste;M2;M7;4 à 8;T1.1;À faire
T1.14;Conventions avec les établissements pilotes;L1I Institutionnel;Maîtrise d'ouvrage et chef de projet;M5;M10;3 à 6;T1.3;À faire
T1.15;Convention d'hébergement souverain;L1I Institutionnel;Maîtrise d'ouvrage et architecte;M5;M10;3 à 6;T1.6;À faire
T1.16;Déposer la demande d'autorisation ARTCI (plateforme Certinum);L1I Institutionnel;Juriste données;M6;M6;0,5;T1.7;À faire
T1.17;Instruction ARTCI, réponses, obtention de l'autorisation (Hypothèse de durée);L1I Institutionnel;Juriste données;M6;M10;3 à 6;T1.16;À faire
T1.18;Ouverture des accès techniques de test CNAM, ONECI, CNTS;L1I Institutionnel;Architecte et partenaires;M9;M12;2 à 4;T1.11, T1.12, T1.13;À faire
T1.19;Désigner le correspondant à la protection des données (obligation à vérifier);L1I Institutionnel;Maîtrise d'ouvrage;M2;M3;1;T1.1;À faire
T2.0;Sprint S0 mise en place des environnements;L2 Réalisation;Équipe produit;M8;M8;2 semaines;J1;À faire
T2.1;Sprint S1 comptes, authentification forte, rôles;L2 Réalisation;Équipe produit;M8;M8;2 semaines;T2.0;À faire
T2.2;Sprint S2 modèle patient FHIR, recherche CMU et NNI simulée;L2 Réalisation;Équipe produit;M9;M9;2 semaines;T2.1;À faire
T2.3;Sprint S3 fiche d'urgence en lecture;L2 Réalisation;Équipe produit;M9;M9;2 semaines;T2.2;À faire
T2.4;Sprint S4 bris de glace et contrôle a posteriori;L2 Réalisation;Équipe produit;M10;M10;2 semaines;T2.3;À faire
T2.5;Sprint S5 saisie et validation professionnelle, consentement;L2 Réalisation;Équipe produit;M10;M10;2 semaines;T2.4;À faire
T2.6;Sprint S6 groupe sanguin CNTS et laboratoires;L2 Réalisation;Équipe produit;M11;M11;2 semaines;T2.5;À faire
T2.7;Sprint S7 prescriptions, dispensations, alertes;L2 Réalisation;Équipe produit;M11;M11;2 semaines;T2.6;À faire
T2.8;Sprint S8 historique des soins et lien avec l'accueil hospitalier;L2 Réalisation;Équipe produit;M12;M12;2 semaines;T2.7;À faire
T2.9;Sprint S9 application Android hors ligne et QR code;L2 Réalisation;Équipe produit;M12;M12;2 semaines;T2.8;À faire
T2.10;Sprint S10 branchement réel CNAM, ONECI, CNTS, laboratoires;L2 Réalisation;Équipe produit;M13;M13;2 semaines;T2.9, T1.18;À faire
T2.11;Sprint S11 charge, réseau dégradé, reprise, gel fonctionnel;L2 Réalisation;Équipe produit;M13;M13;2 semaines;T2.10;À faire
T2.12;Sprint S12 durcissement de sécurité;L2 Réalisation;Équipe produit;M14;M14;2 semaines;T2.11;À faire
T2.13;Sprint S13 corrections de recette, tableau de bord pilote;L2 Réalisation;Équipe produit;M14;M14;2 semaines;T2.12;À faire
T2.14;Sprint S14 corrections de sécurité et documentation;L2 Réalisation;Équipe produit;M15;M15;2 semaines;T2.13, T2.16, T2.17;À faire
T2.15;Sprint S15 formation des formateurs et préparation du pilote;L2 Réalisation;Équipe produit et formateurs;M15;M15;2 semaines;T2.14;À faire
T2.16;Audit de sécurité externe;L2 Réalisation;Auditeur indépendant;M14;M14;3 à 4 semaines;T2.11;À faire
T2.17;Test d'intrusion indépendant (web, API, mobile);L2 Réalisation;Prestataire indépendant;M14;M14;3 à 4 semaines;T2.11;À faire
T2.18;Recette métier avec les cliniciens;L2 Réalisation;Comité clinique et testeurs;M14;M14;4 semaines;T2.11;À faire
T2.19;Contre-test du test d'intrusion;L2 Réalisation;Prestataire indépendant;M15;M15;1 semaine;T2.14;À faire
T2.20;Mise en service de l'environnement de production souverain;L2 Réalisation;Exploitant et administrateur de bases de données;M12;M15;4;T1.15;À faire
T2.21;Formation des formateurs;L2 Réalisation;Responsable formation;M15;M15;2 semaines;T2.18;À faire
T2.22;Marge de phase 2;L2 Réalisation;Chef de projet;M16;M17;2;T2.15;À faire
T2.23;Revue Go pilote (J3);L2 Réalisation;Comité de pilotage;M17;M17;0;T2.19, T2.20, T2.21, T1.14, T1.17;À faire
T3.1;Équiper et paramétrer les sites pilotes;L3 Pilote;Chef de projet et exploitant;M18;M18;1;T2.23;À faire
T3.2;Former les utilisateurs pilotes;L3 Pilote;Formateurs;M18;M19;2;T3.1;À faire
T3.3;Alimentation initiale des fiches (CHU, CNTS, prescriptions);L3 Pilote;Médecin référent et administrateur de bases de données;M18;M19;2;T3.1;À faire
T3.4;Exploitation pilote avec support renforcé;L3 Pilote;Chef de projet et support;M20;M23;4;T3.2, T3.3;À faire
T3.5;Revue mensuelle des bris de glace;L3 Pilote;Médecin référent et correspondant protection des données;M20;M23;4;T3.4;À faire
T3.6;Sprints de correction pendant le pilote;L3 Pilote;Équipe produit;M20;M23;4;T3.4;À faire
T3.7;Évaluation du pilote (indicateurs, enquête, incidents);L3 Pilote;Analyste métier et médecin référent;M24;M24;1;T3.4;À faire
T3.8;Cycle de validation du rapport d'évaluation par le ministère;L3 Pilote;Maîtrise d'ouvrage;M25;M25;1;T3.7;À faire
T3.9;Marge de phase 3 et décision Go extension (J4);L3 Pilote;Comité de pilotage;M26;M27;2;T3.8;À faire
T4.1;Plan d'extension et choix des régions;L4 Extension;Comité de pilotage;M28;M28;1;J4;À faire
T4.2;Mise à jour de l'AIPD et formalités ARTCI si le périmètre change;L4 Extension;Juriste données;M28;M30;3;T4.1;À faire
T4.3;Conventions avec les établissements régionaux;L4 Extension;Maîtrise d'ouvrage;M28;M31;4;T4.1;À faire
T4.4;Vague 1 de déploiement régional;L4 Extension;Chef de projet;M30;M34;5;T4.2, T4.3;À faire
T4.5;Vague 2 de déploiement régional;L4 Extension;Chef de projet;M35;M39;5;T4.4;À faire
T4.6;Montée en capacité de l'infrastructure et du support;L4 Extension;Exploitant;M28;M39;12;T4.1;À faire
T4.7;Évolutions produit en sprints continus (DHIS2, logiciels hospitaliers, USSD ou SMS);L4 Extension;Équipe produit;M28;M39;12;T4.1;À faire
T4.8;Bilan de l'extension et cycle de validation;L4 Extension;Maîtrise d'ouvrage;M39;M39;1;T4.5;À faire
T4.9;Marge de phase 4 et décision Go généralisation (J5);L4 Extension;Comité de pilotage;M40;M41;2;T4.8;À faire
T5.1;Plan de généralisation et étude d'un texte d'encadrement de l'usage;L5 Généralisation;Maîtrise d'ouvrage et juriste;M42;M44;3;J5;À faire
T5.2;Déploiement national par vagues;L5 Généralisation;Chef de projet;M43;M57;15;T5.1;À faire
T5.3;Structure d'exploitation pérenne (support, maintien en condition de sécurité);L5 Généralisation;Exploitant;M42;M59;18;J5;À faire
T5.4;Audits de sécurité et tests d'intrusion annuels;L5 Généralisation;Responsable sécurité et auditeur indépendant;M45;M57;1 par an;T5.3;À faire
T5.5;Transfert de compétences aux équipes de l'État;L5 Généralisation;Chef de projet et architecte;M48;M59;12;T5.3;À faire
T5.6;Exercice de reprise mené par les équipes de l'État;L5 Généralisation;Direction informatique du ministère;M58;M58;1;T5.5;À faire
T5.7;Documentation finale, réversibilité, réception définitive;L5 Généralisation;Maîtrise d'ouvrage;M58;M59;2;T5.2, T5.6;À faire
T5.8;Marge de phase 5 et jalon J6;L5 Généralisation;Comité de pilotage;M60;M62;3;T5.7;À faire
```

## Diagramme de Gantt des phases

Mermaid exige des dates. Le diagramme utilise un calendrier fictif : janvier de l'année fictive 01 correspond à M1. L'axe affiche « A01-01 » pour M1, « A02-01 » pour M13, « A03-01 » pour M25, etc. ; « A00 » désigne la phase 0, avant l'accord. Les tâches marquées en rouge (style crit) sont sur le chemin critique ; les barres « Marge » sont affichées dans le style « active ».

```mermaid
gantt
    title Carnet Vital CI, phases en mois relatifs (A01-01 = M1)
    dateFormat YYYY-MM-DD
    axisFormat A%y-%m

    section Phase 0
    Présentation et accord de principe        :crit, p0, 2000-10-01, 2001-01-01
    J0 accord de principe                     :milestone, j0, 2001-01-01, 0d

    section Phase 1 cadrage
    Gouvernance et ateliers terrain           :p1a, 2001-01-01, 2001-04-01
    Spécifications, architecture, AIPD        :p1b, 2001-03-01, 2001-07-01
    Contractualisation ministère et FOR LIFE  :crit, p1c, 2001-01-01, 2001-07-01
    Marge phase 1 (1 mois, 17 %)              :active, m1, 2001-07-01, 2001-08-01
    J1 Go réalisation                         :milestone, j1, 2001-08-01, 0d

    section Volet institutionnel
    Conventions CNAM, ONECI, CNTS             :p1d, 2001-02-01, 2001-09-01
    Accès techniques de test des partenaires  :p1e, 2001-09-01, 2002-01-01
    Dépôt et instruction ARTCI                :p1f, 2001-06-01, 2001-11-01
    Marge institutionnelle (2 mois)           :active, m1i, 2001-11-01, 2002-01-01
    JA autorisation ARTCI au plus tard        :milestone, ja, 2002-01-01, 0d

    section Phase 2 réalisation
    Sprints S0 à S11                          :crit, p2a, 2001-08-01, 2002-02-01
    Recette, audit et test d'intrusion        :crit, p2b, 2002-02-01, 2002-03-01
    Corrections, contre-test, formation       :crit, p2c, 2002-03-01, 2002-04-01
    Environnement de production souverain     :p2d, 2001-12-01, 2002-04-01
    Marge phase 2 (2 mois, 25 %)              :active, m2, 2002-04-01, 2002-06-01
    J3 Go pilote                              :milestone, j3, 2002-06-01, 0d

    section Phase 3 pilote
    Préparation et alimentation initiale      :crit, p3a, 2002-06-01, 2002-08-01
    Exploitation pilote                       :crit, p3b, 2002-08-01, 2002-12-01
    Évaluation et validation ministérielle    :crit, p3c, 2002-12-01, 2003-02-01
    Marge phase 3 (2 mois, 25 %)              :active, m3, 2003-02-01, 2003-04-01
    J4 Go extension                           :milestone, j4, 2003-04-01, 0d

    section Phase 4 extension
    Plan, conventions et formalités           :p4a, 2003-04-01, 2003-08-01
    Vagues régionales 1 et 2                  :crit, p4b, 2003-06-01, 2004-04-01
    Marge phase 4 (2 mois, 17 %)              :active, m4, 2004-04-01, 2004-06-01
    J5 Go généralisation                      :milestone, j5, 2004-06-01, 0d

    section Phase 5 généralisation
    Déploiement national par vagues           :crit, p5a, 2004-06-01, 2005-10-01
    Transfert de compétences                  :p5b, 2004-12-01, 2005-12-01
    Réception définitive                      :crit, p5c, 2005-10-01, 2005-12-01
    Marge phase 5 (3 mois, 17 %)              :active, m5, 2005-12-01, 2006-03-01
    J6 transfert et exploitation pérenne      :milestone, j6, 2006-03-01, 0d
```

Correspondance des dates fictives : M8 = 2001-08, M13 = 2002-01, M18 = 2002-06, M28 = 2003-04, M42 = 2004-06, M60 = 2005-12, fin M62 = 2006-03-01.

## Chemin critique et jalons de décision

Chemin critique du planning de base : J0, contractualisation (T1.2), marge de phase 1, J1, sprints S0 à S11 enchaînés, recette métier, audit et test d'intrusion, corrections et contre-test, marge de phase 2, J3, préparation et alimentation du pilote, exploitation pilote, évaluation, validation ministérielle, marge de phase 3, J4, vagues régionales, bilan, marge de phase 4, J5, déploiement national, réception définitive, marge de phase 5, J6. Toutes les tâches de ce chemin ont une marge libre nulle hors marges de phase.

Deux chaînes sont quasi critiques et doivent être suivies chaque mois au comité de pilotage :

1. Conventions CNAM et ONECI (T1.11, T1.12), puis ouverture des accès techniques (T1.18), puis sprint S10 (M13). Marge libre en base : environ un mois. Si les conventions atteignent le haut de leur fourchette (9 mois, fin M10) et que les accès prennent 4 mois, S10 glisse de deux mois et consomme toute la marge de phase 2. Parade prévue : connecteurs simulés jusqu'à S9, et sprint S10 déplaçable après S11.
2. AIPD (T1.7), dépôt (T1.16) et instruction ARTCI (T1.17), jusqu'au Go pilote. Marge libre en base : 7 mois (autorisation attendue fin M10, nécessaire fin M17). Le délai réel d'instruction n'a pas pu être vérifié ; si l'ARTCI demande des compléments répétés ou une autorisation distincte pour l'interconnexion avec le NNI, cette chaîne peut devenir critique.

Jalons de décision :

| Jalon | Date engagée | Décideur | Condition de passage |
|---|---|---|---|
| J0 accord de principe | début M1 | Ministère | Accord écrit, point focal nommé |
| J1 Go réalisation | fin M7 | Comité de pilotage | Contrat signé, spécifications et architecture validées, AIPD terminée, demande ARTCI déposée |
| JC conventions signées | fin M8 (au plus tard fin M11) | Ministère et partenaires | Conventions CNAM, ONECI, CNTS signées |
| JA autorisation ARTCI | fin M10 (au plus tard fin M17) | ARTCI | Autorisation de traitement délivrée |
| J2 fin de recette et de sécurité | fin M15 | Comité clinique et responsable sécurité | Recette prononcée, aucune vulnérabilité critique ou haute après contre-test |
| J3 Go pilote | fin M17 | Comité de pilotage | J2, JA, JC, conventions des sites pilotes, production en service, formateurs formés |
| J4 Go extension | fin M27 | Ministère sur avis du comité | Indicateurs du pilote atteints, rapport validé |
| J5 Go généralisation | fin M41 | Ministère | Deux vagues stables, capacité nationale démontrée |
| J6 transfert | fin M62 | Ministère | Couverture nationale, exercice de reprise réussi, réception définitive |

## Équipe projet nécessaire par phase

Effectifs indicatifs en équivalents temps plein (ETP). Hypothèse : valeurs de dimensionnement à confirmer après l'architecture et à chiffrer par le contrôleur budgétaire. Les auditeurs et testeurs d'intrusion sont des prestations externes et ne sont pas comptés en ETP.

| Profil | Ph. 0 | Ph. 1 | Ph. 2 | Ph. 3 | Ph. 4 | Ph. 5 |
|---|---|---|---|---|---|---|
| Chef de projet | 1 | 1 | 1 | 1 | 1 | 1 |
| Coordinateur de déploiement régional | 0 | 0 | 0 | 0 | 2 | 3 |
| Médecin référent, expert clinique, product owner | 0,5 | 1 | 1 | 1 | 1 | 1 |
| Analyste métier | 0 | 1 | 1 | 1 | 1 | 0,5 |
| Architecte | 0 | 1 | 1 | 0,5 | 0,5 | 0,5 |
| Développeurs back-end et web | 0 | 0 | 4 | 2 | 3 | 3 |
| Développeurs mobile Android | 0 | 0 | 2 | 1 | 1 | 1 |
| Designer UI/UX | 0 | 0,5 | 1 | 0,5 | 0,5 | 0 |
| Administrateur de bases de données | 0 | 0,3 | 1 | 0,5 | 1 | 1 |
| Ingénieur d'exploitation et DevOps | 0 | 0 | 1 | 1 | 2 | 2 |
| Responsable et ingénieur sécurité | 0 | 0,5 | 1 | 0,5 | 1 | 1 |
| Testeurs | 0 | 0 | 2 | 1 | 1 | 1 |
| Juriste données personnelles | 0,2 | 1 | 0,3 | 0,3 | 0,5 | 0,5 |
| Responsable formation et formateurs | 0 | 0,5 | 1 | 2 | 4 | 6 |
| Support utilisateurs (astreinte 24 h sur 24 pour les urgences) | 0 | 0 | 0 | 3 | 6 | 10 |
| Total indicatif | 1,7 | 6,8 | 17,3 | 15,3 | 25,5 | 31,5 |

Le support doit couvrir la nuit et les week-ends dès le pilote, puisque le bris de glace sert surtout aux interventions d'urgence ; d'où au moins 3 ETP pour une astreinte en rotation. En phase 5, le ministère doit affecter ses propres agents (Hypothèse : 4 à 6 personnes de sa direction informatique) pour recevoir le transfert de compétences.

## Questions ouvertes pour la cheffe de projet et le porteur

1. Mode de contractualisation envisagé avec le ministère (Hypothèse P3) : il fixe la durée de T1.2, qui est sur le chemin critique.
2. Délai d'instruction de l'ARTCI pour un traitement de données de santé avec interconnexion au NNI et à la CMU : à demander directement à l'ARTCI ou à un juriste local.
3. Choix des sites pilotes et cibles chiffrées des indicateurs du pilote, à fixer en phase 1.
4. Nombre de régions par vague en phase 4, et définition de la « couverture nationale » visée à J6.

## Sources

- Intitulé du ministère (communiqué du Conseil des ministres de septembre 2025 et publications 2025) : https://www.gouv.ci/uploads/publications/17581394692.pdf ; https://sante.gouv.ci/index.php/actualite/1153 (intitulé à reconfirmer pour fin 2026).
- Plateforme Certinum de l'ARTCI pour les demandes d'autorisation de traitement, lancée le 2 juillet 2026 : https://www.aip.ci/cote-divoire-aip-lartci-lance-la-plateforme-numerique-certinum-pour-accelerer-la-conformite-a-la-loi-sur-la-protection-des-donnees-personnelles/ ; https://www.fratmat.info/article/2642985/economie/ntic/protection-des-donnees-a-caractere-personnel-certinum-entre-en-service-pour-accelerer-la-conformite-numerique-en-cote-divoire
- Régime de déclaration ou d'autorisation préalable de la loi n° 2013-450 : https://cio-mag.com/cote-divoire-artci-le-traitement-des-donnees-personnelles-desormais-soumis-a-une-autorisation-prealable ; texte de la loi : https://www.afapdp.org/wp-content/uploads/2018/05/Cote-Ivoire-LOI-SUR-LA-PROTECTION-DES-DONNEES-A-CARACTERE-PERSONNEL.pdf (non consulté, hôte inaccessible depuis l'environnement de travail ; articles et délais à vérifier).
- Délais d'instruction de l'ARTCI, délais de signature des conventions CNAM, ONECI et CNTS, et mode de passation des marchés publics : aucune source fiable trouvée, à vérifier.
