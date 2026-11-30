# Modèle de menaces de « Carnet Vital CI »

Rédigé par Caporal (sécurité) le 30 novembre 2026, tâche T03. Version 0.1, phase de conception.

Ce document part des hypothèses du contexte (`.projet/contexte.md`), car `.equipe/architecture.md` n'existait pas au moment de la rédaction. Il devra être repris dès que l'architecture de Zana sera disponible : chaque composant nouveau ou chaque flux non prévu ici ajoute des frontières de confiance et des scénarios. Aucun test n'a été mené, aucun système n'existant encore. Le dispositif décrit réduit les risques, il ne les supprime pas.

Hypothèse A1. Composants retenus pour l'analyse : application web des structures de santé, application mobile Android des secouristes, portail patient (web et mobile), passerelle d'API, service d'identité de type Keycloak, base PostgreSQL, serveur FHIR, service de journalisation, et interconnexions avec le dossier patient informatisé (DPI) de la DISD, la CNAM, l'ONECI, le CNTS, les laboratoires et les pharmacies. Selon la charte (`.projet/charte.md`), la plateforme est une couche nationale raccordée au DPI déjà déployé dans environ 258 établissements, et le numéro CMU est l'identifiant de santé principal, le NNI une clé secondaire.

Hypothèse A2. « La Vigie » désigne dans ce document la fonction de détection de la plateforme : collecte des journaux d'accès et des journaux techniques dans un outil de corrélation (de type SIEM), règles de détection, alertes vers une cellule de surveillance humaine. Son outillage exact relève de l'architecture.

## 1. Méthode

L'analyse suit la logique STRIDE (usurpation, altération, répudiation, divulgation, déni de service, élévation de privilège) appliquée à chaque frontière de confiance, puis une liste de scénarios d'abus concrets tirés du terrain ivoirien. La gravité combine l'impact sur le patient (vie, santé, discrimination) et l'ampleur (une personne ou toute la population).

Échelle de gravité :

- Critique : peut causer un décès ou une atteinte grave à la santé, ou exposer les données d'une grande partie de la population.
- Élevée : atteinte grave aux droits d'une ou plusieurs personnes (secret médical, discrimination), ou indisponibilité prolongée d'un service de soins.
- Moyenne : atteinte limitée, détectable et réversible.

## 2. Actifs à protéger

| Actif | Pourquoi il compte | Propriété à protéger en priorité |
|---|---|---|
| Fiche d'urgence (groupe sanguin, allergies, traitements en cours, maladies chroniques, consignes « à faire / à éviter ») | Utilisée pour décider en quelques secondes | Intégrité et disponibilité |
| Dossier médical complet (consultations, comptes rendus, analyses, ordonnances, imagerie) | Secret médical | Confidentialité et intégrité |
| Données ultra sensibles (statut VIH, santé mentale, IVG, addictions, violences subies, génétique, santé sexuelle) | Risque de discrimination et de violence | Confidentialité |
| Identifiants nationaux (numéro CMU, identifiant de santé principal ; NNI, clé secondaire) et table de correspondance patient | Clé de rapprochement de toutes les données | Confidentialité et intégrité |
| Comptes et habilitations des professionnels | Porte d'entrée de tous les accès | Intégrité |
| Secrets techniques (clés de chiffrement, certificats, jetons des comptes de service CNAM, ONECI, CNTS) | Leur fuite ouvre tout le reste | Confidentialité |
| Journal d'accès | Preuve en cas de litige, base du droit du patient à savoir qui a consulté | Intégrité et non répudiation |
| Sauvegardes | Dernier recours contre le rançongiciel | Intégrité, confidentialité, disponibilité |
| Code source, chaîne de construction et de déploiement | Une porte dérobée y donne accès à tout | Intégrité |
| Terminaux mobiles des secouristes et leurs données hors ligne | Exposés au vol et à la perte | Confidentialité |
| Disponibilité du service en situation de catastrophe | Les urgences en dépendent | Disponibilité |
| Confiance du public et des professionnels | Sans elle, le système ne sera pas utilisé | Toutes |

## 3. Acteurs

| Acteur | Accès légitime attendu | Ce qu'il peut faire de mal |
|---|---|---|
| Anonyme | Pages publiques, éventuellement lecture d'un QR code d'urgence (contenu minimal) | Reconnaissance, attaque des formulaires, collecte via QR code |
| Patient | Son propre dossier, son journal d'accès, ses consentements | Saisie déclarative fausse, partage de son compte, fraude à la CMU |
| Secouriste (GSPM, SAMU, Croix-Rouge, hypothèse à valider) | Fiche d'urgence seulement, par bris de glace encadré | Consultation hors intervention, perte du téléphone |
| Infirmier ou sage-femme | Dossier des patients de son service, selon son rôle | Curiosité, consultation hors relation de soin |
| Médecin | Dossier complet des patients qu'il suit, écriture de diagnostics et prescriptions | Curiosité, vente d'informations, prescriptions de complaisance |
| Pharmacien | Ordonnances et allergies médicamenteuses du patient servi | Consultation au delà de l'ordonnance |
| Biologiste | Dépôt des résultats d'analyses, dont le groupage sanguin | Résultat erroné ou falsifié |
| Agent CNTS | Données transfusionnelles (groupage, phénotype, antécédents transfusionnels, agglutinines irrégulières) | Erreur de saisie, consultation hors mission |
| Agent administratif d'accueil | Identité, couverture CMU, tickets et paiements, sans données cliniques | Curiosité sur l'identité ou la présence d'une personne dans un service |
| Administrateur technique | Exploitation, sans accès en clair aux données cliniques | Extraction directe en base, effacement de traces |
| Auditeur (interne, ARTCI, inspection) | Lecture des journaux et des preuves de conformité | Fuite des journaux, qui révèlent eux aussi des données de santé |
| Systèmes tiers (DPI de la DISD, CNAM, ONECI, CNTS, laboratoires, pharmacies, logiciels hospitaliers, DHIS2) | Flux définis par convention | Données entrantes fausses ou malveillantes, compromission qui se propage |
| Attaquant externe (crime organisé, rançongiciel, militant, État étranger) | Aucun | Intrusion, rançon, extraction, sabotage |
| Initié malveillant (agent soudoyé, prestataire, développeur) | Ses droits normaux | Abus de droits, porte dérobée, revente |

## 4. Frontières de confiance

Chaque frontière impose : authentification de l'appelant, contrôle d'autorisation côté serveur, validation des données, chiffrement en transit et journalisation.

| N° | Frontière | Risques principaux |
|---|---|---|
| F1 | Internet et réseaux mobiles vers la passerelle d'API | Usurpation, injection, déni de service, vol de jetons |
| F2 | Terminal mobile du secouriste vers la plateforme (y compris mode hors ligne, QR code, SMS ou USSD s'ils sont retenus) | Vol du terminal, rejeu, interception sur canaux non chiffrés (SMS et USSD ne sont pas chiffrés de bout en bout) |
| F3 | Passerelle vers les services internes (identité, FHIR, logique métier) | Contournement de la passerelle, élévation de privilège |
| F4 | Services internes vers la base PostgreSQL, le serveur FHIR et le service de clés | Injection, accès direct d'un administrateur, vol de clés |
| F5 | Plateforme vers les systèmes de l'État (DPI de la DISD et ses établissements raccordés, CNAM, ONECI, CNTS) | Compte de service trop puissant, données entrantes non fiables, propagation d'une compromission |
| F6 | Plateforme vers les partenaires privés ou parapublics (laboratoires, pharmacies, cliniques, éditeurs de logiciels hospitaliers) | Fuite chez le partenaire, faux résultats, jeton partagé |
| F7 | Environnement de production vers la journalisation et les sauvegardes | Effacement ou chiffrement des traces et des sauvegardes |
| F8 | Chaîne de développement (dépôt de code, dépendances, construction, déploiement) vers la production | Code malveillant, dépendance piégée |
| F9 | Poste de travail des agents dans les établissements | Poste partagé, session laissée ouverte, logiciel espion |

## 5. Scénarios d'abus

Pour chaque scénario : gravité, parade, puis règle de détection de la Vigie. Les seuils chiffrés sont des valeurs de départ à calibrer pendant le pilote, pas des valeurs validées.

### Gravité critique

**S01. Modification malveillante ou erronée d'une allergie ou d'un traitement.** Un agent supprime l'allergie à la pénicilline d'un patient, ou ajoute une fausse contre-indication. Le patient reçoit le produit dangereux.
Parade : aucune suppression physique, seulement des versions horodatées et signées ; toute modification d'une donnée de la fiche d'urgence exige un rôle clinique habilité, un motif et indique son auteur et sa source ; une suppression d'allergie passe par une double validation (second professionnel ou médecin traitant) et le patient est notifié ; l'historique des valeurs reste visible sur la fiche (« allergie retirée le … par … »).
Détection Vigie : alerte sur toute suppression ou rétrogradation d'allergie ou d'antécédent grave ; alerte si un même compte modifie la fiche d'urgence de plus de 5 patients en une heure ; alerte si la modification vient d'un compte sans relation de soin avec le patient.

**S02. Fausse déclaration de groupe sanguin.** Un patient, un agent ou un laboratoire peu fiable inscrit un groupe sanguin faux. Un soignant transfuse sur cette base.
Parade : règle clinique H4 affichée sur l'écran : le groupe sanguin affiché n'autorise jamais seul une transfusion ; seul un groupage issu du CNTS ou d'un laboratoire agréé, avec deux déterminations tracées, est marqué « confirmé » ; une valeur déclarée par le patient est marquée « déclarative » ; les résultats de laboratoire arrivent signés par le système émetteur ; une divergence entre deux groupages bloque l'affichage du groupe et affiche « groupe discordant, groupage obligatoire ».
Détection Vigie : alerte immédiate sur toute discordance de groupe ABO ou Rhésus pour un même patient ; alerte sur un changement de groupe sans nouveau résultat de laboratoire signé ; rapport hebdomadaire des laboratoires dont les résultats sont souvent corrigés.

**S03. Rançongiciel.** Un poste d'un hôpital est infecté, l'attaquant remonte jusqu'aux serveurs, chiffre la base et les sauvegardes en ligne, et menace de publier les données.
Parade : cloisonnement réseau (les postes des établissements n'ont aucune route vers les serveurs de données, seulement vers la passerelle) ; comptes d'administration séparés, avec authentification forte et poste d'administration dédié ; sauvegardes chiffrées dont une copie hors ligne ou immuable, hors de portée des comptes de production ; restauration testée ; fiche d'urgence consultable en mode dégradé depuis un site de secours ; données chiffrées au repos et par champ, pour limiter la valeur d'une exfiltration.
Détection Vigie : alerte sur un pic d'écritures ou de suppressions en base ou sur les fichiers ; alerte sur toute tentative de suppression ou de modification des sauvegardes ; alerte sur une connexion d'administration hors poste dédié ou hors plage prévue ; corrélation avec les indicateurs de compromission diffusés par le CI-CERT.

**S04. Extraction massive.** Un compte volé, un administrateur ou une faille d'API (accès objet par objet sans contrôle, OWASP API1) permet d'aspirer des milliers de dossiers.
Parade : contrôle d'autorisation au niveau de chaque objet côté serveur ; pas de recherche libre par nom, seulement par identifiant exact (NNI, CMU, QR) avec contexte de soin ; plafonds de consultation par compte et par heure ; aucun export de masse dans l'interface ; les administrateurs techniques n'accèdent pas aux données en clair (chiffrement par champ, clés hors de leur portée) ; requêtes directes en base journalisées et soumises à double approbation.
Détection Vigie : alerte si un compte consulte plus de 30 dossiers distincts en une heure (seuil à calibrer par rôle et par service) ; alerte sur des identifiants consultés en séquence ; alerte sur un volume sortant anormal à la passerelle ou en base ; alerte sur toute requête SQL de lecture large hors outil d'exploitation approuvé.

**S05. Usurpation d'identité d'un professionnel.** Une personne se fait passer pour un médecin, avec un faux diplôme, le numéro d'ordre d'un vrai médecin ou les identifiants volés d'un collègue.
Parade : ouverture de compte seulement après vérification auprès de l'ordre professionnel concerné et de l'employeur (établissement) ; authentification forte obligatoire (carte professionnelle, clé de sécurité ou application d'authentification ; OTP par SMS seulement en solution de repli) ; liaison du compte à un établissement et à des postes ou terminaux enregistrés ; synchronisation régulière avec les listes des ordres pour suspendre les radiés.
Détection Vigie : alerte sur une connexion depuis un nouveau terminal ou un nouveau pays ; alerte sur deux sessions simultanées du même compte depuis des lieux distants ; alerte sur des échecs d'authentification forte répétés ; alerte si un compte est actif alors que l'ordre l'a signalé suspendu ou radié.

**S06. Attaque de la chaîne d'approvisionnement logicielle.** Une bibliothèque open source piégée, un compte de développeur compromis ou un serveur de construction infecté introduit une porte dérobée.
Parade : dépendances figées et vérifiées (empreintes), analyse de composition logicielle et inventaire des composants (SBOM) ; revue de code par deux personnes pour toute modification ; signatures des artefacts et vérification au déploiement ; serveur de construction isolé ; secrets jamais dans le dépôt ; accès des développeurs à la production interdit ; images de base issues de sources maîtrisées.
Détection Vigie : alerte si un artefact déployé n'a pas de signature valide ; alerte sur un nouvel appel réseau sortant de la production vers une destination inconnue ; alerte sur une modification de la chaîne de construction hors procédure ; veille sur les avis de vulnérabilité des composants inventoriés.

**S07. Déni de service pendant une catastrophe.** Pendant un accident collectif ou une inondation, la plateforme est saturée par la charge légitime ou par une attaque. Les secouristes ne peuvent plus lire les fiches.
Parade : fiche d'urgence minimale disponible hors ligne sur le terminal (liste restreinte, chiffrée, à durée limitée, voir S08) et via un QR code porté par le patient s'il est retenu ; priorité de trafic pour les rôles d'urgence ; protection contre le déni de service en amont ; limitation de débit par client ; capacité dimensionnée et exercice de charge avant le pilote ; site de secours ; procédure papier connue des équipes.
Détection Vigie : alerte sur une hausse du temps de réponse de la fiche d'urgence au delà de 3 secondes (objectif à confirmer) ; alerte sur un taux d'erreurs anormal ; tableau de bord de crise activable ; distinction entre pic légitime (corrélé à un événement déclaré) et attaque (sources concentrées, requêtes sans session valide).

**S08. Vol ou perte du téléphone d'un secouriste.** Le terminal est volé avec des fiches d'urgence en cache, ou une session ouverte.
Parade : terminal géré par une solution de gestion de flotte (verrouillage, effacement à distance) ; application avec code ou biométrie à chaque ouverture ; données hors ligne chiffrées avec une clé protégée par le magasin de clés matériel du téléphone ; contenu hors ligne limité au strict nécessaire et effacé après un délai court ; jetons à courte durée et révocables ; aucun export ni capture d'écran dans l'application ; procédure de déclaration de perte joignable jour et nuit.
Détection Vigie : alerte sur un terminal qui ne s'est pas synchronisé depuis plus de 72 heures ; alerte sur des tentatives de déverrouillage échouées remontées par la gestion de flotte ; alerte sur l'usage d'un jeton révoqué ; alerte sur un terminal rooté ou modifié.

### Gravité élevée

**S09. Curiosité d'un agent sur le dossier d'une célébrité, d'un responsable politique ou d'un proche.** Un infirmier consulte le dossier d'un artiste hospitalisé, de son ex-conjoint ou d'un voisin.
Parade : accès au dossier complet seulement dans un contexte de soin (patient admis dans le service, rendez-vous, ordonnance à servir, demande d'avis) ; en dehors, accès par bris de glace motivé ; patient informé de chaque consultation via son journal d'accès ; option « dossier protégé » pour les personnes exposées, avec alerte systématique ; sanctions annoncées et appliquées.
Détection Vigie : alerte sur toute consultation d'un dossier marqué « protégé » ; alerte sur une consultation sans relation de soin enregistrée ; alerte si le nom de famille ou l'adresse du patient correspond à ceux de l'agent (rapprochement à étudier avec le DPO pour rester proportionné) ; pic de consultations d'un même dossier par des comptes de services différents.

**S10. Abus du bris de glace.** Un secouriste ou un urgentiste utilise le bris de glace pour lire des dossiers sans urgence réelle.
Parade : bris de glace limité à la fiche d'urgence pour les secouristes, et au dossier complet seulement pour les urgentistes habilités ; motif obligatoire choisi dans une liste plus texte libre ; durée limitée (par exemple 4 heures pour l'urgentiste, 1 heure pour le secouriste, à valider avec les médecins) ; lien avec une intervention (numéro d'intervention du GSPM ou du SAMU) quand il existe ; revue a posteriori de chaque bris de glace par un médecin référent sous 72 heures ; patient notifié.
Détection Vigie : chaque bris de glace crée un dossier de revue ; alerte si un compte dépasse 3 bris de glace par garde sans intervention associée ; alerte sur un bris de glace hors service de garde ; alerte sur un bris de glace portant sur un dossier protégé ou sur un proche (voir S09) ; suivi des revues non faites dans le délai.

**S11. Discrimination liée au VIH ou à d'autres données ultra sensibles.** Un employeur, un collègue ou un membre de la famille apprend le statut sérologique d'une personne à travers la plateforme, directement ou par déduction (antirétroviraux visibles dans la liste des médicaments).
Parade : catégories ultra sensibles masquées par défaut, y compris les médicaments et analyses qui les révèlent ; démasquage seulement par le professionnel qui en a besoin, avec motif, journalisé ; fiche d'urgence n'indiquant que ce qui change la conduite à tenir (par exemple « traitement en cours, interactions possibles, voir avec le médecin ») selon une règle à valider avec les cliniciens et le comité d'éthique ; chiffrement par champ avec clé distincte ; aucune donnée ultra sensible transmise à la CNAM, aux pharmacies ou aux partenaires sans base légale précise.
Détection Vigie : alerte sur tout démasquage par un rôle non clinique ou hors contexte de soin ; rapport mensuel des démasquages par compte ; alerte sur un démasquage suivi d'une consultation de l'identité complète du patient.

**S12. Revente de données à des assureurs, employeurs, banques ou partis.** Un agent soudoyé, un prestataire ou un partenaire vend des listes (malades chroniques, femmes enceintes, personnes séropositives).
Parade : mêmes mesures que S04 contre l'extraction ; interdiction contractuelle et légale de toute réutilisation, avec clauses d'audit chez les partenaires ; statistiques publiques seulement à partir de données agrégées et anonymisées, après validation du comité d'éthique ; marquage des jeux de données partagés pour remonter à la source d'une fuite ; plainte systématique sur le fondement de la loi n° 2013-451.
Détection Vigie : mêmes règles que S04 ; alerte sur des requêtes par critères médicaux (tous les patients avec tel diagnostic) hors outil statistique autorisé ; veille sur les fuites publiées (forums, réseaux sociaux) avec le CI-CERT ou l'ANSSI.

**S13. Fuite via les partenaires.** Une pharmacie, une clinique ou un laboratoire partenaire est piraté, ou partage ses identifiants entre employés, ou garde des copies.
Parade : chaque partenaire a ses propres comptes nominatifs pour ses agents et un compte de service distinct par système, avec privilège minimal ; le partenaire ne reçoit que ce qui sert sa mission (la pharmacie voit l'ordonnance et les allergies médicamenteuses, pas le dossier) ; convention de sécurité, audit avant raccordement, droit d'audit ; jetons à courte durée liés à un certificat client ; possibilité de couper un partenaire seul.
Détection Vigie : alerte si un compte de service partenaire appelle des ressources hors de son périmètre ; alerte sur un volume d'appels inhabituel pour ce partenaire ; alerte sur une utilisation du même compte nominatif depuis plusieurs postes en même temps.

**S14. Compromission d'un système de l'État interconnecté (DPI de la DISD ou l'un de ses établissements, CNAM, ONECI, CNTS).** Un attaquant qui a pris pied dans un système source envoie des données fausses ou tente de remonter vers la plateforme, ou l'inverse.
Parade : exigences d'interconnexion de la section 6 (compte de service à privilège minimal, lecture seule par défaut, aucune donnée d'identification du système source en clair, données entrantes non fiables, cloisonnement, journal non modifiable, coupure possible) ; zone d'échange dédiée ; schémas stricts à l'entrée.
Détection Vigie : alerte sur toute donnée entrante rejetée par la validation au delà d'un seuil ; alerte sur un changement brutal du volume ou du format d'un flux ; alerte sur une tentative d'écriture depuis un flux prévu en lecture seule.

**S15. Fraude à l'identité du patient (usurpation de CMU ou de NNI).** Une personne utilise la carte CMU d'un autre pour se faire soigner. Son groupe sanguin, ses allergies et ses diagnostics se mélangent au dossier du vrai titulaire.
Parade : vérification d'identité à l'accueil (photo de la CNI ou de la carte CMU, vérification ONECI selon la convention) ; signalement « identité douteuse » qui isole les nouvelles données en attente ; procédure de séparation de dossiers fusionnés à tort, conduite par une cellule d'identito vigilance ; patient alerté des nouveaux épisodes de soins.
Détection Vigie : alerte sur des soins simultanés pour un même identifiant dans des villes éloignées ; alerte sur des données démographiques incohérentes (âge, sexe) avec les données ONECI ; alerte sur des changements de groupe sanguin (voir S02).

**S16. Prise de contrôle du compte d'un patient sur le portail.** Hameçonnage, échange de carte SIM, mot de passe faible ; l'attaquant lit le dossier, change les consentements ou les coordonnées.
Parade : authentification forte du patient adaptée au terrain (OTP plus facteur lié au terminal, vérification renforcée pour les changements de numéro de téléphone) ; changement de numéro soumis à délai et notification sur l'ancien canal ; les données ultra sensibles restent masquées aussi sur le portail tant que le patient ne les a pas démasquées lui-même ; message clair : FOR LIFE et le ministère ne demandent jamais un code par téléphone.
Détection Vigie : alerte sur un changement de numéro suivi d'un accès dans l'heure ; alerte sur des tentatives de connexion en masse (bourrage d'identifiants) ; alerte sur la révocation de tous les consentements d'un coup.

**S17. Accès d'un administrateur technique aux données ou effacement de ses traces.** Un administrateur lit la base, modifie une donnée ou supprime les lignes du journal qui le concernent.
Parade : séparation des rôles (exploitation, sécurité, journalisation) ; journal écrit vers un stockage en ajout seul, chaîné par empreintes et copié hors de portée des administrateurs de production ; accès privilégiés via un bastion qui enregistre les sessions ; accès d'urgence aux données soumis à double approbation ; clés gérées dans un HSM dont l'administration est séparée.
Détection Vigie : alerte sur toute rupture de la chaîne d'empreintes du journal ; alerte sur une interruption de l'envoi des journaux d'un composant ; alerte sur une connexion privilégiée hors bastion ; revue mensuelle des sessions privilégiées.

### Gravité moyenne

**S18. Agent d'accueil qui consulte des informations cliniques.** L'agent de l'accueil cherche à savoir pourquoi une personne vient, ou dans quel service elle est.
Parade : le rôle accueil ne voit que l'identité, la couverture CMU, les tickets et paiements ; le libellé des actes est générique (« consultation », « analyse ») quand il révélerait une donnée ultra sensible (par exemple consultation dans un centre de prise en charge du VIH).
Détection Vigie : alerte sur toute tentative d'appel d'une ressource clinique par un compte du rôle accueil (refusée et journalisée) ; alerte sur un volume de recherches d'identité anormal.

**S19. Session laissée ouverte sur un poste partagé.** Un médecin quitte le poste du service sans se déconnecter, un tiers consulte des dossiers sous son nom.
Parade : sessions courtes (verrouillage après 5 minutes d'inactivité, durée maximale de 8 à 12 heures, à valider) ; reconnexion rapide par carte ou clé ; fermeture automatique à l'arrachement de la carte si cette solution est retenue.
Détection Vigie : alerte sur une activité d'un compte alors que son titulaire est connecté ailleurs ; signalement par le patient via son journal d'accès.

**S20. Injection ou contenu malveillant dans un document déposé.** Un compte rendu PDF ou une image déposés contiennent un code malveillant, ou un champ texte contient un script.
Parade : validation et encodage de toutes les entrées ; politique de sécurité de contenu stricte dans les applications web ; analyse antivirale et conversion des documents déposés ; stockage des fichiers hors de la racine web, servis avec des en-têtes qui empêchent leur exécution.
Détection Vigie : alerte sur les rejets de validation répétés d'un même compte ou d'une même source ; alerte sur les détections de l'antivirus.

**S21. Collecte via le QR code d'urgence.** Si un QR code est retenu, un passant ou un commerçant le scanne et obtient des informations médicales.
Parade : le QR code ne contient aucune donnée médicale en clair ; il porte un identifiant opaque qui ne donne accès à la fiche que depuis une application authentifiée d'un professionnel ; une version imprimée lisible sans réseau, si elle est voulue, se limite aux informations que le patient choisit d'y mettre.
Détection Vigie : alerte sur des résolutions de QR codes en série depuis un même compte ou sans authentification.

**S22. Répudiation.** Un professionnel conteste avoir saisi une prescription ou consulté un dossier.
Parade : authentification forte et nominative, horodatage fiable, journal infalsifiable, signature des actes cliniques importants (prescription, compte rendu).
Détection Vigie : pas de règle d'alerte ; la Vigie fournit l'extraction probante sur demande de l'auditeur ou du juge.

## 6. Exigences pour chaque interconnexion avec un système de l'État

Ces exigences s'appliquent au DPI de la DISD, à la CNAM, à l'ONECI, au CNTS, au DHIS2 national et à tout autre système public. Elles sont reprises dans `dispositif.md` et doivent figurer dans chaque convention d'interconnexion.

1. Compte de service dédié à ce seul flux, à privilège minimal, distinct par environnement (test, production).
2. Lecture seule par défaut. Une écriture dans le système source ou dans la plateforme n'est ouverte que si un cas d'usage écrit la justifie, et sur un périmètre fermé.
3. Aucune donnée d'identification du système source en clair : secrets dans un coffre ou un HSM, jamais dans le code, les fichiers de configuration ou les journaux ; authentification mutuelle par certificats ; rotation planifiée.
4. Toute donnée entrante est non fiable : validation de schéma stricte, contrôle de cohérence, rejet et mise en quarantaine des données invalides, aucune exécution de contenu reçu, marquage de la source et de la date.
5. Cloisonnement réseau : zone d'échange dédiée, liste blanche d'adresses et de ports dans les deux sens, aucun accès d'un système source aux bases internes.
6. Journal d'accès horodaté de chaque échange, écrit hors de portée de l'application qui fait l'échange, et que cette application ne peut ni modifier ni effacer.
7. Moyen de coupure immédiate du lien, côté plateforme et côté système source, sans arrêter le système source ni la plateforme ; procédure écrite, testée au moins une fois par an.

## 7. Points ouverts

- Reprendre l'analyse à la lecture de `.equipe/architecture.md` (composants, flux réels, choix de QR code, SMS ou USSD).
- Faire valider par des cliniciens (urgentistes, CNTS) ce qu'affiche la fiche d'urgence quand une donnée ultra sensible change la conduite à tenir.
- Faire valider par le DPO et le comité d'éthique la règle de détection des consultations de proches (S09), qui traite elle-même des données personnelles des agents.
- Calibrer tous les seuils pendant le pilote.
