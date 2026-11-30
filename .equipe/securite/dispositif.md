# Dispositif de sécurité de « Carnet Vital CI »

Rédigé par Caporal (sécurité) le 30 novembre 2026, tâche T03. Version 0.1, destinée au dossier remis au ministère chargé de la Santé. Le modèle de menaces détaillé se trouve dans `menaces.md` (même dossier) ; les renvois « S01 » à « S22 » y correspondent.

Ce document décrit les mesures prévues dès la conception. Aucun système n'existe encore, rien n'a été testé. Aucune plateforme n'est à l'abri d'une attaque : le dispositif vise à rendre les atteintes difficiles, à les détecter vite, à en limiter l'ampleur et à pouvoir reprendre le service. Les références légales ont été recherchées sur le web le 30 novembre 2026 ; plusieurs numéros d'articles n'ont pas pu être lus dans le texte officiel et portent la mention « à vérifier ». Une relecture par un juriste ivoirien du droit du numérique et de la santé est nécessaire avant remise.

## 1. Principes

La plateforme traite des données de santé de toute la population, rattachées au NNI et au numéro CMU. Elle sert aussi à décider en urgence. Deux risques dominent donc : la divulgation (secret médical, discrimination) et l'information fausse ou indisponible au moment où un soignant en a besoin. Les mesures suivent six règles.

1. Le moindre privilège : chaque personne et chaque système ne voit que ce que sa mission exige, au moment où il en a besoin.
2. La défense en profondeur : aucune mesure unique ne protège seule une donnée.
3. La traçabilité de chaque accès, visible par le patient.
4. La source et la date de chaque information clinique sont affichées (hypothèse H5 du contexte), et une donnée de sécurité transfusionnelle ne remplace jamais les contrôles réglementaires (H4).
5. La sécurité par défaut : données ultra sensibles masquées, comptes inactifs désactivés, flux fermés tant qu'ils ne sont pas justifiés.
6. La souveraineté : données hébergées en Côte d'Ivoire (H8), clés de chiffrement détenues par l'État.

Positionnement retenu (charte du projet, `.projet/charte.md`). Le patient est identifié par son numéro CMU, identifiant de santé unique fixé par un décret de juillet 2024 (numéro cité comme n° 2024-623, à vérifier ; source : https://www.aip.ci/cote-divoire-aip-le-numero-dimmatriculation-de-la-cmu-reconnu-desormais-comme-unique-identifiant-de-sante-gouvernement/). Le NNI n'est qu'une clé de recherche secondaire. La plateforme est une couche nationale raccordée au dossier patient informatisé (DPI) que la DISD déploie déjà dans environ 258 établissements (source : https://www.sikafinance.com/marches/cote-divoire-sante-le-dossier-patient-informatise-interconnecte-258-hopitaux_64481) : le DPI reste le système de production des données de soins dans l'établissement, la plateforme en reçoit un sous-ensemble et le sert en urgence. Le raccordement au DPI est donc une interconnexion avec un système de l'État, soumise aux exigences de la section 12.

Couverture des exigences de la charte :

| Exigence | Où elle est traitée |
|---|---|
| E2. Seul un professionnel authentifié accède au dossier, selon son profil | Sections 4 et 5 |
| E7. Accès d'urgence justifié, journalisé, contrôlé a posteriori | Section 6 ; règles S10 de `menaces.md` |
| E8. Tout accès et toute modification tracés et consultables par le patient | Sections 7 et 10 |
| E9. Déclaration ou autorisation ARTCI avant la mise en service | Section 3 ; liste de contrôle, section 18 (exigence bloquante avant le pilote) |
| E10. Hébergement en Côte d'Ivoire, centre de l'État ou agréé | Principe 6, sections 9 et 14 ; liste de contrôle, phase de conception |
| E14. Secret médical ; administrateurs et autorité de contrôle sans accès au contenu médical nominatif | Sections 5, 9 et 10 |

Référentiels techniques retenus : OWASP ASVS (niveau 3 visé pour les fonctions qui touchent au dossier, à l'authentification et au bris de glace, niveau 2 ailleurs), OWASP API Security Top 10, OWASP MASVS et MASTG pour l'application mobile, ISO/IEC 27001 pour le système de management de la sécurité, ISO/IEC 27799 pour son application à la santé, et les principes de l'hébergement de données de santé (hébergeur qualifié, contrat d'hébergement, contrôle des accès des personnels de l'hébergeur, plan de continuité).

## 2. Gouvernance

Hypothèse G1 : le ministère chargé de la Santé est maître d'ouvrage et responsable du traitement au sens de la loi n° 2013-450 ; FOR LIFE et les prestataires retenus sont sous-traitants. L'intitulé exact du ministère et la répartition des rôles avec la CNAM restent à confirmer (point ouvert du contexte, H2).

| Fonction | Rôle dans le dispositif | Rattachement proposé |
|---|---|---|
| Responsable du traitement | Décide des finalités, signe les déclarations et demandes d'autorisation à l'ARTCI, répond devant la loi | Ministère chargé de la Santé (hypothèse G1) |
| RSSI de la plateforme | Pilote la politique de sécurité, la gestion des risques, les audits, la réponse aux incidents ; correspondant de l'ANSSI et du CI-CERT | Direction chargée de l'information sanitaire du ministère, indépendant des équipes de développement |
| DPO ou correspondant à la protection des données | Veille au respect de la loi n° 2013-450, tient le registre des traitements, traite les demandes des patients, interlocuteur de l'ARTCI. L'existence et l'intitulé d'un correspondant dans le droit ivoirien sont à vérifier | Ministère, distinct du RSSI |
| Médecin responsable de l'information médicale | Garant du secret médical, valide les règles d'accès cliniques, revoit les bris de glace | Désigné par le ministère, en lien avec l'Ordre des médecins |
| Comité d'éthique | Avis sur les règles de masquage, sur toute réutilisation secondaire (recherche, statistiques), sur les règles de détection qui surveillent les agents | Comité national d'éthique compétent en santé (intitulé à vérifier), avec représentants des patients et des associations de personnes vivant avec le VIH |
| Comité de pilotage sécurité | Arbitre les risques résiduels, suit les plans d'action | Ministère, CNAM, ONECI, CNTS, ANSSI ou CI-CERT, ordres professionnels |
| Cellule de surveillance (« la Vigie ») | Reçoit et traite les alertes de détection | Exploitant, sous l'autorité du RSSI |

Un système de management de la sécurité conforme à ISO/IEC 27001, complété par ISO/IEC 27799, sera mis en place avant le pilote, avec un objectif de certification à fixer par le comité de pilotage.

## 3. Cadre légal ivoirien

Les textes ci-dessous ont été identifiés par recherche web. Les pages consultées sont des copies du Journal officiel, des bases juridiques ou de la presse ; les dispositions précises doivent être relues sur le texte officiel.

**Loi n° 2013-450 du 19 juin 2013 relative à la protection des données à caractère personnel.** Elle classe les données relatives à la santé parmi les données sensibles. Le traitement est soumis à une formalité préalable auprès de l'ARTCI : déclaration préalable (article 5 selon une source secondaire), et autorisation préalable pour les catégories sensibles dont la santé (numéro d'article à vérifier). Une communication de l'ARTCI indique que tout traitement doit faire l'objet d'une déclaration préalable ou d'une autorisation. Conséquence pour le projet : une demande d'autorisation préalable doit être déposée par le responsable du traitement avant le pilote, avec le dossier de sécurité. Transferts hors du pays : la loi interdit le transfert vers un « pays tiers » (défini comme tout État non membre de la CEDEAO) qui n'assure pas un niveau de protection adéquat, et le soumet à autorisation de l'ARTCI (article à vérifier). Le dispositif retient une règle plus stricte : aucune donnée de santé nominative hors de Côte d'Ivoire, y compris pour les sauvegardes, la supervision ou le support d'un éditeur étranger. Obligation de notifier les violations de données à l'ARTCI et aux personnes : non confirmée par la recherche, à vérifier.
Sources : https://cms21.anac.ci/uploads/748534/LOI_2013-450.pdf ; https://www.afapdp.org/wp-content/uploads/2018/05/Cote-Ivoire-LOI-SUR-LA-PROTECTION-DES-DONNEES-A-CARACTERE-PERSONNEL.pdf ; https://natlex.ilo.org/dyn/natlex2/r/natlex/fe/details?p3_isn=104182 ; https://www.dlapiperdataprotection.com/?c=CI&t=law ; https://cio-mag.com/cote-divoire-artci-le-traitement-des-donnees-personnelles-desormais-soumis-a-une-autorisation-prealable

**ARTCI, autorité de protection des données.** L'Autorité de régulation des télécommunications/TIC de Côte d'Ivoire exerce les fonctions d'autorité de protection prévues par la loi n° 2013-450. Son texte de création (ordonnance n° 2012-293 du 21 mars 2012 selon une source secondaire) est à vérifier.
Source : https://dataprotection.africa/?p=3968

**Loi n° 2013-451 du 19 juin 2013 relative à la lutte contre la cybercriminalité.** Elle réprime notamment l'accès frauduleux et le maintien frauduleux dans un système d'information (articles 4 à 8 selon une source secondaire, à vérifier). Elle fonde les plaintes en cas d'intrusion, d'extraction ou de revente de données (S04, S12). Elle a été modifiée en 2023 (articles 17, 33, 58, 60, 62 et 66) par une loi du 7 juin 2023 dont le numéro diffère selon les sources (n° 2023-593 ou n° 2023-393), à vérifier au Journal officiel.
Sources : https://www.artci.ci/images/stories/pdf/lois/loi_2013_451.pdf ; https://www.coe.int/fr/web/octopus/-/cote-ivoire ; https://loidici.biz/2023/10/22/loi-n-2023-593-du-7-juin-2023-modifiant-les-articles-17-33-58-60-62-et-66-de-la-loi-n-2013-451-du-19-juin-2013-relative-a-la-lutte-contre-la-cybercriminalite/lois-article-par-article/plus-de-textes-de-lois/46819/naty/?hl=fr-

**Loi sur les transactions électroniques.** Elle encadre notamment la signature électronique, utile pour signer les prescriptions et les comptes rendus. Numéro et date (loi n° 2013-546 du 30 juillet 2013 selon notre connaissance, non confirmée par la recherche) à vérifier.
Source : https://sherloc.unodc.org/cld/uploads/res/document/civ/a/Loi_transactions_electroniques.pdf

**ANSSI et CI-CERT.** Le décret n° 2024-958 du 30 octobre 2024 crée l'Agence nationale de la sécurité des systèmes d'information (ANSSI). Le 30 avril 2025, l'ARTCI lui a transféré ses missions de cybersécurité et de confiance numérique, et le CI-CERT (centre national de veille et de réponse aux incidents de sécurité informatique) est passé sous sa tutelle. Un communiqué de l'ARTCI de 2024 rappelait que tout exploitant de système d'information, public ou privé, doit informer immédiatement le CI-CERT d'un incident, et donnait les canaux signalement.cicert.ci et incidents@cicert.ci. Les canaux en vigueur depuis le transfert à l'ANSSI sont à vérifier. La presse annonce des audits obligatoires de l'ANSSI à partir de 2027 : texte et périmètre à vérifier, car la plateforme pourrait y être soumise.
Sources : https://www.aip.ci/cote-divoire-aip-lartci-transfere-ses-missions-en-matiere-de-cybersecurite-et-de-confiance-numerique-a-lanssi/ ; https://www.koaci.com/article/2025/05/08/cote-divoire/technologie/cote-divoire-cybersecurite-lartci-transfere-ses-attributions-et-competences-a-lanssi-le-debut-dune-nouvelle-ere-tournee-vers-lefficacite-la-resilience-et-la-souverainete-numerique_186693.html ; https://business.abidjan.net/communique/8567-centre-national-de-veille-et-de-reponse-aux-incidents-de-securite-informatique-denomme-cote-divoire-computer-emergency-response-team-ci-cert ; https://digitalmag.ci/ci-cert-detecter-signaler-riposter-face-aux-cyberattaques/

**Exercice de la médecine, secret médical et déontologie.** La loi n° 2024-240 du 24 avril 2024 portant exercice de la médecine soumet le médecin au secret médical et au code de déontologie. Un nouveau code de déontologie médicale a été adopté sous forme de loi (cité comme loi n° 2025-524 par le président du Conseil national de l'Ordre des médecins ; numéro et date de promulgation à vérifier ; le projet était examiné au Sénat le 5 juin 2025). Il remplace un code issu de la loi n° 62-248 du 31 juillet 1962. Le président de l'Ordre rappelle que le secret médical s'applique tel quel aux échanges numériques. Les textes équivalents pour les pharmaciens, les infirmiers et les sages-femmes (projets de loi adoptés en 2024 selon la presse) et la sanction pénale de la violation du secret professionnel dans le Code pénal sont à vérifier.
Sources : https://loidici.biz/?p=67879 ; https://www.fratmat.info/article/2644216/societe/dr-bakayoko-aboubakar-sidick-president-du-conseil-national-de-lordre-des-medecins-de-cote-divoire-lordre-porte-un-regard-positif-mais-vigilant-interview ; https://www.aip.ci/cote-divoire-aip-le-senat-examine-trois-projets-de-loi-majeurs-pour-renforcer-le-secteur-sanitaire/ ; https://www.village-justice.com/articles/Textes-oeuvre-responsabilite-medicale,16196.html ; https://www.koaci.com/article/2024/06/12/cote-divoire/societe/cote-divoire-profession-infirmiere-sage-femme-et-de-maieuticien-ce-que-prevoit-les-nouveaux-projets-de-loi-adoptes-par-les-deputes_178625.html

**Loi n° 2014-430 du 14 juillet 2014 relative au VIH et au sida** (prévention, protection et répression), avec son décret d'application n° 2017-846 du 20 décembre 2017. Elle est décrite comme protectrice des droits des personnes vivant avec le VIH. Ses dispositions sur la confidentialité du statut sérologique n'ont pas pu être lues, à vérifier : elles justifient le masquage par défaut (section 8).
Sources : https://www.hivjustice.net/country/ci/ ; https://academy.hivjustice.net/wp-content/uploads/2018/10/COTE-DIVOIRE-LEA-RAPPORT-FINAL.pdf

**Télémédecine.** Le décret n° 2018-361 est cité comme encadrant la téléconsultation, la télé-expertise et la réponse médicale urgente. Référence lue dans un résumé de recherche seulement, à vérifier ; son actualisation est annoncée par l'Ordre des médecins.
Source : à vérifier.

**Hébergement des données de santé.** Aucun régime ivoirien spécifique d'agrément des hébergeurs de données de santé n'a été trouvé. Une analyse de 2025 indique que la loi n° 2013-450 n'a pas été conçue pour les enjeux propres aux données de santé et qu'un cadre sectoriel est en préparation : à vérifier auprès de la direction chargée de l'information sanitaire et de l'ARTCI.
Source : https://ci.linkedin.com/in/sibim-ehealth-06a429409 (publication secondaire, à vérifier).

## 4. Identification et authentification des professionnels

Un compte professionnel n'est créé qu'après trois vérifications : l'identité de la personne (CNI, NNI), son inscription à l'ordre ou au registre de sa profession (Ordre des médecins, Ordre des pharmaciens, ordre ou registre des infirmiers et sages-femmes, organisme de rattachement pour les secouristes et les agents CNTS), et son affectation dans un établissement qui la déclare. L'établissement et l'ordre deviennent responsables de signaler un départ, une suspension ou une radiation ; une synchronisation périodique avec les listes des ordres, si ceux-ci les tiennent sous forme exploitable (à vérifier), désactive les comptes concernés.

L'authentification forte est obligatoire pour tout accès à des données de santé. La solution cible est une carte professionnelle à puce ou une clé de sécurité FIDO2, émise à l'enrôlement. Les solutions de repli, pour les sites qui ne disposent pas de lecteur, sont une application d'authentification sur un téléphone enregistré, puis l'OTP par SMS en dernier recours, plus exposé à l'échange de carte SIM. Le service d'identité (type Keycloak) applique les protocoles OpenID Connect et OAuth 2.1, avec des jetons d'accès de quelques minutes, liés au client par certificat ou par preuve de possession.

Les sessions sont courtes : verrouillage après 5 minutes d'inactivité sur les postes partagés, durée maximale d'une garde (8 à 12 heures, à valider avec les établissements), reconnexion rapide par carte ou par code. Les comptes inactifs depuis 90 jours sont suspendus. Les comptes génériques (« accueil1 », « urgences ») sont interdits.

## 5. Modèle d'autorisation

L'autorisation combine trois éléments, tous contrôlés côté serveur, objet par objet.

Le rôle fixe ce qu'une personne peut voir et faire au maximum. Le contexte de soin ouvre l'accès à un patient précis : admission dans le service, rendez-vous, ordonnance à servir, demande d'avis, prise en charge par une équipe de secours. La relation thérapeutique (médecin traitant déclaré, équipe de soins d'un épisode) prolonge l'accès dans le temps, avec une durée bornée après la fin de l'épisode.

| Rôle | Fiche d'urgence | Dossier complet | Écriture | Données ultra sensibles |
|---|---|---|---|---|
| Secouriste | Par bris de glace, durée courte | Non | Observations d'intervention | Non |
| Urgentiste | Oui en contexte d'urgence | Par bris de glace motivé | Oui | Démasquage motivé |
| Médecin | Oui en contexte de soin | Oui en contexte de soin ou relation thérapeutique | Diagnostics, prescriptions, comptes rendus | Démasquage motivé |
| Infirmier, sage-femme | Oui en contexte de soin | Partie utile aux soins de son service | Soins, constantes | Non par défaut |
| Pharmacien | Allergies et traitements | Ordonnance à servir seulement | Délivrance | Non |
| Biologiste | Non | Non | Dépôt de résultats signés | Résultats qu'il produit |
| Agent CNTS | Données transfusionnelles | Non | Groupage, phénotype, incidents transfusionnels | Non |
| Agent d'accueil | Non | Non | Identité, couverture, tickets | Non |
| Patient | Sa fiche | Son dossier | Données déclaratives, marquées comme telles | Les siennes, masquées tant qu'il ne les affiche pas |
| Administrateur technique | Non | Non | Configuration | Non |
| Auditeur, autorité de contrôle (ARTCI, inspection) | Non | Non | Non | Non ; lecture des journaux pseudonymisés, sans contenu médical ; levée de la pseudonymisation d'une entrée sur demande motivée, tracée, validée par le DPO |

Conformément à l'exigence E14, aucun profil non médical (administrateur technique, exploitant, hébergeur, auditeur, autorité de contrôle, agent d'accueil) ne voit de contenu médical nominatif. Le contrôle se fait sur les journaux, qui décrivent l'accès (type de ressource générique, sans libellé clinique) et non son contenu, et sur les preuves de conformité. Si une autorité doit examiner un contenu médical nominatif dans une procédure prévue par la loi, l'examen se fait par l'intermédiaire du médecin responsable de l'information médicale.

La fiche d'urgence est un sous-ensemble restreint : identité, groupe sanguin avec son statut (confirmé par le CNTS ou un laboratoire, ou déclaratif), allergies, traitements en cours qui changent la conduite (anticoagulants, insuline, antiépileptiques), maladies chroniques qui changent la conduite (drépanocytose, diabète, insuffisance rénale, épilepsie, cardiopathie), dispositifs implantés, personne à prévenir, consignes « à faire / à éviter » validées par un médecin. Elle ne montre ni les comptes rendus, ni les diagnostics anciens, ni les données ultra sensibles sauf règle validée par les cliniciens et le comité d'éthique quand une donnée change la conduite à tenir.

## 6. Bris de glace

Le bris de glace permet d'ouvrir une fiche ou un dossier sans contexte de soin préalable, quand le patient est inconscient ou hors d'état de consentir et qu'un retard mettrait sa santé en danger (H6). La procédure suit huit étapes.

1. Le professionnel identifie le patient (NNI, CMU, QR code ou recherche encadrée) et demande l'accès d'urgence.
2. L'écran rappelle que l'accès est tracé, contrôlé et notifié au patient.
3. Le professionnel choisit un motif dans une liste (patient inconscient, détresse vitale, accident collectif, autre) et ajoute un texte libre ; il renseigne le numéro d'intervention du SAMU ou du GSPM quand il existe.
4. Il confirme par une nouvelle authentification forte.
5. L'accès est ouvert pour une durée courte et un périmètre fixé par son rôle : fiche d'urgence pendant 1 heure pour un secouriste, dossier complet pendant 4 heures pour un urgentiste habilité (durées à valider avec les médecins urgentistes).
6. Chaque bris de glace crée une fiche de revue transmise au médecin responsable de l'information médicale (ou à un référent de l'établissement), qui la clôt sous 72 heures : justifié, à expliquer, abusif.
7. Le patient voit l'accès dans son journal, avec le nom, la fonction, l'établissement, le motif et l'heure, et reçoit une notification dès que son état le permet (choix du canal par le patient).
8. Un usage abusif entraîne la suspension du droit de bris de glace, un signalement à l'employeur et à l'ordre, et le cas échéant une plainte.

La Vigie applique les règles de S10 (`menaces.md`). Les statistiques de bris de glace par établissement sont présentées chaque trimestre au comité de pilotage.

## 7. Consentement et droits du patient

Hypothèse C1 : la base légale du traitement pour les soins est une mission d'intérêt public ou une obligation légale prévue par un texte, et non le seul consentement, ce qui permet la fiche d'urgence pour tous. Cette base doit être confirmée par le juriste et figurer dans la demande d'autorisation à l'ARTCI. Le consentement du patient reste demandé pour tout ce qui va au delà : partage avec un professionnel hors équipe de soins, démasquage permanent d'une donnée ultra sensible, recherche, notifications.

Le patient exerce ses droits depuis le portail, par l'intermédiaire de son médecin, ou au guichet d'un établissement pour ceux qui n'ont pas de téléphone ni d'accès à internet :

- accès à son dossier et à sa fiche d'urgence, sous une forme lisible ;
- rectification d'une donnée inexacte : la demande est instruite par un professionnel, l'ancienne valeur reste dans l'historique ;
- opposition à certains partages ou usages (recherche, statistiques non anonymes), et choix des personnes à prévenir ;
- consultation de la liste de toutes les personnes qui ont ouvert ou modifié son dossier, avec date, heure, fonction, établissement, motif et, pour une modification, la donnée concernée avec son ancienne et sa nouvelle valeur (exigence E8) ;
- signalement d'un accès qu'il juge illégitime, traité par le DPO avec réponse motivée ;
- masquage de données qu'il ne veut pas voir figurer dans sa fiche d'urgence, sauf si un médecin juge le masquage dangereux, auquel cas la décision est expliquée et tracée.

Le droit à l'effacement est limité par l'obligation de conserver le dossier médical : durée de conservation à fixer selon le droit ivoirien, à vérifier.

## 8. Données ultra sensibles

Sont masquées par défaut : statut VIH et hépatites virales, santé mentale et psychiatrie, interruption volontaire ou médicale de grossesse, santé sexuelle et infections sexuellement transmissibles, addictions, violences subies (sexuelles, conjugales), données génétiques, et toute autre catégorie désignée par le comité d'éthique. Le masquage couvre aussi ce qui les révèle par déduction : médicaments (antirétroviraux, psychotropes), analyses, libellés de service ou d'acte.

Ces données sont chiffrées par champ avec une clé distincte. Leur démasquage est réservé aux rôles cliniques qui en ont besoin, exige un motif, est journalisé et visible par le patient. Elles ne sont jamais transmises à la CNAM, aux pharmacies hors besoin de délivrance, aux employeurs ni aux assureurs. Les pharmacies délivrant des antirétroviraux sont traitées dans un circuit à part, à définir avec le programme national concerné.

## 9. Chiffrement et gestion des clés

| Couche | Mesure |
|---|---|
| En transit | TLS 1.3 sur toutes les liaisons externes, TLS 1.2 minimum toléré seulement pour un partenaire qui ne peut pas faire mieux, sur dérogation datée ; authentification mutuelle par certificats entre services et avec les systèmes partenaires ; HSTS ; épinglage de certificat dans l'application mobile |
| Au repos | Chiffrement des disques, de la base PostgreSQL, du serveur FHIR, des fichiers déposés et des sauvegardes |
| Par champ | Chiffrement applicatif des identifiants nationaux, des données ultra sensibles et des notes libres, avec clés distinctes par catégorie ; les administrateurs techniques ne voient que des valeurs chiffrées |
| Identifiants | Numéro CMU (identifiant principal) et NNI (clé secondaire) stockés chiffrés, avec une empreinte à clé secrète pour la recherche exacte ; pseudonyme interne pour relier les données ; le NNI n'est conservé que si la CNAM et l'ONECI l'acceptent |
| Hébergement | Serveurs, HSM, sauvegardes, site de secours et supervision en Côte d'Ivoire, dans un centre de données de l'État ou agréé (exigence E10) ; les personnels de l'hébergeur n'accèdent qu'à des données chiffrées |
| Gestion des clés | Clés maîtresses dans des HSM détenus par l'État, sur le territoire ; administration des HSM séparée de l'exploitation, avec contrôle à plusieurs personnes ; rotation planifiée ; procédure de séquestre et de reprise documentée |
| Signature | Signature des résultats de laboratoire, des prescriptions et des comptes rendus, avec horodatage fiable |

## 10. Journalisation et traçabilité

Chaque lecture et chaque écriture d'une donnée de santé produisent une entrée : qui (compte nominatif), quoi (patient pseudonymisé, ressource), quand (horodatage synchronisé), d'où (terminal, établissement), pourquoi (contexte de soin ou motif de bris de glace), résultat (autorisé ou refusé).

Le journal est écrit vers un stockage en ajout seul, chaîné par empreintes (chaque bloc contient l'empreinte du précédent), avec une empreinte périodique scellée hors de la plateforme. L'application qui produit les journaux ne peut ni les modifier ni les effacer ; les administrateurs de production non plus. Une copie est conservée chez un tiers de confiance ou dans un système distinct de l'État (à choisir). Le journal contient lui-même des données de santé : son accès est restreint aux auditeurs et au DPO, et sa durée de conservation est à fixer avec l'ARTCI.

La Vigie corrèle ces journaux avec les journaux techniques (passerelle, identité, systèmes, réseau) et applique les règles de détection de `menaces.md`.

## 11. Sécurité de l'application mobile

L'application des secouristes suit OWASP MASVS (niveau L2 et contrôles de résistance à la rétro ingénierie, MASVS-RESILIENCE) et est vérifiée selon le MASTG.

- Terminaux fournis et gérés par l'organisme du secouriste via une solution de gestion de flotte : chiffrement, code de verrouillage obligatoire, effacement à distance, blocage des terminaux rootés.
- Accès à l'application par code ou biométrie à chaque ouverture, en plus du compte professionnel.
- Données hors ligne limitées à la fiche d'urgence des patients strictement nécessaires (par exemple ceux d'un événement déclaré), chiffrées avec une clé du magasin de clés matériel (Android Keystore), effacées automatiquement après un délai court (24 à 72 heures, à valider).
- Aucun export, partage, capture d'écran ni copie dans le presse papiers ; aucune donnée dans les journaux du téléphone ni dans les notifications.
- Jetons courts, révocables à distance ; épinglage de certificat ; contrôle d'intégrité de l'application.
- Si un canal SMS ou USSD est retenu pour le mode dégradé, il ne transporte aucune donnée médicale en clair : seulement une demande authentifiée et une réponse minimale validée par le comité d'éthique. Ces canaux ne sont pas chiffrés de bout en bout.

## 12. Sécurité des interconnexions

Chaque raccordement (DPI de la DISD, CNAM, ONECI, CNTS, DHIS2, laboratoires, pharmacies, logiciels hospitaliers) fait l'objet d'une convention qui reprend les exigences suivantes, détaillées en section 6 de `menaces.md` : compte de service dédié à privilège minimal ; lecture seule par défaut ; aucune donnée d'identification du système source en clair (secrets en coffre ou HSM, certificats mutuels, rotation) ; toute donnée entrante traitée comme non fiable (schéma strict, contrôle de cohérence, quarantaine, marquage de la source) ; cloisonnement réseau dans une zone d'échange dédiée ; journal horodaté de chaque échange, non modifiable par l'application ; moyen de couper la liaison immédiatement, des deux côtés, sans arrêter le système source, testé au moins une fois par an.

Pour le DPI, flux principal de données cliniques, deux règles s'ajoutent : la plateforme ne reçoit que le sous-ensemble utile à la fiche d'urgence et au résumé national, avec l'établissement, l'auteur et la date d'origine de chaque donnée ; et une donnée corrigée dans le DPI est corrigée dans la plateforme par le même flux, sans saisie parallèle. La compromission d'un établissement raccordé au DPI ne doit pas ouvrir l'accès aux données des autres établissements par la plateforme.

Les partenaires privés (laboratoires, pharmacies, cliniques) passent en plus un audit de sécurité avant raccordement, reçoivent des comptes nominatifs pour leurs agents, et acceptent un droit d'audit.

## 13. Sécurité du développement

- Exigences de sécurité tirées d'OWASP ASVS inscrites dans chaque récit utilisateur, et modèle de menaces mis à jour à chaque évolution d'architecture.
- Revue de code par au moins une seconde personne pour toute modification, et par l'équipe sécurité pour l'authentification, l'autorisation, le bris de glace, le chiffrement et les interconnexions.
- Analyse statique du code, analyse des dépendances et des licences, inventaire des composants (SBOM), recherche de secrets dans le dépôt, analyse des images de conteneur, à chaque intégration.
- Dépendances figées et vérifiées, artefacts signés, chaîne de construction isolée, pas d'accès des développeurs à la production.
- Données de test synthétiques ; aucune donnée réelle de patient hors production.
- Tests d'intrusion par un prestataire indépendant de l'équipe de développement avant chaque mise en production majeure (pilote, extension régionale, nationale, et toute refonte de l'authentification ou des interconnexions), avec correction des failles critiques et élevées avant ouverture.
- Programme de signalement de vulnérabilités (adresse dédiée, engagement de réponse), à ouvrir à partir de l'extension régionale.

## 14. Continuité et reprise

- Sauvegardes chiffrées selon la règle 3-2-1 : trois copies, deux supports, une copie hors ligne ou immuable, sur un second site en Côte d'Ivoire ; les comptes de production ne peuvent pas les effacer.
- Restauration testée chaque trimestre sur un environnement isolé, avec mesure du temps réel.
- Objectifs de reprise à fixer par le comité de pilotage. Hypothèse de départ : fiche d'urgence indisponible au plus 1 heure, perte de données au plus 15 minutes ; dossier complet indisponible au plus 24 heures.
- Site de secours capable de servir au moins la fiche d'urgence.
- Procédure papier de repli connue des services d'urgence, exercée lors des simulations.
- Exercice de crise annuel incluant un scénario de rançongiciel et un scénario de catastrophe (S03, S07).

## 15. Gestion des incidents et notification

La cellule de surveillance qualifie chaque alerte. Un incident confirmé déclenche la procédure suivante.

1. Confinement : révocation des comptes ou jetons concernés, isolement des composants, coupure d'une interconnexion si nécessaire.
2. Information immédiate du RSSI, du DPO et du responsable du traitement.
3. Signalement au CI-CERT ou à l'ANSSI sans délai, comme le rappelait l'ARTCI pour tout exploitant de système d'information (canaux actuels à vérifier).
4. Notification à l'ARTCI d'une violation de données personnelles : obligation et délai légal à vérifier dans la loi n° 2013-450 et les textes de l'ARTCI. Le dispositif retient par prudence un délai interne de 72 heures après la découverte.
5. Information des personnes concernées quand la violation présente un risque pour elles, dans un langage simple, avec les mesures à prendre ; canal adapté (SMS, appel, courrier par l'établissement).
6. Préservation des preuves et plainte sur le fondement de la loi n° 2013-451 si une infraction est en cause.
7. Retour d'expérience écrit sous 30 jours, présenté au comité de pilotage.

## 16. Sensibilisation et formation

Aucun compte n'est ouvert sans une formation initiale courte (secret médical, règles d'accès, bris de glace, hameçonnage, conduite à tenir en cas de perte du téléphone), suivie d'un engagement signé. Rappel annuel, exercices d'hameçonnage pour les agents, formation renforcée pour les administrateurs et les développeurs. Les sanctions prévues en cas d'abus sont annoncées dès la formation, et des cas réels anonymisés sont présentés aux équipes. Le patient reçoit aussi une information simple : ce que contient sa fiche, qui peut la voir, comment voir qui l'a ouverte, et le fait que personne ne lui demandera jamais un code par téléphone.

## 17. Audits périodiques

| Audit | Fréquence proposée | Qui |
|---|---|---|
| Revue des habilitations par établissement | Trimestrielle | Responsable d'établissement et RSSI |
| Revue des bris de glace | Continue (72 heures), synthèse trimestrielle | Médecin responsable de l'information médicale |
| Revue des accès privilégiés | Mensuelle | RSSI |
| Test de restauration | Trimestriel | Exploitant, contrôlé par le RSSI |
| Test d'intrusion indépendant | Avant chaque mise en production majeure et au moins annuel | Prestataire indépendant |
| Audit de conformité à la loi n° 2013-450 | Annuel | DPO, avec un auditeur externe |
| Audit ISO/IEC 27001 | Selon le cycle de certification retenu | Organisme certificateur |
| Audit des partenaires raccordés | Avant raccordement, puis tous les 2 ans | RSSI ou prestataire |
| Audit ANSSI | Selon les textes annoncés pour 2027, à vérifier | ANSSI |

## 18. Liste de contrôle par phase

Les phases reprennent l'hypothèse H10 du contexte. Une phase ne passe à la suivante que si ses exigences bloquantes (marquées B) sont remplies.

### Étude et cadrage

- [ ] B. Responsable du traitement, RSSI et DPO désignés par écrit.
- [ ] B. Base légale du traitement confirmée par un juriste (hypothèse C1).
- [ ] B. Références « à vérifier » de la section 3 vérifiées sur les textes officiels.
- [ ] Analyse d'impact relative à la protection des données rédigée.
- [ ] Comité d'éthique saisi des règles de masquage et de la fiche d'urgence.
- [ ] Échanges ouverts avec l'ARTCI et l'ANSSI.

### Conception

- [ ] B. Modèle de menaces mis à jour sur l'architecture validée.
- [ ] B. Modèle d'autorisation et contenu de la fiche d'urgence validés par des cliniciens.
- [ ] Niveaux ASVS et MASVS fixés par composant.
- [ ] B. Choix d'un hébergement en Côte d'Ivoire, centre de l'État ou agréé, et des HSM, avec contrat d'hébergement (E10).
- [ ] B. Convention d'interconnexion avec la DISD pour le DPI.
- [ ] Projets de conventions d'interconnexion avec les sept exigences.
- [ ] Procédure de bris de glace validée par les urgentistes.

### Développement

- [ ] B. Revue de code, analyse statique, analyse des dépendances et recherche de secrets actives dans la chaîne d'intégration.
- [ ] B. Aucune donnée réelle hors production.
- [ ] Artefacts signés, SBOM produit à chaque version.
- [ ] Tests automatisés des règles d'autorisation (chaque rôle, chaque refus attendu).
- [ ] Règles de la Vigie implémentées et testées sur données synthétiques.

### Avant le pilote

- [ ] B. Déclaration ou autorisation préalable de l'ARTCI obtenue (E9).
- [ ] B. Test d'intrusion indépendant réalisé, failles critiques et élevées corrigées.
- [ ] B. Restauration de sauvegarde réussie et chronométrée.
- [ ] B. Procédure de coupure de chaque interconnexion testée.
- [ ] Agents du pilote formés et engagements signés.
- [ ] Procédure d'incident testée par un exercice.
- [ ] Information des patients du pilote préparée.

### Pilote

- [ ] Seuils de détection calibrés sur l'usage réel.
- [ ] Revue de tous les bris de glace dans le délai.
- [ ] Bilan sécurité et protection des données présenté au comité de pilotage.

### Extension régionale puis nationale

- [ ] B. Nouveau test d'intrusion indépendant avant chaque extension.
- [ ] B. Exercice de charge et de crise (catastrophe, rançongiciel) réussi.
- [ ] Audit des partenaires raccordés.
- [ ] Programme de signalement de vulnérabilités ouvert.
- [ ] Certification ISO/IEC 27001 engagée selon la décision du comité.

### Exploitation

- [ ] Audits de la section 17 tenus à leur fréquence.
- [ ] Mise à jour annuelle du modèle de menaces et de l'analyse d'impact.
- [ ] Veille réglementaire (cadre sectoriel des données de santé, textes de l'ANSSI).

## Sources

Consultées par recherche web le 30 novembre 2026. La lecture directe des pages n'a pas été possible depuis l'environnement de travail ; les informations proviennent des extraits de recherche et doivent être confirmées sur les textes officiels.

- Numéro CMU identifiant de santé unique (AIP) : https://www.aip.ci/cote-divoire-aip-le-numero-dimmatriculation-de-la-cmu-reconnu-desormais-comme-unique-identifiant-de-sante-gouvernement/
- DPI dans 258 établissements (Sikafinance) : https://www.sikafinance.com/marches/cote-divoire-sante-le-dossier-patient-informatise-interconnecte-258-hopitaux_64481
- Loi n° 2013-450 : https://cms21.anac.ci/uploads/748534/LOI_2013-450.pdf
- Loi n° 2013-450 (copie AFAPDP) : https://www.afapdp.org/wp-content/uploads/2018/05/Cote-Ivoire-LOI-SUR-LA-PROTECTION-DES-DONNEES-A-CARACTERE-PERSONNEL.pdf
- Fiche NATLEX : https://natlex.ilo.org/dyn/natlex2/r/natlex/fe/details?p3_isn=104182
- DLA Piper, Côte d'Ivoire : https://www.dlapiperdataprotection.com/?c=CI&t=law
- CIO Mag, autorisation préalable ARTCI : https://cio-mag.com/cote-divoire-artci-le-traitement-des-donnees-personnelles-desormais-soumis-a-une-autorisation-prealable
- Data Protection Africa : https://dataprotection.africa/?p=3968
- Loi n° 2013-451 : https://www.artci.ci/images/stories/pdf/lois/loi_2013_451.pdf
- Conseil de l'Europe, Octopus : https://www.coe.int/fr/web/octopus/-/cote-ivoire
- Modification de 2023 : https://loidici.biz/2023/10/22/loi-n-2023-593-du-7-juin-2023-modifiant-les-articles-17-33-58-60-62-et-66-de-la-loi-n-2013-451-du-19-juin-2013-relative-a-la-lutte-contre-la-cybercriminalite/lois-article-par-article/plus-de-textes-de-lois/46819/naty/?hl=fr-
- Transactions électroniques : https://sherloc.unodc.org/cld/uploads/res/document/civ/a/Loi_transactions_electroniques.pdf
- ANSSI, transfert des missions de l'ARTCI : https://www.aip.ci/cote-divoire-aip-lartci-transfere-ses-missions-en-matiere-de-cybersecurite-et-de-confiance-numerique-a-lanssi/
- ANSSI (Koaci) : https://www.koaci.com/article/2025/05/08/cote-divoire/technologie/cote-divoire-cybersecurite-lartci-transfere-ses-attributions-et-competences-a-lanssi-le-debut-dune-nouvelle-ere-tournee-vers-lefficacite-la-resilience-et-la-souverainete-numerique_186693.html
- CI-CERT, communiqué : https://business.abidjan.net/communique/8567-centre-national-de-veille-et-de-reponse-aux-incidents-de-securite-informatique-denomme-cote-divoire-computer-emergency-response-team-ci-cert
- CI-CERT et ANSSI (Digital Mag) : https://digitalmag.ci/ci-cert-detecter-signaler-riposter-face-aux-cyberattaques/
- Loi n° 2024-240 : https://loidici.biz/?p=67879
- Entretien du président de l'Ordre des médecins : https://www.fratmat.info/article/2644216/societe/dr-bakayoko-aboubakar-sidick-president-du-conseil-national-de-lordre-des-medecins-de-cote-divoire-lordre-porte-un-regard-positif-mais-vigilant-interview
- Sénat, projets de loi santé : https://www.aip.ci/cote-divoire-aip-le-senat-examine-trois-projets-de-loi-majeurs-pour-renforcer-le-secteur-sanitaire/
- Responsabilité médicale en droit ivoirien : https://www.village-justice.com/articles/Textes-oeuvre-responsabilite-medicale,16196.html
- Projets de loi infirmiers et sages-femmes : https://www.koaci.com/article/2024/06/12/cote-divoire/societe/cote-divoire-profession-infirmiere-sage-femme-et-de-maieuticien-ce-que-prevoit-les-nouveaux-projets-de-loi-adoptes-par-les-deputes_178625.html
- Loi VIH : https://www.hivjustice.net/country/ci/
- Évaluation du cadre légal VIH (2018) : https://academy.hivjustice.net/wp-content/uploads/2018/10/COTE-DIVOIRE-LEA-RAPPORT-FINAL.pdf
- Cadre sectoriel des données de santé (publication secondaire) : https://ci.linkedin.com/in/sibim-ehealth-06a429409
- OWASP ASVS : https://owasp.org/www-project-application-security-verification-standard/
- OWASP API Security Top 10 : https://owasp.org/API-Security/
- OWASP MASVS : https://mas.owasp.org/MASVS/
