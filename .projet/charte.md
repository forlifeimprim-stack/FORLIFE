# Charte du projet « Carnet Vital CI » (nom provisoire)

Rédigée par Aundjuè (analyste) le 30 novembre 2026, tâche T01. Version 0.1, à valider par le porteur. Les références institutionnelles et légales citées ici sont sourcées dans `.projet/etat-des-lieux.md`.

## 1. Demande d'origine

Le porteur, Kouadio Koffi Elisée (structure FOR LIFE, Bingerville), veut proposer au ministère chargé de la Santé une plateforme nationale de « carnet médical ». Les éléments ci-dessous reprennent sa demande telle que résumée dans `.projet/contexte.md`, sans ajout :

- un dossier médical consultable « en quelques secondes » par un agent de santé authentifié, à partir du numéro CMU ou du NNI ;
- le bilan de santé, l'historique des soins, tous les médicaments prescrits, et une fiche de synthèse qui dit tout de suite quoi faire et quoi éviter pour les premiers soins en urgence ;
- un lien avec la banque de sang (CNTS) ;
- un rattachement au numéro CMU et au NNI ;
- s'appuyer sur l'existant observé à l'accueil des hôpitaux (tickets, vérification des soins payés), puis aller plus loin avec le dossier médical complet.

Livrables demandés maintenant : le dossier de projet présentable au ministère, le parcours technique, les systèmes de sécurité, la gestion de la base de données, les étapes de réalisation et un support de présentation. La réalisation de la plateforme vient plus tard.

## 2. Problème et constat

Le point de départ est un cas rapporté par le porteur. Lors d'un accident, des sapeurs-pompiers ont posé en urgence une perfusion à un blessé grave. Ils ne savaient rien de son état de santé, et les produits administrés ont contribué à son décès. Les secouristes ont agi de bonne foi ; il leur manquait l'information.

Le second constat porte sur l'arrivée à l'hôpital. Faute d'antécédents disponibles, il faut refaire des examens (groupe sanguin notamment) avant de traiter, et le porteur rapporte que des patients meurent pendant l'attente des résultats.

Ces deux cas sont des témoignages du porteur. Aucune donnée chiffrée nationale n'a été trouvée à ce stade sur le nombre de décès ou d'incidents liés à l'absence d'information médicale en urgence (voir question Q5).

Ce qui existe déjà réduit une partie du problème sans le régler. Le numéro CMU est devenu l'identifiant de santé unique dans les établissements publics et privés (décret n° 2024-623, numéro à vérifier au Journal officiel), et le ministère déploie un dossier patient informatisé (DPI) dans plusieurs centaines d'établissements. Ces dossiers restent attachés aux établissements. Aucune source consultée ne décrit une fiche d'urgence consultable sur le terrain par un secouriste, ni un groupe sanguin validé et partagé entre hôpitaux et CNTS.

## 3. Objectifs

### Objectif général

Mettre à disposition des intervenants de l'urgence et des soignants, en quelques secondes et de façon tracée, les informations médicales vitales d'une personne identifiée par son numéro CMU, afin d'éviter les gestes contre-indiqués et de réduire les délais avant traitement.

### Objectifs mesurables

Les cibles ci-dessous sont des propositions de l'analyste, sans référence nationale existante. Elles servent à fixer un ordre de grandeur pour le dossier présenté au ministère et seront révisées après l'étude de cadrage.

| N° | Objectif | Indicateur | Cible proposée | Échéance |
|---|---|---|---|---|
| O1 | Accès rapide à la fiche d'urgence | Temps entre la saisie du numéro (ou le scan) et l'affichage de la fiche, mesuré sur réseau mobile 3G | Cible proposée : 10 secondes au plus pour 95 % des consultations | Fin du pilote |
| O2 | Accès en mode dégradé | Part des consultations réussies sans réseau ou avec réseau insuffisant (QR code, fiche hors ligne, SMS ou USSD, selon l'option retenue) | Cible proposée : 90 % des tests terrain réussis | Fin du pilote |
| O3 | Groupe sanguin fiable | Part des dossiers du pilote dont le groupe sanguin est validé par un laboratoire ou le CNTS, avec source et date | Cible proposée : 60 % des dossiers ouverts dans le pilote | Fin du pilote |
| O4 | Allergies et traitements renseignés | Part des fiches d'urgence du pilote comportant au moins la rubrique allergies et la rubrique traitements en cours renseignées (y compris « aucune connue ») | Cible proposée : 80 % | Fin du pilote |
| O5 | Structures pilotes engagées | Nombre de structures signataires d'une convention pilote | Cible proposée : 5 (un CHU d'Abidjan, le SAMU, une compagnie du GSPM, une antenne ou un centre du CNTS, une pharmacie ou un laboratoire) | Début du pilote |
| O6 | Utilisation réelle en urgence | Nombre de consultations de fiches d'urgence par les secouristes et urgentistes du pilote | Cible proposée : à fixer après mesure du volume d'interventions de la zone pilote | Fin du pilote |
| O7 | Traçabilité des accès | Part des accès « bris de glace » journalisés et contrôlés a posteriori | 100 % (exigence, pas une cible) | Dès le pilote |
| O8 | Délai avant transfusion | Écart du délai entre arrivée et début de transfusion, avec et sans fiche disponible, dans le service pilote | Cible proposée : à fixer après mesure de la situation de départ | Fin du pilote |

Hypothèse : la durée du pilote, la zone et les dates relèvent du planificateur (Houphouet) et ne sont pas fixées ici.

## 4. Bénéficiaires

Bénéficiaires directs : les patients, en particulier ceux qui arrivent inconscients ou incapables de s'exprimer (accidentés de la route, malades chroniques en crise), et les personnes vivant avec une drépanocytose, un diabète, une insuffisance rénale, une épilepsie, une allergie grave ou un traitement anticoagulant.

Bénéficiaires professionnels : sapeurs-pompiers et secouristes, équipes du SAMU, urgentistes, médecins traitants, pharmaciens, biologistes, personnels du CNTS.

Bénéficiaires institutionnels : le ministère (données agrégées anonymisées pour le pilotage), la CNAM (réduction des actes redondants, à démontrer), le CNTS (meilleure connaissance des besoins).

## 5. Parties prenantes

L'influence est notée Forte, Moyenne ou Faible ; il s'agit d'une appréciation de l'analyste, à confirmer par le porteur.

| Acteur | Rôle dans le projet | Intérêt | Influence | Ce qu'on attend de lui |
|---|---|---|---|---|
| Ministère de la Santé, de l'Hygiène publique et de la Couverture maladie universelle (MSHPCMU) | Décideur, maître d'ouvrage pressenti (H2) | Continuité des soins, pilotage, cohérence avec le DPI et le futur PNDS 2026-2030 | Forte | Décision de lancer l'étude, désignation d'un référent, portage politique |
| Direction de l'informatique et de la santé digitale (DISD) du ministère | Autorité technique sectorielle, opérateur du DPI | Éviter un système concurrent du DPI, interopérabilité | Forte | Avis technique, accès aux référentiels, intégration au DPI |
| CNAM (gestionnaire de la CMU) | Partenaire d'identification et payeur possible | Identifiant CMU, maîtrise des dépenses, lutte contre la fraude | Forte | Accès à la vérification du numéro CMU, lien avec la feuille de soins, financement éventuel |
| ONECI | Partenaire d'identification (NNI) | Usage du NNI comme référence | Moyenne | Service de correspondance NNI et identité, si le NNI est retenu comme clé secondaire |
| CNTS | Partenaire transfusion | Sécurité transfusionnelle, connaissance des groupes, fidélisation des donneurs | Forte sur le volet sang | Transmission des groupages validés, règles d'affichage, lien avec l'application CNTSCI Mobile |
| SAMU | Utilisateur principal (régulation et intervention) | Information vitale avant et pendant l'intervention | Moyenne | Participation au pilote, définition du contenu de la fiche d'urgence, retours terrain |
| GSPM | Utilisateur principal (premiers secours) | Éviter les gestes contre-indiqués | Moyenne | Compagnie pilote, tests du mode dégradé, formation |
| CHU et hôpitaux généraux | Utilisateurs et alimentateurs | Gain de temps aux urgences, moins d'examens redondants | Forte sur l'adoption | Site pilote, alimentation des données (diagnostics, résultats), référents |
| Laboratoires d'analyses (publics et privés) | Alimentateurs | Valorisation des résultats, réduction des doublons | Moyenne | Transmission des résultats validés (groupe sanguin en priorité) |
| Pharmacies d'officine | Utilisateurs et alimentateurs | Historique des délivrances, détection d'interactions | Moyenne | Saisie ou transmission des délivrances, participation au pilote |
| Médecins traitants | Alimentateurs et utilisateurs | Synthèse fiable du patient | Moyenne | Validation de la fiche d'urgence de leurs patients |
| Patients et associations de patients (drépanocytose, diabète, etc.) | Bénéficiaires, titulaires des droits | Sécurité, confidentialité, maîtrise de leurs données | Moyenne, forte en image publique | Consentement, déclarations, retours d'usage |
| ARTCI | Autorité de contrôle (protection des données, loi n° 2013-450) | Conformité des traitements de données sensibles | Forte (peut bloquer) | Déclaration ou autorisation du traitement, avis sur l'hébergement et les transferts |
| CI-CERT (rattachement à vérifier) | Appui cybersécurité | Sécurité d'un système national | Moyenne | Avis sur le dispositif de sécurité, gestion des incidents |
| Ordres professionnels (médecins, pharmaciens, infirmiers et sages-femmes) | Garants de la déontologie | Secret médical, responsabilité des professionnels | Moyenne | Avis sur les règles d'accès et le bris de glace |
| Partenaires techniques et financiers (OMS, Banque mondiale, autres) | Financeurs possibles | Alignement sur les stratégies nationales | Moyenne | À identifier par le porteur (hors périmètre T01) |
| FOR LIFE (porteur) | Initiateur, proposant | Faire adopter le projet | Faible à moyenne vis-à-vis de l'État | Validation de la charte, réponses aux questions ouvertes, relation avec le ministère |

Le payeur n'est pas identifié. La demande d'origine ne dit pas qui finance l'étude, le pilote et l'exploitation (voir Q3).

## 6. Périmètre et exclusions

### Dans le périmètre du projet (de l'étude au déploiement)

- La fiche d'urgence standardisée et son accès rapide, y compris en mode dégradé.
- Le dossier de santé partagé : antécédents, allergies, traitements, historique des soins et des prescriptions, résultats d'analyses déposés par les structures.
- La recherche du patient par le numéro CMU (identifiant de santé légal), avec le NNI comme clé de recherche secondaire si l'ONECI et la CNAM l'acceptent.
- L'échange avec le CNTS sur le groupe sanguin validé.
- La gestion des accès : authentification des professionnels, profils, consentement, bris de glace, journal des accès, contrôle a posteriori.
- L'interopérabilité avec le DPI du ministère, le système de la CNAM et DHIS2 (agrégats anonymisés).
- L'espace patient (consultation de son dossier et de l'historique des accès).
- Le pilote, puis l'extension par étapes (H10).

### Dans le périmètre de la phase actuelle

Seuls les documents sont produits maintenant : dossier de projet, parcours technique, dispositif de sécurité, gestion de la base de données, étapes de réalisation, support de présentation. La plateforme n'est pas développée à ce stade.

### Exclusions

- Remplacer le DPI ou les logiciels hospitaliers existants : le projet s'y connecte.
- Prendre une décision clinique à la place du soignant, ou autoriser une transfusion sur la seule base du groupe affiché (H4).
- La facturation, le remboursement et la gestion des cotisations CMU, qui restent à la CNAM.
- La gestion des stocks de poches de sang, qui reste au CNTS.
- La téléconsultation, la prise de rendez-vous, l'imagerie médicale complète (stockage des images), sauf décision ultérieure.
- L'enrôlement CMU et la délivrance de la CNI.
- Toute exploitation commerciale des données.

## 7. Exigences

### Exigences obligatoires

| N° | Exigence | Origine |
|---|---|---|
| E1 | Le patient est identifié par son numéro CMU, identifiant de santé fixé par décret | Demande, décret n° 2024-623 (à vérifier) |
| E2 | Seul un professionnel authentifié accède au dossier, selon son profil | Demande (« agent de santé authentifié ») |
| E3 | La fiche d'urgence s'affiche en quelques secondes | Demande |
| E4 | La fiche d'urgence indique quoi faire et quoi éviter pour les premiers soins | Demande |
| E5 | Chaque donnée affichée comme fiable porte sa source (laboratoire, médecin, CNTS) et sa date ; une donnée déclarée par le patient est marquée « déclarative » | H5 |
| E6 | Le groupe sanguin affiché ne remplace jamais le groupage de contrôle ni le contrôle ultime au lit du malade | H4 |
| E7 | L'accès d'urgence sans consentement immédiat exige une justification, est journalisé et contrôlé a posteriori | H6 |
| E8 | Tout accès et toute modification sont tracés et consultables par le patient | Loi n° 2013-450, H6 |
| E9 | Le traitement est déclaré ou autorisé auprès de l'ARTCI avant la mise en service | Loi n° 2013-450 |
| E10 | Les données sont hébergées en Côte d'Ivoire, dans un centre de l'État ou agréé | H8 (base légale exacte à vérifier) |
| E11 | Les échanges utilisent des standards ouverts (HL7 FHIR, CIM-10 ou CIM-11, ATC, LOINC) | H9 |
| E12 | Un mode dégradé permet de lire la fiche minimale sans réseau fiable | H7 |
| E13 | L'État reste propriétaire des données | H2 |
| E14 | Le secret médical s'applique ; les profils non médicaux (administrateur, autorité de contrôle) ne voient pas le contenu médical nominatif | Loi sur l'Ordre des médecins, code de déontologie |

### Souhaits

| N° | Souhait | Origine |
|---|---|---|
| S1 | Recherche par NNI en plus du numéro CMU | Demande (NNI cité), à arbitrer avec E1 |
| S2 | Lecture par QR code sur la carte CMU ou un support remis au patient | H7 |
| S3 | Consultation par USSD ou SMS sécurisé | H7 |
| S4 | Alertes automatiques d'interactions médicamenteuses et de contre-indications | Demande (« quoi éviter ») |
| S5 | Lien avec l'application professionnelle du CNTS pour la commande de poches | Analyste, d'après l'existant |
| S6 | Réutilisation des informations de la feuille de soins CMU (actes payés, soins correspondants) | Demande (tickets d'accueil) |
| S7 | Interface en français et, à terme, messages vocaux en langues nationales pour l'espace patient | Analyste, à valider |
| S8 | Désignation par le patient d'une personne à prévenir | Analyste, d'après les exemples étrangers |

## 8. Fonctionnalités par profil

Le tableau décrit ce que chaque profil peut faire, sans choix technique. Les droits exacts seront fixés avec la sécurité (Caporal) et validés par les ordres professionnels.

| Profil | Consulter | Alimenter | Particularités |
|---|---|---|---|
| Secouriste, sapeur-pompier (GSPM) | Fiche d'urgence seulement | Compte rendu d'intervention court (gestes faits, produits administrés, heure) | Accès bris de glace avec motif ; mode dégradé ; pas d'accès au dossier complet |
| Urgentiste, équipe SAMU | Fiche d'urgence, puis dossier complet en bris de glace | Diagnostic d'urgence, traitements administrés, transfusion réalisée | Régulateur SAMU : consultation avant arrivée sur place |
| Médecin traitant | Dossier complet de ses patients (avec consentement) | Antécédents, diagnostics, prescriptions, validation de la fiche d'urgence | Valide les rubriques « à éviter » |
| Pharmacien | Traitements en cours, allergies, prescriptions | Délivrances | Alerte d'interaction au moment de la délivrance (souhait S4) |
| Laboratoire | Identité et prescription d'analyse | Résultats validés, dont le groupe sanguin, avec biologiste signataire | Un résultat déposé est daté et signé |
| CNTS | Groupe sanguin et historique transfusionnel | Groupages validés, réactions transfusionnelles, statut de donneur si le patient l'accepte | Règles d'affichage du groupe fixées avec le CNTS |
| Patient | Son dossier, sa fiche d'urgence, l'historique des accès | Données déclaratives (marquées comme telles), personne à prévenir, consentements, opposition au bris de glace si la règle retenue le permet | Accès possible par un proche autorisé (règle à définir) |
| Administrateur | Comptes, profils, journaux techniques, statistiques anonymisées | Gestion des habilitations et des structures | Pas d'accès au contenu médical nominatif |
| Autorité de contrôle (ARTCI, inspection du ministère, ordres sur saisine) | Journaux d'accès, rapports de contrôle des bris de glace | Aucune donnée médicale | Accès au contenu médical seulement dans le cadre légal d'une enquête (à vérifier) |

## 9. Contenu de la fiche d'urgence (données minimales)

Proposition de l'analyste, à valider par le SAMU, le GSPM, le CNTS et un comité médical. Chaque rubrique indique sa source et sa date, conformément à E5.

1. Identité : nom, prénoms, date de naissance, sexe, photo (si disponible via la CNAM), numéro CMU.
2. Personne à prévenir et téléphone.
3. Groupe sanguin et rhésus, avec mention « validé (laboratoire ou CNTS, date) » ou « déclaratif », et le rappel fixe : « ne dispense pas du groupage de contrôle ».
4. Allergies connues (médicaments, aliments, latex, produits de contraste), avec type de réaction ; « aucune allergie connue » est une valeur distincte de « non renseigné ».
5. Maladies chroniques et états à risque : drépanocytose (avec type si connu), diabète, insuffisance rénale, insuffisance cardiaque, épilepsie, asthme, VIH (affichage soumis à une règle de confidentialité à définir), hépatite, grossesse en cours.
6. Traitements en cours, en particulier anticoagulants, antiagrégants, insuline, antiépileptiques, corticoïdes.
7. À faire et à éviter : courte liste rédigée ou validée par un médecin (exemples : produits contre-indiqués, précautions de remplissage vasculaire).
8. Dispositifs implantés : stimulateur cardiaque, valve, prothèse.
9. Antécédents de transfusion et réactions transfusionnelles.
10. Directives particulières exprimées par le patient (refus de certains produits sanguins, par exemple), si le cadre légal ivoirien le permet (à vérifier).
11. Date de dernière mise à jour de la fiche et nom du professionnel qui l'a validée.

## 10. Critères de réussite

Le projet est considéré réussi à la fin du pilote si les conditions suivantes sont vérifiées par un contrôle indépendant :

- les cibles O1 à O5 et O7 sont atteintes ou l'écart est expliqué et accepté par le comité de pilotage ;
- aucun incident de sécurité clinique n'est imputé à une donnée affichée par la plateforme ;
- aucune violation de données personnelles notifiable n'est survenue, ou chaque incident a été traité selon la procédure ;
- l'ARTCI a délivré le récépissé ou l'autorisation requise avant la mise en service ;
- au moins une interface avec un système existant (DPI, CNAM ou CNTS) fonctionne en conditions réelles ;
- une enquête auprès des utilisateurs du pilote montre que la fiche est jugée utile par une majorité d'entre eux (seuil à fixer, cible proposée : 70 %) ;
- le ministère décide formellement de poursuivre, d'adapter ou d'arrêter.

Pour la phase documentaire en cours, le critère est la remise du dossier de projet et du support de présentation, validés par le porteur.

## 11. Contraintes

- Réglementaires : loi n° 2013-450 (données sensibles, déclaration ou autorisation ARTCI, transferts hors CEDEAO encadrés), loi n° 2013-451 sur la cybercriminalité, décret sur l'identifiant de santé CMU, secret médical et code de déontologie.
- Institutionnelles : le projet est une proposition d'un acteur privé à l'État ; rien ne se fait sans décision du ministère. Il doit s'articuler avec le DPI déjà déployé par la DISD.
- Terrain : réseau mobile irrégulier, smartphones Android d'entrée de gamme, zones rurales, connectivité limitée des établissements de premier contact (H7, confirmé par la presse sur la connectivité des établissements).
- Identification : environ 22,7 millions d'enrôlés à la CMU fin 2025 mais une distribution de cartes plus faible (près de 10 millions à fin septembre 2025, selon la presse) ; une partie des patients n'aura pas de carte sur elle.
- Format : montants en FCFA sans décimales, dates au format jour mois année, fuseau Africa/Abidjan (H11).

## 12. Hypothèses

Les hypothèses H1 à H11 de `.projet/contexte.md` sont reprises sans modification. L'analyste ajoute :

- Hypothèse A1 : le numéro CMU sera la clé principale du dossier, le NNI une clé secondaire, puisque le décret de 2024 fait du numéro CMU le seul identifiant de santé valable.
- Hypothèse A2 : la plateforme se positionne comme une couche nationale de partage (fiche d'urgence et synthèse) au-dessus des DPI existants, plutôt que comme un nouveau DPI.
- Hypothèse A3 : le CNTS dispose d'une base de groupages de donneurs et de patients exploitable ; aucune source ne le confirme à ce jour.
- Hypothèse A4 : la fiche d'urgence est validée par un médecin avant d'être affichée comme fiable ; avant validation, elle s'affiche comme déclarative.

## 13. Questions ouvertes au porteur

- Q1. Le décret de juillet 2024 fait du numéro CMU le seul identifiant de santé. Acceptez-vous que le NNI ne soit qu'une clé de recherche secondaire, et avez-vous déjà eu un contact avec la CNAM ou l'ONECI à ce sujet ?
- Q2. Le ministère déploie déjà un dossier patient informatisé par la DISD. Avez-vous un contact à la DISD, et voulez-vous présenter le projet comme un module national d'urgence relié au DPI (hypothèse A2) ou comme une plateforme distincte ?
- Q3. Qui finance l'étude, le pilote et l'exploitation : le ministère, la CNAM, un partenaire technique et financier, FOR LIFE ? Quel rôle FOR LIFE souhaite-t-il garder après l'adoption (concepteur, opérateur, simple initiateur) ?
- Q4. Le nom « Carnet Vital CI » vous convient-il ?
- Q5. Pouvez-vous documenter le cas de l'accident (date, lieu, structure intervenue, sans données nominatives) ou d'autres cas, pour étayer le constat dans le dossier présenté au ministère ?

## Sources

Les URL des références citées (ministère, CMU, CNAM, CNTS, DISD, lois, exemples étrangers) figurent dans `.projet/etat-des-lieux.md`, section « Sources ».
