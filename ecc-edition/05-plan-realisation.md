# Plan de réalisation : produit minimum de « Carnet Vital CI »

Plan établi selon la méthode de l'agent « planner » d'ECC (Everything Claude Code, v2.2.3), le 30 novembre 2026. Il couvre la phase 2 du planning (`.projet/planning.md`, M8 à M17) et les éléments de la phase 1 sans lesquels elle ne peut pas démarrer. Il s'appuie sur la charte (`.projet/charte.md`), l'architecture (`.equipe/architecture.md`) et le dispositif de sécurité (`.equipe/securite/dispositif.md`).

Aucun code n'existe et aucun dépôt n'est créé. Là où la méthode ECC demande un chemin de fichier, le plan indique le composant de l'architecture concerné (service, base, application). Les durées et seuils marqués « Hypothèse » viennent des documents sources ou sont des propositions à valider.

## Vue d'ensemble

Le produit minimum doit permettre, dans le périmètre du pilote, qu'un secouriste ou un urgentiste authentifié lise en quelques secondes une fiche d'urgence sourcée et datée, y compris sans réseau, et que chaque accès soit tracé et contrôlé. Le plan garde l'enveloppe du planning (16 sprints de deux semaines de M8 à M15, puis 2 mois de marge), mais change l'ordre de construction : le chemin d'urgence complet (audit, identité, fiche, bris de glace) est livré d'un bloc en premier, l'application mobile et le mode QR démarrent en parallèle dès le troisième sprint au lieu du dixième, et les fonctions de dossier qui ne servent pas la fiche d'urgence sont reportées.

## Exigences

Exigences de la charte que le produit minimum doit satisfaire avant le Go pilote (J3) :

- E1 : patient identifié par le numéro CMU ; le NNI reste une clé secondaire (souhait S1).
- E2, E14 : accès réservé aux professionnels authentifiés selon leur profil ; aucun profil non médical ne voit de contenu médical nominatif.
- E3, O1 : fiche affichée en 10 s au plus pour 95 % des consultations en 3G (cible charte) ; l'architecture vise moins de 3 s après saisie de l'identifiant.
- E4, E5, A4 : rubriques « à faire / à éviter » validées par un médecin ; chaque donnée porte sa source et sa date ; donnée non validée marquée « déclarative ».
- E6, H4 : le groupe sanguin porte en permanence la mention « ne dispense pas du groupage de contrôle ».
- E7, O7 : bris de glace motivé, journalisé, revu a posteriori dans 100 % des cas.
- E8 : tout accès et toute modification consultables par le patient.
- E9 : autorisation ARTCI obtenue avant tout traitement de donnée réelle.
- E10 : production hébergée en Côte d'Ivoire.
- E11 : échanges en FHIR R4, CIM-10, ATC, LOINC.
- E12, O2 : lecture de la fiche minimale sans réseau (QR signé), 90 % des tests terrain réussis.
- O3, O4 : modèle de données capable de porter un groupe sanguin validé (CNTS ou laboratoire) et des rubriques allergies et traitements renseignées, « aucune connue » distinct de « non renseigné ».

Hors produit minimum (reportés, voir la section des écarts) : USSD et SMS (S3), alertes d'interaction automatiques (S4), commande de poches (S5), réutilisation de la feuille de soins (S6), langues nationales (S7), portail patient complet, historique complet des soins, DHIS2.

## Changements d'architecture

Le produit minimum met en service un sous-ensemble de l'architecture cible, sans en changer les principes.

- Service audit et base PostgreSQL audit : journal en ajout seul, chaîné par empreintes, en service dès le premier accès à une donnée (même synthétique).
- Service identité et base PostgreSQL identité : index patient maître (OpenCR ou SantéMPI selon le banc d'essai de phase 1), clé CMU, NNI secondaire, clé technique interne, identités provisoires, table de pseudonymes.
- Service fiche d'urgence et base PostgreSQL urgence : projection précalculée, contrôle d'accès, bris de glace, génération et clés des QR.
- Service dossier partagé (HAPI FHIR R4 sur PostgreSQL clinique) limité aux ressources qui alimentent la fiche : AllergyIntolerance, Condition, MedicationStatement, Observation (groupe sanguin), Provenance, Consent, Composition.
- Service interconnexions : médiateurs CNTS, CNAM et DPI (DISD) ; ONECI et laboratoires sur connecteurs simulés, branchés seulement si les accès sont ouverts à temps.
- Plateforme modulaire réduite : référentiels des structures et des professionnels, consentement minimal, administration des habilitations, écran de revue des bris de glace, relevé des accès pour le patient.
- Application web (React) pour la régulation, les structures pilotes sans DPI, l'agent CNTS et les contrôleurs.
- Application mobile secouristes (Flutter, Android) avec cache chiffré, journal local et lecture de QR.
- Socle : Keycloak avec second facteur, passerelle APISIX, bus Kafka (ou broker plus léger au pilote, option prévue par l'architecture), coffre de secrets logiciel à la place des HSM, supervision, premières règles de la Vigie (Wazuh, OpenSearch).
- Pour le pilote, Kubernetes ou machines virtuelles selon la compétence de l'exploitant (repli prévu par l'architecture) ; Ceph ou Garage pour les documents si nécessaire.

## Ordre de construction des modules

| Rang | Module | Début | Pourquoi à ce rang |
|---|---|---|---|
| 0 | Socle et authentification des professionnels | S0 à S1 | Aucun accès aux données sans compte nominatif et second facteur (E2) ; prérequis de tout le reste |
| 1 | Audit | S1 | La définition de « terminé » exige que tout accès laisse une trace ; le service urgence écrit l'audit avant d'envoyer la fiche (architecture, étape 6). Construire l'audit après la fiche obligerait à reprendre la fiche |
| 2 | Identité patient | S2 | La fiche est indexée par pseudonyme : sans résolution CMU, NNI ou identité provisoire, rien ne peut être lu. Risque clinique le plus grave (fiche attachée à la mauvaise personne) |
| 3 | Fiche d'urgence | S3 | Cœur du produit ; lecture d'une projection précalculée à partir de données synthétiques sourcées |
| 4 | Bris de glace | S3 à S4, avec la fiche | Le secouriste n'accède à la fiche que par bris de glace (dispositif, section 5) : la fiche sans bris de glace n'est démontrable pour aucun utilisateur principal |
| 5 | Application web | S2 à S11, en continu | Premier client des API ; sert à démontrer chaque incrément au product owner, puis porte la saisie, la validation, la revue des bris de glace et le relevé des accès |
| 6 | Application mobile | S3 à S11, piste parallèle | Utilisateur principal du pilote (GSPM, SAMU) ; le risque terminal d'entrée de gamme et réseau 3G doit être mesuré tôt |
| 7 | Interconnexion CNTS | S5 (simulée), S8 ou S10 (réelle) | Le groupe sanguin validé est un objectif mesuré (O3) ; le contrat d'échange simulé fixe le modèle avant le branchement réel |
| 8 | Mode QR | S5 à S7 | Dépend de la projection de la fiche, de l'audit local et de l'application mobile ; cryptographie à faire revoir avant l'audit externe |

## Étapes de réalisation

Chaque étape indique l'action, la raison, les dépendances, le risque et le critère de vérification. Les numéros de sprint sont ceux du planning (S0 à S15).

### Phase A : préalables à prendre dans la phase 1 (M1 à M7, avant J1)

Ces éléments conditionnent le démarrage de la phase 2. Ceux marqués « nouveau » ne figurent pas au planning.

1. **Contrat ministère et FOR LIFE** (T1.2)
   - Action : signer le contrat ou la convention de réalisation.
   - Pourquoi : sans contrat, la phase 2 ne démarre pas (planning, sortie de phase 1).
   - Dépendances : J0.
   - Risque : Élevé (chemin critique, mode de passation non tranché, hypothèse P3).
   - Vérification : contrat signé, versé au dossier J1.

2. **Contenu de la fiche d'urgence et règles d'affichage validés** (T1.4, T1.5)
   - Action : figer les onze rubriques de la charte (section 9), la règle d'affichage du groupe sanguin avec le CNTS, la règle d'affichage des données ultra sensibles avec le comité d'éthique, la distinction « aucune connue » et « non renseigné ».
   - Pourquoi : la projection précalculée en dépend ; un changement tardif impose de recalculer toutes les fiches.
   - Dépendances : T1.3.
   - Risque : Moyen.
   - Vérification : procès-verbal du comité clinique ; avis écrit du CNTS sur la mention du groupe ; avis du comité d'éthique sur le masquage.

3. **Procédure de bris de glace validée par les urgentistes** (nouveau dans le planning, exigé par le dispositif, section 18)
   - Action : valider motifs, durées (1 h secouriste, 4 h urgentiste, hypothèses), délai de revue de 72 h, saisie hors ligne du motif, notification au patient.
   - Pourquoi : le bris de glace est construit dès S3 ; ses paramètres doivent être connus.
   - Dépendances : T1.4.
   - Risque : Moyen.
   - Vérification : procédure signée par le médecin responsable de l'information médicale et un représentant du SAMU et du GSPM.

4. **Architecture, modèle de menaces et AIPD** (T1.6, T1.7)
   - Action : valider l'architecture ; mettre à jour le modèle de menaces sur cette architecture (exigence bloquante B de la conception) ; terminer l'AIPD.
   - Pourquoi : J1 ; l'AIPD conditionne le dépôt ARTCI.
   - Dépendances : T1.3, T1.4.
   - Risque : Moyen.
   - Vérification : PV du comité technique ; modèle de menaces daté postérieur à l'architecture validée ; AIPD signée.

5. **Guide d'implémentation FHIR minimal et URI nationales des identifiants** (nouveau)
   - Action : avec la DISD, enregistrer les URI des systèmes d'identifiants (CMU, NNI, provisoire) et rédiger les profils minimaux dérivés de l'IPS pour les ressources de la fiche.
   - Pourquoi : S2 construit le modèle patient FHIR ; sans URI ni profils, il faudra migrer les données plus tard et le DPI ne pourra pas consommer la fiche.
   - Dépendances : T1.6, premier contact DISD.
   - Risque : Moyen (dépend de la disponibilité de la DISD).
   - Vérification : profils publiés en version 0.x, URI validées par écrit par la DISD.

6. **Contrats d'échange provisoires CNTS, CNAM, DPI** (nouveau, en complément de T1.11 et T1.13)
   - Action : obtenir des partenaires un format d'échange, même provisoire, et des jeux d'exemples anonymisés ou synthétiques ; ouvrir la négociation de la convention avec la DISD pour le DPI.
   - Pourquoi : les connecteurs simulés (hypothèse P2) ne valent que s'ils imitent un format réaliste ; la convention DISD est une exigence bloquante de la conception (dispositif, section 18) et le planning ne la prévoit pas.
   - Dépendances : T1.1.
   - Risque : Élevé (aucune API partenaire n'a pu être consultée).
   - Vérification : un document d'interface par partenaire, signé par son référent technique ; convention DISD en cours de signature à J1.

7. **Banc d'essai de l'index patient maître et choix de l'appareil de référence** (nouveau)
   - Action : comparer OpenCR et SantéMPI sur un volume synthétique proche de celui de la CNAM ; choisir trois modèles Android d'entrée de gamme avec le GSPM.
   - Pourquoi : l'identité est construite en S2 ; le planning laisse le choix de l'appareil à S0, trop tard pour commander les terminaux.
   - Dépendances : T1.6.
   - Risque : Moyen.
   - Vérification : rapport de banc ; terminaux commandés avant M8.

8. **Décisions de périmètre** (nouveau)
   - Action : faire acter par le comité de pilotage le report d'USSD et SMS en phase 4, le statut non bloquant de l'ONECI pour le pilote, et la liste des fonctions reportées (section des écarts).
   - Pourquoi : le planning laisse la décision USSD en S9 et rend l'ONECI bloquante pour J3.
   - Dépendances : T1.9.
   - Risque : Faible.
   - Vérification : décision consignée au compte rendu du comité de pilotage, backlog aligné.

9. **Gouvernance sécurité et identitovigilance** (T1.19 complété)
   - Action : désigner par écrit le responsable du traitement, le RSSI et le DPO (exigence B) ; créer la cellule d'identitovigilance du pilote.
   - Pourquoi : la revue des bris de glace et la validation des fusions d'identité doivent avoir un titulaire dès les tests.
   - Dépendances : T1.1.
   - Risque : Moyen.
   - Vérification : actes de désignation ; cellule nommée avec ses procédures.

10. **Dépôt ARTCI** (T1.16) : inchangé ; le dossier décrit les traitements du produit minimum et non l'interconnexion NNI si celle-ci est reportée. Vérification : accusé de dépôt sur Certinum.

### Phase B : socle (S0 et S1, M8)

11. **Environnements et chaîne d'intégration** (S0 ; socle)
    - Action : environnements de développement, test et préproduction ; intégration continue avec analyse statique, analyse des dépendances, recherche de secrets, SBOM, signature des artefacts ; coffre de secrets ; jeux de données synthétiques couvrant les cas difficiles (homonymes, inconnus, allergies graves, anticoagulants, drépanocytose, VIH masqué).
    - Pourquoi : exigences B du développement ; aucune donnée réelle hors production.
    - Dépendances : J1, étape 7.
    - Risque : Faible.
    - Vérification : une modification factice contenant un secret ou une dépendance vulnérable est refusée par la chaîne ; jeu synthétique versionné.

12. **Authentification et rôles des professionnels** (S1 ; Keycloak, passerelle)
    - Action : comptes nominatifs, second facteur, jetons courts, rôles du dispositif (section 5), verrouillage de session, désactivation des comptes inactifs.
    - Pourquoi : E2 ; prérequis de tout accès.
    - Dépendances : étape 11.
    - Risque : Moyen.
    - Vérification : tests automatisés par rôle, y compris chaque refus attendu ; aucun compte générique possible.

13. **Service audit** (S1 ; service audit, base audit)
    - Action : journal en ajout seul, chaînage par empreintes, scellement périodique hors plateforme, compte applicatif sans droit de modification ni d'effacement, schéma de l'entrée (qui, quoi, quand, d'où, pourquoi, résultat), API de lecture filtrée par patient et par contrôleur.
    - Pourquoi : premier module métier ; le service urgence attend son accusé d'écriture avant de répondre.
    - Dépendances : étape 12.
    - Risque : Élevé (une faille ici invalide O7 et E8).
    - Vérification : une modification directe en base est détectée par la vérification de chaîne ; le compte de production ne peut pas supprimer une ligne ; écriture sous 30 ms au 95e centile (architecture).

### Phase C : chemin d'urgence en ligne (S2 à S4, M9 et M10)

Fin de phase démontrable : un urgentiste sur l'application web lit une fiche synthétique en bris de glace, l'accès apparaît dans le journal et sur l'écran de revue.

14. **Identité patient** (S2 ; service identité, base identité)
    - Action : index patient maître retenu, clé CMU, NNI secondaire, clé technique interne, pseudonyme clinique, identités provisoires (« inconnu »), recherche sur connecteur CNAM simulé, cas « non trouvé » et homonymes, fusion manuelle validée par un agent habilité et réversible.
    - Pourquoi : rang 2 ; risque clinique majeur.
    - Dépendances : étapes 5, 7, 13.
    - Risque : Élevé.
    - Vérification : aucune liaison automatique sans identifiant officiel commun ; un homonyme renvoie un choix avec date de naissance et photo, jamais une fiche « probable » ; une fusion puis une défusion restituent l'état initial ; base clinique sans nom ni CMU (contrôle de schéma).

15. **Application web, premier écran** (S2 ; application web)
    - Action : connexion, recherche par CMU ou NNI, affichage du résultat d'identité.
    - Pourquoi : rendre chaque incrément démontrable au product owner.
    - Dépendances : étapes 12, 14.
    - Risque : Faible.
    - Vérification : démonstration acceptée en revue de sprint ; WCAG 2.1 AA sur l'écran.

16. **Fiche d'urgence en lecture** (S3 ; service fiche d'urgence, dossier partagé)
    - Action : projection précalculée à partir des ressources FHIR synthétiques, recalcul à chaque événement, source et date par rubrique, statut « validé » ou « déclaratif », mention fixe sur le groupe sanguin, masquage des données ultra sensibles, réponse compressée de moins de 10 Ko.
    - Pourquoi : rang 3.
    - Dépendances : étapes 2, 13, 14.
    - Risque : Moyen.
    - Vérification : chaque rubrique affichée porte source et date ; « aucune allergie connue » et « non renseigné » s'affichent différemment ; moins de 300 ms serveur au 95e centile ; une donnée VIH synthétique n'apparaît pas.

17. **Bris de glace** (S3 et S4 ; service fiche d'urgence, plateforme modulaire)
    - Action : motif obligatoire dans une liste plus texte libre, numéro d'intervention, réauthentification forte, durée et périmètre par rôle, fiche de revue transmise au médecin responsable, écran de revue avec clôture sous 72 h (justifié, à expliquer, abusif), suspension du droit en cas d'abus.
    - Pourquoi : rang 4 ; voie d'accès du secouriste.
    - Dépendances : étapes 3, 13, 16.
    - Risque : Élevé.
    - Vérification : 100 % des bris de glace de test produisent une entrée d'audit et une fiche de revue ; l'accès expire à la durée prévue ; un secouriste ne peut pas obtenir le dossier complet ; un bris de glace sans motif est refusé.

18. **Saisie et validation professionnelle, consentement minimal, relevé des accès** (S4 ; plateforme modulaire, application web)
    - Action : saisie et validation par un médecin des allergies, pathologies, traitements en cours et consignes « à faire / à éviter » (CIM-10, ATC), historique des versions ; consentement réduit à ce que la base légale ne couvre pas ; relevé des accès imprimable pour le patient au guichet ou par le DPO.
    - Pourquoi : A4 et E5 exigent une validation médicale ; E8 exige que le patient voie les accès, même sans portail.
    - Dépendances : étapes 13, 16.
    - Risque : Moyen.
    - Vérification : une fiche non validée s'affiche « déclarative » ; une correction conserve l'ancienne valeur ; le relevé ne contient aucun contenu médical, seulement qui, quand, fonction, établissement, motif.

### Phase D : terrain et mode dégradé (S3 à S7, piste mobile en parallèle)

Fin de phase démontrable : sur un terminal de référence en mode avion, un secouriste lit un QR signé et l'accès remonte au retour du réseau.

19. **Application mobile en ligne** (S3 à S4 ; application mobile)
    - Action : connexion de garde, déverrouillage biométrique ou par code, saisie ou scan de l'identifiant, bris de glace mobile, écran unique d'alertes, mode « inconnu », gestion de flotte (blocage des terminaux rootés), aucune capture d'écran ni presse-papiers.
    - Pourquoi : rang 6 ; mesurer tôt le démarrage à froid sur terminal modeste (seuil 3 s, hypothèse) pour déclencher, si besoin, le repli Kotlin prévu.
    - Dépendances : étapes 7, 12, 16, 17.
    - Risque : Élevé.
    - Vérification : démarrage à froid sous 3 s sur les trois terminaux ; moins de 15 s de l'ouverture à la fiche lue, saisie comprise ; contrôles MASVS L2 de la liste interne passés.

20. **Journal local et motif hors ligne** (S4 et S5 ; application mobile, service audit)
    - Action : journal local chiffré (Android Keystore), saisie du motif sans réseau, remontée au retour du réseau, perte de la clé de lecture des QR après 72 h sans remontée (hypothèse).
    - Pourquoi : O7 doit valoir aussi hors ligne.
    - Dépendances : étapes 13, 19.
    - Risque : Moyen.
    - Vérification : 100 % des accès hors ligne simulés retrouvés dans l'audit central après reconnexion ; un terminal muet 72 h ne lit plus de QR.

21. **Mode QR** (S5 à S7 ; service fiche d'urgence, application mobile)
    - Action : contenu minimal d'une quinzaine de champs, signature par la plateforme, chiffrement par clé de la semaine, distribution des clés aux seules applications authentifiées, rotation hebdomadaire, date de génération affichée, support d'impression pour le pilote.
    - Pourquoi : rang 8 ; seul mode dégradé retenu pour le pilote (E12, O2).
    - Dépendances : étapes 16, 19, 20.
    - Risque : Élevé (cryptographie, gestion des clés, QR périmé).
    - Vérification : un QR modifié est rejeté ; un QR lu par une application non authentifiée ne révèle rien ; un QR de plus de N jours (N à fixer) s'affiche avec avertissement ; revue cryptographique interne par l'équipe sécurité avant S12.

22. **Premières règles de la Vigie** (S6 ; Vigie)
    - Action : collecte des journaux passerelle, Keycloak et audit ; règles d'usage (plus de 30 fiches par heure, bris de glace hors garde, hypothèses) ; réponse automatique bornée, sans jamais couper le service urgence pour tous.
    - Pourquoi : exigence de la liste de contrôle « Développement » ; absente du planning de phase 2.
    - Dépendances : étapes 13, 17.
    - Risque : Moyen.
    - Vérification : chaque règle déclenchée sur scénario synthétique ; aucune action automatique ne suspend une structure entière.

### Phase E : alimentation et interconnexions (S5 à S10)

23. **Interconnexion CNTS sur connecteur simulé** (S5 ; service interconnexions)
    - Action : médiateur conforme au contrat provisoire (étape 6), Observation LOINC et Provenance, nombre de déterminations, quarantaine des données incohérentes, rejeu.
    - Pourquoi : rang 7 ; O3.
    - Dépendances : étapes 6, 16.
    - Risque : Moyen.
    - Vérification : un groupage reçu met à jour la fiche avec source CNTS et date ; un message mal formé part en quarantaine sans toucher la fiche.

24. **Médiateur DPI de la DISD** (S7 ; service interconnexions) — nouveau
    - Action : réception du sous-ensemble utile depuis le DPI (allergies, antécédents, traitements, groupe sanguin) et lecture de la fiche par le DPI, selon le format convenu avec la DISD.
    - Pourquoi : dans un CHU équipé du DPI, l'architecture prévoit que la fiche s'affiche dans le DPI et qu'aucune saisie parallèle n'ait lieu ; sans ce flux, le CHU pilote n'alimente pas la plateforme.
    - Dépendances : étapes 5, 6, 16.
    - Risque : Élevé.
    - Vérification : une correction faite dans le DPI de test se retrouve dans la fiche par le même flux ; un établissement de test ne peut lire que ce que son rôle autorise.

25. **Traitements en cours et lecture en pharmacie** (S8 ; dossier partagé, application web)
    - Action : MedicationStatement et, si une pharmacie pilote est retenue, lecture des traitements et allergies et saisie des délivrances sur le portail web ; pas d'alerte d'interaction automatique.
    - Pourquoi : la rubrique traitements fait partie de la fiche (O4) ; les alertes d'interaction exigent un référentiel non choisi.
    - Dépendances : étapes 16, 18.
    - Risque : Moyen.
    - Vérification : un anticoagulant délivré apparaît dans la fiche avec sa source ; le pharmacien ne voit ni dossier complet ni données masquées.

26. **Branchements réels** (S8 si les accès sont ouverts, sinon S10 ; service interconnexions)
    - Action : CNAM, CNTS et DPI sur leurs environnements de test ; ONECI et laboratoires seulement si T1.18 l'a permis ; comportement en panne de chaque tiers ; coupure de chaque liaison des deux côtés.
    - Pourquoi : critère de réussite de la charte (au moins une interface en conditions réelles) ; condition du Go pilote.
    - Dépendances : T1.18, étapes 23, 24.
    - Risque : Élevé.
    - Vérification : panne simulée d'un partenaire sans effet sur la lecture de la fiche ; coupure testée et chronométrée ; identité « non vérifiée » rejouée au retour de la CNAM.

### Phase F : robustesse, sécurité et Go pilote (S9 à S15, puis marge)

27. **Indicateurs du pilote** (S9 ; plateforme modulaire)
    - Action : mesure de O1 à O4 et O7 à partir de l'audit et de la supervision, sans contenu médical nominatif.
    - Dépendances : étapes 13, 16, 21.
    - Risque : Faible.
    - Vérification : tableau de bord alimenté par les tests ; un administrateur n'y voit aucune donnée nominative.

28. **Charge, réseau dégradé, sauvegarde et reprise, gel** (S11) : inchangé par rapport au planning. Vérification : essais à deux fois la charge cible du pilote ; restauration réussie et chronométrée ; bascule de la fiche d'urgence sous 15 min (RTO de l'architecture).

29. **Tests terrain du mode dégradé** (S9 à S11, avec une compagnie du GSPM sur données synthétiques) — nouveau
    - Action : scénarios en zone de faible couverture, en mode avion, avec QR imprimés.
    - Pourquoi : O2 se mesure au pilote ; le planning ne prévoit pas d'essai terrain avant.
    - Dépendances : étape 21.
    - Risque : Moyen.
    - Vérification : au moins 90 % des lectures réussies sur l'échantillon d'essai, sinon correction avant le gel.

30. **Durcissement, audit, test d'intrusion, recette, contre-test, formation** (S12 à S15, T2.16 à T2.21) : inchangé. Le test d'intrusion couvre explicitement le bris de glace, le chaînage de l'audit, la cryptographie des QR et l'application mobile (MASTG).

31. **Production souveraine et Go pilote** (T2.20, T2.23) : inchangé, avec deux modifications de conditions (voir les écarts) : ONECI non bloquante, convention DISD ajoutée.

## Correspondance avec les sprints du planning

| Sprint | Planning existant | Ce plan |
|---|---|---|
| S0 | Environnements | Étape 11 |
| S1 | Comptes, rôles, premier journal | Étapes 12 et 13 (audit complet, pas seulement un premier journal) |
| S2 | Modèle patient, recherche CMU et NNI | Étapes 14 et 15 (avec identités provisoires et fusion) |
| S3 | Fiche d'urgence en lecture | Étapes 16 et début de 17 ; début de 19 |
| S4 | Bris de glace | Fin de 17, étape 18 ; 19 et 20 |
| S5 | Saisie, validation, consentement | Étapes 20, 21 (début), 23 |
| S6 | Groupe sanguin simulé | Étapes 21 et 22 |
| S7 | Prescriptions, dispensations, alertes | Fin de 21, étape 24 |
| S8 | Historique des soins, accueil hospitalier | Étapes 25 et 26 (si accès ouverts) |
| S9 | Android hors ligne, QR, décision USSD | Étapes 27 et 29 ; réserve pour les interconnexions |
| S10 | Branchement réel | Étape 26 (si non faite en S8), suite de 29 |
| S11 à S15 | Charge, gel, sécurité, recette, formation | Étapes 28 à 31, inchangées |

## Écarts avec le planning existant

1. **Pistes parallèles au lieu d'une chaîne linéaire.** Le tableau des tâches fait dépendre chaque sprint du précédent (T2.1 à T2.15), alors que l'effectif de phase 2 est de 17,3 ETP dont 2 développeurs mobiles. Le plan organise trois pistes (plateforme et identité ; fiche, bris de glace et web ; mobile et QR) et une piste interconnexions à partir de S5. Raison : les développeurs mobiles n'auraient rien à construire avant S9, et le risque principal du terrain serait découvert trop tard.

2. **Application mobile et QR avancés de S9 à S3–S7.** Raison : le secouriste est l'utilisateur principal du pilote, O2 est un objectif mesuré, la cryptographie des QR et le comportement sur terminal modeste sont les risques techniques les moins connus, et le repli Kotlin prévu par l'architecture n'est utilisable que s'il est décidé tôt.

3. **Bris de glace construit avec la fiche, pas après.** Le planning livre la fiche en S3 et le bris de glace en S4. Raison : pour le secouriste, la fiche n'est accessible que par bris de glace ; le chemin d'urgence doit être conçu et testé comme un tout.

4. **Audit complet dès S1.** Le planning prévoit en S1 un « premier journal d'audit » et le journal non modifiable en S4. Raison : le chaînage et l'ajout seul changent le schéma et le service urgence attend l'accusé d'écriture ; les ajouter plus tard obligerait à reprendre les modules déjà livrés.

5. **Interconnexion avec le DPI de la DISD ajoutée.** Le planning ne mentionne le DPI ni dans les conventions de phase 1 ni dans les interfaces de phase 2. Raison : l'architecture fait du contrat avec le DPI le premier à négocier, et le dispositif de sécurité classe la convention DISD comme exigence bloquante de la conception. Sans ce flux, le CHU pilote équipé du DPI devrait faire une double saisie, que l'architecture exclut.

6. **ONECI et NNI non bloquants pour le Go pilote.** Le planning met la convention ONECI dans les conditions de J3. Raison : le NNI est un souhait (S1) et une clé secondaire ; la charte n'en fait pas une exigence ; le planning signale lui-même que l'interconnexion NNI peut exiger une autorisation ARTCI distincte. La retirer du chemin vers J3 réduit une chaîne quasi critique (T1.12, T1.18, S10).

7. **Fonctions reportées hors du produit minimum.** Historique des soins et lien avec l'accueil hospitalier (S8 du planning), prescriptions complètes et alertes d'interaction (S7), décision USSD ou SMS (S9) passent en phase 4. Raison : elles ne servent pas la fiche d'urgence, l'architecture laisse le dossier de travail au DPI, et les alertes demandent un référentiel non choisi. Le temps libéré (environ deux sprints) sert de réserve pour les interconnexions, chaîne la plus exposée.

8. **Ajouts absents du planning.** Identités provisoires et fusion contrôlée, cellule d'identitovigilance, règles de la Vigie, relevé des accès pour le patient (E8 sans portail), revue cryptographique interne des QR, essais terrain du mode dégradé avant le pilote. Raison : exigences de la charte, de l'architecture ou de la liste de contrôle de sécurité qui n'ont pas de sprint dans le planning.

9. **Préalables de phase 1 précisés.** Guide FHIR minimal et URI avec la DISD, contrats d'échange provisoires, banc d'essai de l'index patient, choix des terminaux, procédure de bris de glace validée, modèle de menaces mis à jour. Raison : sans eux, les connecteurs simulés de l'hypothèse P2 risquent d'imiter un format faux et S2 à S5 construiraient sur des choix non faits.

Ce plan ne change ni l'enveloppe (M8 à M17), ni la marge de phase, ni les jalons J1, J2, J3, ni les tâches de sécurité et de recette de S12 à S15.

## Stratégie de test

- Tests unitaires : règles d'autorisation par rôle et par contexte (chaque refus attendu), calcul de la projection de la fiche, statuts validé et déclaratif, masquage des données ultra sensibles, chaînage de l'audit, signature et expiration des QR, rapprochement d'identité. Couverture d'au moins 70 % sur les modules qui touchent aux données de santé (hypothèse du planning).
- Tests d'intégration : chemin complet identifiant, identité, contrôle d'accès, audit, fiche ; médiateurs CNTS, CNAM et DPI sur connecteurs simulés puis réels ; quarantaine des messages invalides ; panne et coupure de chaque partenaire ; remontée des journaux hors ligne.
- Tests de bout en bout : scénarios de la recette métier (SAMU, GSPM, urgences du CHU, CNTS, pharmacie), victime inconnue puis identifiée et fusionnée, bris de glace puis revue, lecture d'un QR en mode avion, patient demandant son relevé d'accès.
- Tests non fonctionnels : charge à deux fois la cible du pilote, réseau 3G simulé, démarrage à froid sur les trois terminaux, restauration chronométrée, accessibilité WCAG 2.1 AA.
- Sécurité : analyse statique et des dépendances à chaque intégration, revue de sécurité des modules authentification, autorisation, bris de glace, chiffrement, interconnexions ; audit externe, test d'intrusion web, API et mobile, contre-test.
- Toutes les données de test sont synthétiques jusqu'à l'autorisation ARTCI et au Go pilote.

## Risques et parades

- **Risque** : fiche attachée à la mauvaise personne (doublon, homonyme, fusion erronée).
  - Parade : aucune liaison automatique sans identifiant officiel commun, fusion validée par un agent et réversible, photo ou date de naissance affichées pour confirmation, cellule d'identitovigilance dès les tests.
- **Risque** : formats des partenaires inconnus ou différents des connecteurs simulés.
  - Parade : contrats d'échange provisoires signés en phase 1 (étape 6), médiateurs isolés dans le service interconnexions, réserve de deux sprints libérée par les reports.
- **Risque** : accès techniques de test (T1.18) ouverts trop tard.
  - Parade : branchement réel déplaçable entre S8 et S10, ONECI non bloquante, critère de réussite satisfait par une seule interface réelle (CNTS, CNAM ou DPI).
- **Risque** : refus ou lenteur de la DISD.
  - Parade : saisie dans l'application web pour le seul site pilote non équipé, décision du comité de pilotage si le CHU pilote doit rester sans flux DPI, alerte au ministère dès la phase 1.
- **Risque** : Flutter trop lent sur les terminaux modestes.
  - Parade : mesure dès S3, décision de repli Kotlin avant S5.
- **Risque** : compromission des clés des QR ou QR périmé trompeur.
  - Parade : clé hebdomadaire, perte de clé après 72 h sans remontée, date affichée, revue cryptographique interne puis test d'intrusion.
- **Risque** : autorisation ARTCI tardive.
  - Parade : aucun impact sur le développement (données synthétiques), mais J3 reste bloqué ; dossier ARTCI limité au périmètre du produit minimum pour réduire l'instruction.
- **Risque** : glissement du contrat (T1.2) qui repousse J1.
  - Parade : hors maîtrise de l'équipe ; le plan reste valable en mois relatifs à J1.
- **Risque** : compétences d'exploitation insuffisantes (Kubernetes, Ceph, PostgreSQL en haute disponibilité).
  - Parade : machines virtuelles et broker léger pour le pilote, comme le permet l'architecture.

## Critères de réussite

- [ ] Préalables de la phase A remplis à J1, dont la convention DISD en cours de signature et les contrats d'échange provisoires.
- [ ] Chemin d'urgence en ligne démontré en fin de S4 : fiche synthétique lue en bris de glace, tracée, revue.
- [ ] Lecture d'un QR signé en mode avion démontrée en fin de S7 sur les trois terminaux de référence.
- [ ] 100 % des accès de test, en ligne et hors ligne, présents dans le journal chaîné.
- [ ] Fiche affichée en moins de 3 s après saisie de l'identifiant au 95e centile en 3G simulée.
- [ ] Au moins une interface réelle (CNTS, CNAM ou DPI) fonctionnelle sur environnement de test du partenaire.
- [ ] Au moins 90 % de lectures réussies lors des essais terrain du mode dégradé.
- [ ] Aucune vulnérabilité critique ou haute ouverte après contre-test.
- [ ] Recette métier prononcée par le comité clinique.
- [ ] Autorisation ARTCI obtenue et production souveraine en service avant J3.
