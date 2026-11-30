# Architecture technique et gestion des données : « Carnet Vital CI »

Auteur : Zana (architecte, équipe web et mobile). Tâche T02. Rédigé le 30 novembre 2026. Statut : proposition de conception, à valider par le porteur et à confronter au modèle de menaces de Caporal. Aucun code n'est produit à ce stade.

Le nom « Carnet Vital CI » reste provisoire (hypothèse H1 du contexte). Les chiffres marqués « Hypothèse » sont des valeurs de travail à remplacer par des données des partenaires. Les sources sont listées en fin de document.

## Principes directeurs

La plateforme sert d'abord une urgence : un secouriste doit savoir en quelques secondes ce qu'il ne faut pas faire. Tout le reste (historique complet, statistiques, interconnexions) passe après ce chemin et ne doit jamais le ralentir ni le faire tomber. Ce principe explique la plupart des choix ci-dessous, en particulier la fiche d'urgence précalculée et servie par un service à part.

Le deuxième principe est la sobriété. La plateforme est découpée en modules dans une application principale, et seuls cinq services sont séparés parce que leur disponibilité, leur sécurité ou leur cycle de vie diffèrent vraiment : identité, dossier partagé, fiche d'urgence, audit, interconnexions. Le reste ne justifie pas le coût d'exploitation de services indépendants.

Le troisième est la souveraineté : hébergement en Côte d'Ivoire, logiciels open source sans licence propriétaire bloquante, formats ouverts (HL7 FHIR), et une équipe ivoirienne capable d'exploiter la pile sans dépendre d'un éditeur unique.

Le quatrième fixe le positionnement. Le ministère, par la Direction de l'informatique et de la santé digitale (DISD), déploie déjà un dossier patient informatisé (DPI), utilisé dans environ 258 établissements selon la presse (voir `.projet/etat-des-lieux.md`). Carnet Vital CI n'est pas un DPI de plus. C'est une couche nationale qui agrège les données utiles venues des DPI, des laboratoires, des pharmacies et du CNTS, et qui produit la fiche d'urgence accessible partout, y compris aux secouristes hors de tout établissement. Le DPI reste le dossier de travail de l'établissement et la source des données de soins ; Carnet Vital CI en garde une copie de synthèse, datée et sourcée. L'application web de Carnet Vital CI ne sert que là où il n'y a pas de DPI (petits centres, officines, régulation), et dans un établissement équipé, la fiche d'urgence s'affiche depuis le DPI.

Enfin, l'identifiant suit le droit : un décret adopté le 10 juillet 2024 (numéro 2024-623 selon une source, à vérifier au Journal officiel) fait du numéro d'immatriculation CMU l'identifiant de santé unique des établissements publics et privés. Le numéro CMU est donc la clé principale du dossier, le NNI une clé de recherche secondaire.

---

## 1. Vue d'ensemble

Quatre canaux d'accès se partagent une même plateforme centrale, à quoi s'ajoute l'accès depuis le DPI de la DISD dans les établissements qui en sont équipés. L'application web sert les structures de santé sans DPI (centres de santé de premier contact, laboratoires et pharmacies sans logiciel, régulation). L'application mobile Android sert les secouristes (GSPM, SAMU) et fonctionne en partie hors ligne. Le portail patient (web et mobile) permet de consulter son dossier, gérer ses consentements et voir qui a consulté sa fiche. Le mode dégradé (QR code signé, USSD, SMS) couvre l'absence de réseau de données ; son volet USSD/SMS reste à évaluer avec Caporal et les opérateurs.

Les partenaires (CNAM, ONECI, CNTS, laboratoires, pharmacies, logiciels hospitaliers, DHIS2) ne parlent jamais directement aux services internes. Ils passent par le service d'interconnexions, qui traduit, contrôle et met en file d'attente.

```mermaid
flowchart TB
    subgraph canaux["Canaux"]
        WEB["Application web<br/>structures sans DPI<br/>React"]
        MOB["Application mobile secouristes<br/>Android, Flutter, hors ligne partiel"]
        PAT["Portail et application patient"]
        DEG["Mode dégradé<br/>QR signé, USSD, SMS<br/>à évaluer"]
    end

    subgraph bord["Entrée"]
        WAF["Pare-feu applicatif et anti-déni de service"]
        GW["Passerelle d'API<br/>Apache APISIX"]
        IAM["Identité des professionnels<br/>Keycloak, MFA"]
        USSD["Passerelle USSD et SMS<br/>agrégateur opérateurs"]
    end

    subgraph coeur["Services de la plateforme"]
        URG["Service fiche d'urgence<br/>projection précalculée<br/>bris de glace"]
        IDN["Service identité<br/>index patient maître<br/>clé CMU, NNI secondaire"]
        DOS["Service dossier partagé<br/>synthèse agrégée<br/>serveur FHIR HAPI"]
        PLA["Plateforme modulaire<br/>référentiels, consentements,<br/>portail, notifications, admin"]
        AUD["Service audit<br/>journal inaltérable"]
        INT["Service interconnexions<br/>médiateurs, files, quotas"]
    end

    subgraph donnees["Données"]
        PGI[("PostgreSQL identité")]
        PGC[("PostgreSQL clinique")]
        PGU[("PostgreSQL urgence")]
        PGA[("PostgreSQL audit")]
        OBJ[("Stockage objet Ceph<br/>documents chiffrés")]
        BUS[["Bus d'événements Kafka"]]
        EDW[("Entrepôt anonymisé<br/>statistique, épidémiologie")]
    end

    subgraph vigie["Vigie"]
        SIEM["Collecte, détection<br/>Wazuh, OpenSearch"]
        REP["Réponse défensive bornée<br/>incidents, rapports"]
    end

    subgraph partenaires["Partenaires"]
        CNAM["CNAM, CMU"]
        ONECI["ONECI, NNI, RNPP"]
        CNTS["CNTS"]
        LAB["Laboratoires"]
        PHA["Pharmacies"]
        DPI["DPI national<br/>DISD, environ 258 établissements"]
        SIH["Autres logiciels hospitaliers<br/>secteur privé"]
        DHIS["DHIS2 national"]
    end

    WEB --> WAF
    MOB --> WAF
    PAT --> WAF
    DEG --> USSD
    WAF --> GW
    USSD --> GW
    GW --> IAM
    GW --> URG
    GW --> DOS
    GW --> PLA
    GW --> IDN
    URG --> PGU
    IDN --> PGI
    DOS --> PGC
    DOS --> OBJ
    AUD --> PGA
    DOS --> BUS
    IDN --> BUS
    PLA --> BUS
    BUS --> URG
    BUS --> AUD
    BUS --> EDW
    URG --> AUD
    INT --> BUS
    INT --> IDN
    INT --> DOS
    CNAM <--> INT
    ONECI <--> INT
    CNTS <--> INT
    LAB --> INT
    PHA <--> INT
    DPI <--> INT
    SIH <--> INT
    EDW --> INT
    INT --> DHIS
    GW -.-> SIEM
    AUD -.-> SIEM
    SIEM --> REP
    REP -.-> GW
    REP -.-> IAM
```

Rôle de chaque service :

| Service | Responsabilité | Pourquoi séparé |
|---|---|---|
| Fiche d'urgence | Sert la fiche de synthèse (quoi faire, quoi éviter), gère le bris de glace, produit les QR signés | Disponibilité visée plus haute que le reste, doit tenir même si le dossier partagé ou le DPI est en panne |
| Identité | Index patient maître, numéro CMU en clé principale, NNI en clé secondaire, clé technique interne, doublons, fusions | Données d'identité séparées des données médicales, accès très restreint |
| Dossier partagé | Synthèse nationale en ressources FHIR (allergies, antécédents, traitements, analyses, résumés de rencontres, documents), alimentée par les DPI et les partenaires ; le dossier de travail complet reste dans le DPI | Volume et charge propres, standard FHIR, montée de version indépendante |
| Audit | Journal de chaque accès, inaltérable, consultable par le patient et les contrôleurs | Ne doit pas pouvoir être modifié par les équipes qui exploitent les autres services |
| Interconnexions | Traduction, contrôle, files d'attente, quotas vers les partenaires | Isole la plateforme des pannes et des changements des partenaires |
| Plateforme modulaire | Référentiels (structures, professionnels), consentements, portail patient, notifications, administration | Un seul déploiement suffit, ces modules changent ensemble |

---

## 2. Parcours technique d'une consultation d'urgence

Le scénario de référence : une équipe du GSPM arrive sur un accident. La victime est inconsciente. Le secouriste a un Android d'entrée de gamme, une session déjà ouverte en début de garde.

### Étapes et temps cibles

Les temps sont des objectifs de conception (hypothèses à valider en pilote), mesurés au 95e centile sur un réseau 3G correct. Le temps de saisie humaine est compté à part.

| N° | Étape | Ce qui se passe techniquement | Temps cible | Sans réseau |
|---|---|---|---|---|
| 0 | Prise de garde | Authentification Keycloak avec second facteur, jeton de courte durée, clé de déchiffrement des QR de la semaine téléchargée sur l'appareil | une fois par garde | Session locale valable pour la garde, déverrouillage par empreinte ou code |
| 1 | Déverrouillage de l'application | Biométrie Android ou code local | moins de 1 s | Identique |
| 2 | Identification | Saisie du numéro CMU (clé principale) ou, à défaut, du NNI (clé secondaire), ou scan de la carte, ou scan du QR d'urgence du patient, ou mode « inconnu » | saisie : 5 à 10 s | Scan QR possible, saisie mise en file |
| 3 | Requête | Appel unique `GET /urgence/fiche?identifiant=...` via la passerelle, avec motif d'accès (secours en cours) | réseau : moins de 1 s | Lecture du QR hors ligne ; sinon repli USSD/SMS (à évaluer) |
| 4 | Résolution d'identité | Le service urgence interroge l'index patient maître (copie locale en lecture) : un numéro CMU est résolu directement, un NNI passe par la correspondance NNI et CMU ; il obtient le pseudonyme clinique | moins de 150 ms serveur | Sans objet |
| 5 | Contrôle d'accès | Rôle du professionnel, contexte de garde, consentement ; si le patient n'a pas donné d'accès, ouverture en bris de glace avec motif obligatoire | moins de 50 ms | Justification saisie localement, envoyée au retour du réseau |
| 6 | Journalisation | Écriture de l'accès dans le journal d'audit (écriture locale garantie, puis réplication) avant l'envoi de la fiche | moins de 30 ms | Journal local chiffré sur l'appareil, transmis dès que possible |
| 7 | Lecture de la fiche | Lecture d'une projection déjà calculée (une ligne, quelques kilooctets) | moins de 100 ms serveur | Contenu du QR |
| 8 | Réponse | JSON compressé de moins de 10 Ko (Hypothèse de taille) | moins de 1 s en 3G | Sans objet |
| 9 | Affichage | Écran unique : alertes en tête (allergies graves, anticoagulants, drépanocytose, diabète, insuffisance rénale), groupe sanguin avec sa source et sa date, traitements en cours, contacts | moins de 1 s | Identique avec la mention « données du jj mm aaaa » |

Objectif global : moins de 3 secondes entre la validation de l'identifiant et l'affichage de la fiche, et moins de 15 secondes entre l'ouverture de l'application et la fiche lue, saisie comprise.

```mermaid
sequenceDiagram
    autonumber
    actor S as Secouriste
    participant M as Application mobile
    participant G as Passerelle API
    participant U as Service urgence
    participant I as Index patient maître
    participant A as Service audit
    S->>M: Saisit le numéro CMU ou à défaut le NNI, ou scanne la carte ou le QR
    alt Réseau disponible
        M->>G: Demande de fiche avec jeton et motif
        G->>U: Requête authentifiée
        U->>I: Résolution de l'identifiant
        I-->>U: Pseudonyme clinique
        U->>U: Contrôle d'accès, consentement ou bris de glace
        U->>A: Trace de l'accès
        A-->>U: Accusé d'écriture
        U-->>M: Fiche d'urgence compressée
    else Pas de réseau de données
        M->>M: Lit et vérifie le QR signé
        M->>M: Journal local chiffré de l'accès
        Note over M: Repli USSD ou SMS si pas de QR, à évaluer
    end
    M-->>S: Alertes, groupe sanguin et sa source, traitements
    Note over M,A: Au retour du réseau, envoi du journal local et de la justification
```

### Patient inconnu

Si aucun identifiant n'est disponible, l'application crée une identité provisoire (« Inconnu » avec sexe apparent, âge estimé, lieu et heure de prise en charge, photo facultative selon l'avis de Caporal et de l'ARTCI). Cette identité porte un identifiant temporaire. Tout ce qui est saisi (gestes, produits administrés) s'y rattache. À l'hôpital, dès que l'identité réelle est connue, l'index patient maître rapproche l'identité provisoire du vrai patient par une fusion validée par un agent habilité, jamais automatiquement. Une identification biométrique (l'ONECI présente des modes d'authentification dont un facial) pourrait accélérer ce rapprochement plus tard ; elle exige un cadre légal et un accord de l'ONECI, à vérifier.

Pendant ce temps, la fiche affichée est vide et le dit clairement : « aucune donnée, appliquer les protocoles standard ». La plateforme ne propose jamais une fiche d'un patient « probable ».

### Comportement sans réseau

L'application ne peut pas garder en local les fiches de 30 millions de personnes. Trois mécanismes se complètent :

1. Le QR code d'urgence, imprimé sur un autocollant, dans l'application patient ou sur un support remis lors de l'enrôlement. Il contient la fiche minimale (une quinzaine de champs), signée par la plateforme et chiffrée avec une clé de la semaine que seules les applications de secouristes authentifiées détiennent. La signature prouve que la fiche n'a pas été falsifiée ; le chiffrement évite qu'un passant lise des données de santé. La date de génération est affichée, car la fiche peut être ancienne.
2. Le repli USSD ou SMS : le secouriste compose un code avec l'identifiant et son code personnel, la plateforme répond par SMS avec les seules alertes vitales. Le SMS n'est pas chiffré de bout en bout, donc le contenu doit être réduit au minimum. Ce volet est à évaluer (accord des opérateurs, avis de Caporal et de l'ARTCI) avant d'être retenu.
3. La transmission par la régulation : quand le SAMU ou le GSPM déclenche une intervention, la régulation (qui a souvent un meilleur réseau) peut pousser la fiche vers l'appareil de l'équipe avant son arrivée, si le patient est identifié à l'appel.

Dans tous les cas, l'accès hors ligne est journalisé sur l'appareil et remonté au retour du réseau. Un appareil qui ne remonte pas ses journaux sous 72 heures (Hypothèse) perd sa clé de lecture des QR.

---

## 3. Stack proposée

Les versions ont été vérifiées le 30 novembre 2026 par recherche web (sources en fin de document). La règle de déploiement est de prendre la dernière version corrective de la branche indiquée au moment de la mise en production, et de ne jamais installer une version majeure de moins de trois mois sur le chemin d'urgence.

| Composant | Choix | Version vérifiée | Raison | Condition de changement |
|---|---|---|---|---|
| Base relationnelle | PostgreSQL | 18.7 (12 novembre 2026). PostgreSQL 19 annoncé le 19 novembre 2026, non confirmé | Mûr, open source, réplication synchrone native, chiffrement et partitionnement, compétences disponibles localement | Passage à 19 après une ou deux versions correctives |
| Haute disponibilité PostgreSQL | Patroni | version à vérifier (non trouvée) | Bascule automatique éprouvée sur machines dédiées | Si l'hébergeur fournit un PostgreSQL géré souverain avec des garanties équivalentes |
| Sauvegarde PostgreSQL | pgBackRest | 2.60.0 (18 octobre 2026) | Sauvegardes incrémentales chiffrées, archivage des journaux, restauration à un instant donné | Aucune prévue |
| Serveur FHIR | HAPI FHIR JPA sur PostgreSQL | 8.12.1 (15 septembre 2026) ; 9.0.0 publiée le 18 novembre 2026 | Implémentation Java de référence, open source, utilisée par OpenCR, communauté large | Passage à 9.x après stabilisation ; autre serveur si les essais de charge du pilote échouent |
| Version FHIR | R4 (4.0.1) | R6 en vote, publication finale non confirmée | R4 est la version que supportent DHIS2, OpenCR et la plupart des logiciels hospitaliers | Migration vers R6 une fois publiée et outillée |
| Index patient maître | OpenCR ou SantéMPI, choix par banc d'essai | versions à vérifier | Open source, conformes aux profils IHE PIXm et PDQm, déjà utilisés en Afrique | Repli : index maison sur PostgreSQL si aucun ne tient les volumes CNAM |
| Identité des professionnels | Keycloak | 26.8.2 (novembre 2026) | Open source, OpenID Connect, second facteur, fédération possible avec des annuaires d'ordres | Si l'État impose un fournisseur d'identité national interopérable OIDC, Keycloak devient un relais |
| Passerelle d'API | Apache APISIX | 3.19.0 (28 septembre 2026, à confirmer) ; 3.18.0 confirmée | Open source (fondation Apache), limitation de débit, mTLS, plugins OIDC | Kong en version libre si l'équipe d'exploitation le maîtrise mieux |
| Bus d'événements | Apache Kafka (mode KRaft) | 4.2.2 (29 septembre 2026) ; 4.3.x et 4.4.0 listées | Rejeu des événements, découplage du service urgence et de l'entrepôt, réplication entre sites | Pour le seul pilote, un broker plus léger serait acceptable si les volumes restent faibles |
| Stockage objet | Ceph RGW (S3) | Tentacle 20.2.4 (19 août 2026) | Open source, réplication, chiffrement, compatible S3 | Garage pour le pilote si l'équipe manque de compétences Ceph. MinIO écarté : édition communautaire archivée en 2026 |
| Orchestration | Kubernetes pour les services sans état | branche 1.35 supportée jusqu'au 28 février 2027 ; prendre la dernière branche supportée au déploiement | Déploiements reproductibles, montée en charge horizontale | Machines virtuelles avec Ansible si l'hébergeur ou l'équipe ne peut pas exploiter Kubernetes au pilote |
| Bases de données | Machines dédiées ou virtuelles, hors Kubernetes | sans objet | Les bases sont plus simples à exploiter et à restaurer hors d'un orchestrateur | Opérateur PostgreSQL sur Kubernetes si l'équipe le maîtrise après deux ans |
| Recherche et journaux | OpenSearch | 3.6 (première version à support long, avril 2026) ; 3.7 existe | Index des journaux pour Vigie, open source | Aucune prévue |
| Sécurité, détection | Wazuh | 4.14.10 (5 novembre 2026) ; 5.0 encore en bêta en août 2026 | Détection d'intrusion, intégrité des fichiers, open source | Wazuh 5 quand stable |
| Supervision | Prometheus et Grafana | versions à vérifier | Standard de fait pour métriques et alertes | Aucune prévue |
| Application mobile | Flutter | 3.50 (11 novembre 2026) | Une base de code pour Android (secouristes) et pour l'application patient Android et iOS ; stockage local chiffré et lecture QR disponibles | Kotlin natif si les essais sur les Android les plus modestes montrent des temps de démarrage trop longs |
| Application web | React | 19.3.1 (14 octobre 2026, source secondaire) ; 19.3 confirmée le 9 septembre 2026 | Bibliothèque la plus répandue, recrutement facile | Aucune prévue |
| Langage des services | Java (version LTS supportée par HAPI FHIR retenu) | à figer avec HAPI | Même langage que le serveur FHIR et Keycloak, une seule compétence à exploiter | Aucune prévue |
| Statistique nationale | DHIS2 (existant, cible des envois) | 43.1 (3 août 2026) ; 42.6 (1er septembre 2026) | Plateforme nationale du système d'information sanitaire | Format adapté à la version installée au ministère, à vérifier |

Pourquoi Flutter plutôt que Kotlin pour démarrer : l'application patient doit aussi exister sur iOS, et une seule équipe mobile coûte moins cher à maintenir. Le risque sur les terminaux modestes est réel ; il sera mesuré au pilote sur trois modèles Android d'entrée de gamme courants en Côte d'Ivoire (à choisir avec Aya), avec un seuil de démarrage à froid fixé à 3 secondes (Hypothèse).

---

## 4. Gestion de la base de données

### 4.1 Découpage des bases

Quatre bases PostgreSQL séparées, sur des grappes distinctes, avec des comptes et des clés différents :

| Base | Contenu | Qui y accède |
|---|---|---|
| Identité | Patient (état civil minimal), numéro CMU (clé principale), NNI (clé secondaire), clé technique interne, liens, fusions, contacts d'urgence | Service identité seulement |
| Clinique | Synthèse agrégée en ressources FHIR, référencée par un pseudonyme et jamais par le nom | Service dossier partagé seulement |
| Urgence | Projection de la fiche d'urgence, indexée par pseudonyme ; clés de QR | Service urgence seulement |
| Audit | Journal des accès, en ajout seul | Service audit en écriture ; lecture par les contrôleurs, le délégué à la protection des données et le patient pour ses propres lignes |

Les documents (comptes rendus, ordonnances numérisées) vont dans le stockage objet, chiffrés fichier par fichier, et la base clinique ne garde que la référence et l'empreinte.

### 4.2 Séparation identité et données médicales

La base clinique ne contient ni nom, ni numéro CMU, ni NNI. Chaque patient y est désigné par un pseudonyme stable (identifiant aléatoire de 128 bits). La table de correspondance entre la clé technique interne et ce pseudonyme est dans la base identité, chiffrée par une clé gardée dans un module matériel de sécurité (HSM) ou, à défaut au pilote, dans un coffre logiciel de secrets. Un attaquant qui obtient une copie de la base clinique obtient des dossiers médicaux sans noms ; il lui faut aussi la base identité et la clé pour relier les deux.

Le serveur FHIR présente au client un dossier complet : le service dossier partagé demande le pseudonyme au service identité au moment de la requête, après contrôle d'accès.

### 4.3 Entités principales

| Entité | Contenu principal | Remarques |
|---|---|---|
| Patient | sexe, date de naissance, nom, prénoms, statut vital | Base identité |
| Identifiant | type (CMU, NNI, provisoire), valeur, source, date de vérification | Le numéro CMU est l'identifiant de santé légal ; la clé technique interne n'est jamais montrée aux utilisateurs |
| Contact d'urgence | nom, lien, téléphone | Base identité |
| Fiche d'urgence | projection : alertes, groupe sanguin, traitements à risque, date de calcul | Recalculée à chaque événement clinique |
| Allergie ou intolérance | substance codée, gravité, réaction, source, statut de vérification | Source et date obligatoires (H5) |
| Antécédent, problème | code CIM, date, statut, source | Drépanocytose, diabète, insuffisance rénale, etc. |
| Traitement en cours | médicament codé ATC, posologie, prescripteur, période | Déduit des prescriptions et dispensations ou déclaré |
| Prescription | médicaments, prescripteur, structure, date, ordonnance signée | |
| Dispensation | pharmacie, médicament délivré, quantité, date | |
| Analyse | code LOINC, valeur, unité, laboratoire, date, compte rendu | |
| Groupe sanguin | ABO, Rhésus, phénotype éventuel, source (CNTS, laboratoire, déclaratif), date, nombre de déterminations | N'autorise jamais seul une transfusion (H4) |
| Transfusion | produit, numéro de poche, date, structure, réaction | Données CNTS |
| Rencontre | type (urgence, consultation, hospitalisation), structure, dates, professionnels | |
| Hospitalisation | rencontre de type séjour, service, motif, sortie | |
| Document | type, auteur, date, référence objet, empreinte | Contenu dans le stockage objet |
| Professionnel | nom, profession, numéro d'ordre, statut d'inscription | Référentiel |
| Structure de santé | nom, type, niveau, district, code | Référentiel |
| Consentement | patient, portée, bénéficiaires, période, statut | |
| Accès | qui, quand, quoi, motif, bris de glace, résultat | Base audit |
| Contrôle bris de glace | accès concerné, contrôleur, avis, date | Revue a posteriori |

### 4.4 Schéma entité-relation

```mermaid
erDiagram
    PATIENT ||--o{ IDENTIFIANT : "possede"
    PATIENT ||--o{ CONTACT_URGENCE : "declare"
    PATIENT ||--|| PSEUDONYME : "correspond a"
    PSEUDONYME ||--o| FICHE_URGENCE : "a"
    PSEUDONYME ||--o{ ALLERGIE : "a"
    PSEUDONYME ||--o{ ANTECEDENT : "a"
    PSEUDONYME ||--o{ TRAITEMENT : "suit"
    PSEUDONYME ||--o{ RENCONTRE : "vit"
    PSEUDONYME ||--o{ GROUPE_SANGUIN : "determine"
    PSEUDONYME ||--o{ TRANSFUSION : "recoit"
    PSEUDONYME ||--o{ CONSENTEMENT : "donne"
    RENCONTRE ||--o{ PRESCRIPTION : "produit"
    RENCONTRE ||--o{ ANALYSE : "demande"
    RENCONTRE ||--o{ DOCUMENT : "produit"
    RENCONTRE ||--o| HOSPITALISATION : "precise"
    PRESCRIPTION ||--o{ DISPENSATION : "donne lieu a"
    PRESCRIPTION ||--o{ TRAITEMENT : "alimente"
    PROFESSIONNEL ||--o{ RENCONTRE : "realise"
    PROFESSIONNEL ||--o{ PRESCRIPTION : "signe"
    STRUCTURE ||--o{ RENCONTRE : "accueille"
    STRUCTURE ||--o{ PROFESSIONNEL : "emploie"
    STRUCTURE ||--o{ DISPENSATION : "delivre"
    PROFESSIONNEL ||--o{ ACCES : "effectue"
    PSEUDONYME ||--o{ ACCES : "concerne"
    ACCES ||--o| CONTROLE_BRIS_GLACE : "verifie par"

    PATIENT {
        uuid id_sante PK
        string nom
        string prenoms
        date date_naissance
        string sexe
        string statut_vital
    }
    IDENTIFIANT {
        uuid id PK
        uuid id_sante FK
        string type
        string valeur
        string source
        date date_verification
    }
    PSEUDONYME {
        uuid pseudo PK
        uuid id_sante FK
    }
    FICHE_URGENCE {
        uuid pseudo PK
        json alertes
        json traitements_risque
        string groupe_sanguin
        string source_groupe
        datetime calcule_le
    }
    ALLERGIE {
        uuid id PK
        string substance_code
        string gravite
        string verification
        string source
        date date_saisie
    }
    GROUPE_SANGUIN {
        uuid id PK
        string abo
        string rhesus
        string source
        date date_determination
        int nb_determinations
    }
    RENCONTRE {
        uuid id PK
        string type
        datetime debut
        datetime fin
        uuid structure FK
    }
    ACCES {
        uuid id PK
        uuid professionnel FK
        uuid pseudo FK
        datetime horodatage
        string motif
        boolean bris_de_glace
        string empreinte_chainee
    }
    CONSENTEMENT {
        uuid id PK
        string portee
        string beneficiaire
        date debut
        date fin
        string statut
    }
```

### 4.5 Correspondance avec les ressources FHIR R4

| Entité | Ressource FHIR | Note |
|---|---|---|
| Patient, identifiants | Patient, Patient.identifier | Un « system » par type d'identifiant (CMU avec use « official », NNI en secondaire, provisoire), à enregistrer comme URI nationales avec la DISD |
| Contact d'urgence | Patient.contact ou RelatedPerson | |
| Fiche d'urgence | Composition (sur le modèle du résumé patient international IPS) ; projection propre au service urgence | La projection est un dérivé, la source reste les ressources |
| Allergie | AllergyIntolerance | verificationStatus pour distinguer déclaratif et confirmé |
| Antécédent | Condition | |
| Traitement en cours | MedicationStatement | |
| Prescription | MedicationRequest | |
| Dispensation | MedicationDispense | |
| Analyse | Observation, DiagnosticReport | |
| Groupe sanguin | Observation (code LOINC du groupe ABO et Rh, à confirmer) avec Provenance | |
| Transfusion | Procedure et BiologicallyDerivedProduct | |
| Rencontre, hospitalisation | Encounter | |
| Document | DocumentReference, Binary | Binary stocké hors base |
| Professionnel | Practitioner, PractitionerRole | |
| Structure | Organization, Location | |
| Consentement | Consent | |
| Accès | AuditEvent | Copie de la base audit, exposée au patient |
| Source d'une donnée | Provenance | Obligatoire pour toute donnée affichée comme fiable (H5) |

Un guide d'implémentation national (profils FHIR ivoiriens) sera écrit pendant la conception détaillée, en partant du résumé patient international (IPS) plutôt que d'un modèle inventé.

### 4.6 Terminologies

| Domaine | Terminologie | Statut |
|---|---|---|
| Diagnostics, antécédents | CIM-10 au démarrage, CIM-11 en cible | Version utilisée par le ministère et par DHIS2 à vérifier |
| Médicaments | ATC (OMS) et une liste nationale des spécialités autorisées | Liste nationale à obtenir auprès de l'autorité du médicament, à vérifier |
| Analyses | LOINC | Gratuit sous licence, à vérifier pour l'usage national |
| Clinique détaillée | SNOMED CT seulement si la Côte d'Ivoire obtient une licence | À vérifier ; sans licence, on s'en passe |
| Allergènes | Sous-ensemble ATC pour les médicaments, liste locale pour le reste | |

Un module de terminologie (au sein de la plateforme modulaire, ou le module terminologie de HAPI FHIR) héberge ces référentiels et leurs versions.

### 4.7 Identifiant de santé et rapprochement des identités

Le rapprochement est le point le plus délicat du projet. Le décret du 10 juillet 2024 fait du numéro d'immatriculation CMU l'identifiant de santé unique, en remplacement de tout autre numéro de dossier patient, avec un délai de mise en conformité de 24 mois. La CMU comptait 22 747 908 enrôlés au 2 décembre 2025, et près de 10 millions de cartes distribuées fin septembre 2025 : une partie de la population n'est pas encore enrôlée, et beaucoup d'enrôlés n'ont pas leur carte sur eux. Le NNI est l'identifiant civil de l'État ; selon un entretien du directeur général de l'ONECI rapporté en juin 2026, environ 11 millions de personnes en disposaient pour une population estimée à 30 millions (chiffres à vérifier, source primaire non consultée).

Décision (voir D04) : le numéro CMU est la clé principale du dossier, et le seul identifiant de santé affiché et échangé avec les DPI et les partenaires. Le NNI est une clé de recherche secondaire, utile quand le patient a sa CNI mais pas sa carte CMU ; il est traduit en numéro CMU par une correspondance NNI et CMU fournie par la CNAM ou l'ONECI (existence et conditions de ce service à vérifier). En interne, chaque personne a aussi une clé technique qui n'est pas un identifiant de santé et n'est jamais montrée : elle sert à rattacher les identités provisoires (inconnus, nouveau-nés, personnes non encore enrôlées) jusqu'à l'attribution de leur numéro CMU, et à absorber les fusions sans réécrire le dossier.

L'index patient maître gère :

- la vérification : un numéro CMU ou un NNI n'est marqué « vérifié » qu'après réponse positive de la CNAM ou de l'ONECI ;
- l'orientation vers l'enrôlement : une personne connue sans numéro CMU est signalée à la CNAM (circuit à définir avec elle) ;
- les doublons : un algorithme de rapprochement probabiliste (nom, prénoms, date de naissance, sexe, lieu, téléphone) propose des paires suspectes ; au-dessus d'un seuil haut et avec un identifiant officiel commun, la liaison est automatique ; entre deux seuils, un agent d'identitovigilance tranche ; seuils à calibrer sur un échantillon réel au pilote ;
- les fusions et défusions : chaque fusion est réversible et tracée, et la fiche d'urgence est recalculée ;
- les identités provisoires des inconnus et des nouveau-nés.

Une cellule d'identitovigilance (organisation, pas logiciel) est nécessaire : sans elle, les doublons s'accumulent et une fiche d'urgence peut appartenir à quelqu'un d'autre.

### 4.8 Chiffrement et pseudonymisation

- En transit : TLS 1.3 partout, mTLS entre services et avec les partenaires.
- Au repos : chiffrement des disques (LUKS ou équivalent) sur toutes les machines, chiffrement des sauvegardes par pgBackRest, chiffrement des objets côté serveur Ceph avec des clés gérées hors du stockage.
- Au niveau des champs : chiffrement applicatif des champs les plus sensibles de la base identité (NNI, téléphone) et de certaines catégories cliniques (VIH, santé mentale, à préciser avec Caporal et les médecins), avec des clés par catégorie.
- Gestion des clés : HSM dans chaque site en cible ; coffre de secrets logiciel au pilote. Rotation annuelle des clés de chiffrement des données (Hypothèse), hebdomadaire pour les clés des QR.
- Pseudonymisation : pseudonyme aléatoire dans la base clinique ; pour l'entrepôt, un second pseudonyme dérivé par HMAC avec une clé propre à l'entrepôt, de sorte que l'entrepôt et la base clinique ne puissent pas être reliés sans cette clé.

Le détail des menaces et des mesures relève de Caporal.

### 4.9 Réplication, sauvegardes et reprise

Réplication : chaque grappe PostgreSQL a un primaire et un secondaire synchrone sur le site principal, et un secondaire asynchrone (ou synchrone si la latence entre sites le permet, à mesurer) sur le site de secours. Kafka réplique entre sites. Ceph réplique les objets vers le site de secours.

Sauvegardes selon la règle 3-2-1 : trois copies des données (production, sauvegarde sur le site de secours, copie hors ligne), sur deux supports différents (disques et bandes ou disques déconnectés), dont une hors site et hors réseau. La copie hors ligne protège contre un rançongiciel qui chiffrerait les deux sites. Elle doit être dans un troisième lieu à au moins quelques dizaines de kilomètres d'Abidjan (Yamoussoukro ou Bouaké par exemple, lieu à identifier : aucune offre de centre de données n'a été vérifiée hors de l'agglomération d'Abidjan).

Fréquence : sauvegarde complète hebdomadaire, différentielle quotidienne, archivage continu des journaux PostgreSQL. Test de restauration complet chaque trimestre et restauration d'échantillon chaque semaine, automatisée.

| Données | RPO cible | RTO cible | Moyen |
|---|---|---|---|
| Fiche d'urgence | 0 sur le site, 5 min en cas de perte du site | 15 min | Secondaire synchrone, bascule automatique, mode dégradé QR pendant la bascule |
| Identité | 0 sur le site, 5 min en cas de perte du site | 30 min | Idem |
| Journal d'audit | 0 | 1 h | Écriture synchrone, tampon local sur les appareils |
| Dossier partagé | 5 min | 1 h | Réplication et journaux archivés |
| Documents | 1 h | 4 h | Réplication Ceph |
| Entrepôt anonymisé | 24 h | 72 h | Reconstructible depuis les sources |

Ces cibles sont des hypothèses de conception à valider avec le ministère et le SAMU.

### 4.10 Archivage et durées de conservation

La recherche n'a pas trouvé de texte ivoirien fixant la durée de conservation du dossier médical. La loi portant réforme hospitalière définit le dossier médical et le droit du patient à son ouverture, et la loi sur la biologie médicale renvoie à un décret pour l'archivage des laboratoires, sans durée trouvée. Ce point est à vérifier auprès de la direction juridique du ministère et de l'ARTCI.

Hypothèse de travail en attendant : conservation de la fiche d'urgence et du dossier pendant toute la vie du patient, puis vingt ans après le décès ou après la dernière rencontre connue ; journal d'audit dix ans ; données de l'entrepôt anonymisé sans limite tant que l'anonymisation est vérifiée. Les données de plus de cinq ans sans activité passent en archive (partitions PostgreSQL déplacées vers un stockage moins coûteux, objets Ceph en classe froide), toujours consultables avec un délai de quelques secondes à quelques minutes.

### 4.11 Entrepôt de données anonymisées

L'entrepôt est alimenté par le bus d'événements, jamais par une requête directe sur la base clinique. Une chaîne de transformation retire les identifiants, généralise les champs indirectement identifiants (date de naissance en année ou tranche d'âge, lieu au district), et contrôle un seuil minimal d'effectif par cellule (k-anonymat, seuil à fixer, Hypothèse 10) avant toute publication. Il sert aux indicateurs (allergies fréquentes, couverture du groupe sanguin vérifié, délais d'accès), à l'épidémiologie et aux envois agrégés vers DHIS2. Technologie : PostgreSQL au départ, avec une extension en colonnes ou un moteur analytique si les volumes l'exigent (choix à faire au passage national). Les accès des chercheurs passent par une procédure d'approbation (comité d'éthique, ARTCI), hors périmètre technique.

---

## 5. Interconnexions

Règle générale : la plateforme lit chez les partenaires et ne modifie jamais leurs systèmes. Les partenaires qui produisent des données de soins (laboratoires, hôpitaux, pharmacies, CNTS) les poussent vers la plateforme, qui les reçoit en écriture contrôlée. Tous les échanges passent par le service interconnexions, en mTLS, avec un accord d'échange signé et un journal. Aucun contrat d'API d'un partenaire n'a pu être consulté : tous les formats ci-dessous sont des propositions à négocier.

| Partenaire | Qui appelle qui | Données | Fréquence | Format proposé | Si le partenaire est indisponible |
|---|---|---|---|---|---|
| DPI national (DISD) | Dans les deux sens, à l'initiative du DPI | Le DPI pousse les éléments de synthèse (allergies, antécédents, traitements, résultats, résumés de consultation et de séjour, groupe sanguin déterminé) ; il lit la fiche d'urgence et la synthèse nationale pour les afficher dans son interface | Au fil de l'eau par événement, avec un lot de rattrapage quotidien | FHIR R4 et profils IHE (PDQm, PIXm, MHD) si le DPI les gère ; sinon médiateur adapté au format du DPI, à définir avec la DISD. Identifiant échangé : numéro CMU | Le DPI continue de fonctionner seul ; les envois sont rejoués. La fiche d'urgence garde la dernière version connue, avec sa date |
| CNAM (CMU) | La plateforme appelle la CNAM | Vérification d'un numéro CMU : identité minimale, statut des droits ; correspondance NNI et CMU si la CNAM la fournit | À la demande (enrôlement, première venue) ; fichier des enrôlés en différentiel quotidien pour alimenter l'index | API REST ou FHIR Patient et Coverage via médiateur, ou fichier sécurisé ; API de la CNAM à vérifier | L'index garde les identités déjà vérifiées et répond. Les nouvelles identités restent « non vérifiées » et sont revérifiées plus tard. La fiche d'urgence n'en dépend jamais |
| ONECI (NNI, RNPP) | La plateforme appelle l'ONECI | Vérification d'un NNI : nom, date de naissance, sexe | À la demande, avec quotas | API de l'ONECI (existence d'API annoncée par l'ONECI, contrat à vérifier) | Idem : identité « non vérifiée » et nouvelle tentative différée |
| CNTS | Le CNTS pousse ; la plateforme peut interroger | Groupage ABO Rh certifié, phénotypes, transfusions et numéros de poche, réactions | Quasi temps réel par événement, ou lot quotidien au départ | FHIR Observation et BiologicallyDerivedProduct, ou fichier ; à rapprocher de l'application CNTSCI Mobile existante (2025) | La fiche affiche le dernier groupe connu avec sa source et sa date. Le CNTS reste la référence pour toute transfusion (H4) |
| Laboratoires (logiciels de laboratoire) | Le laboratoire pousse | Résultats et comptes rendus | Au fil de l'eau | FHIR Observation et DiagnosticReport ; HL7 v2 ORU converti par médiateur pour les anciens logiciels | File d'attente côté médiateur, rejouée. Le laboratoire garde l'original |
| Pharmacies | La pharmacie appelle la plateforme | Lecture des prescriptions ; écriture des dispensations | À chaque délivrance | FHIR MedicationRequest et MedicationDispense ; portail web pour les officines sans logiciel | Ordonnance papier avec QR signé, dispensation saisie plus tard |
| Autres logiciels hospitaliers (cliniques privées) | Dans les deux sens, à l'initiative de l'établissement | Recherche d'identité, lecture de la fiche et du résumé, envoi des comptes rendus de consultation et de séjour | Au fil de l'eau | Profils IHE PDQm, PIXm, MHD sur FHIR R4 | Chaque hôpital continue sur son logiciel ; l'envoi est rejoué |
| DHIS2 national | La plateforme pousse | Indicateurs agrégés anonymes, jamais de données nominatives | Hebdomadaire ou mensuel selon l'indicateur | API Web DHIS2 (dataValueSets), version installée à vérifier | Envoi rejoué, sans effet sur les soins |
| SAMU et GSPM (régulation) | La régulation appelle la plateforme | Fiche d'urgence d'un patient identifié à l'appel | À chaque intervention | API du service urgence | Repli sur l'application mobile des équipes |
| Opérateurs télécoms | La plateforme appelle l'agrégateur | SMS et sessions USSD | À la demande | Protocole de l'agrégateur, à choisir | Le mode dégradé QR reste disponible |

La direction ministérielle compétente est désignée dans la presse récente comme la Direction de l'informatique et de la santé digitale (DISD) ; les documents de 2022 parlent de DIIS. L'intitulé exact est à vérifier. La DISD est l'interlocuteur technique de l'interconnexion avec le DPI, des URI nationales d'identifiants et du guide d'implémentation FHIR : le contrat d'échange avec le DPI est le premier à négocier, avant ceux des laboratoires et des pharmacies, parce que le DPI couvre déjà la plupart des données de soins des établissements publics équipés.

---

## 6. Hébergement et infrastructure

### Options souveraines vérifiées

| Option | Ce qui a été trouvé | Statut pour le projet |
|---|---|---|
| Centre de données national de l'État | En construction dans la zone VITIB de Grand-Bassam ; travaux lancés en décembre 2023 ; achèvement fixé comme jalon à l'horizon 2030 par la stratégie nationale de gouvernance des données | Cible à long terme. Date de mise en service à vérifier |
| Raxio Côte d'Ivoire (CIV1) | Tier III annoncé, neutre vis-à-vis des opérateurs, 800 baies et 3 MW, inauguré en septembre 2024 ; protocole d'accord de juin 2025 avec le ministère de la Transition numérique pour héberger des services publics | Candidat sérieux pour le pilote et un des deux sites |
| ST Digital, Grand-Bassam | Centre Tier III inauguré fin septembre 2025 | Candidat pour le second site |
| PAIX Abidjan, Equinix AB1, STELLARIX, MTN Business, CenterServ | Centres listés à Abidjan, sans tarif public | À consulter par appel d'offres |

Les principaux centres se trouvent dans l'agglomération d'Abidjan et autour de Grand-Bassam. Deux sites distants de quelques kilomètres protègent contre la panne d'un bâtiment, pas contre un événement régional (inondation, coupure électrique étendue). C'est pourquoi la copie de sauvegarde hors ligne doit être plus loin (section 4.9).

### Recommandation

Deux sites actifs dans l'agglomération d'Abidjan, chez deux opérateurs différents et sur deux fournisseurs d'énergie et de fibre distincts : un site principal et un site de secours chaud capable de reprendre toute la charge. La loi n° 2013-450 range les données de santé parmi les données sensibles, soumet les traitements à déclaration préalable ou autorisation de l'ARTCI, et qualifie de « pays tiers » tout État non membre de la CEDEAO. L'hébergement en Côte d'Ivoire évite toute question de transfert, et l'autorisation de l'ARTCI doit être obtenue avant le pilote.

Quand le centre de données national sera opérationnel, il pourra devenir le site principal ; l'architecture ne dépend d'aucun service propre à un hébergeur, ce qui rend ce déménagement possible.

Disponibilité cible : 99,95 % pour le chemin d'urgence (environ 4 heures 23 minutes d'indisponibilité cumulée par an au maximum), 99,9 % pour le reste (environ 8 heures 46 minutes). Le mode dégradé QR couvre les indisponibilités résiduelles et les zones sans réseau.

### Dimensionnement indicatif (hypothèses)

Repères vérifiés : 29 389 150 habitants au recensement de 2021 ; 22 747 908 enrôlés à la CMU au 2 décembre 2025. Les autres valeurs sont des hypothèses de travail.

| Grandeur | Hypothèse cible nationale | Effet |
|---|---|---|
| Patients enregistrés | 30 millions | Index de 30 millions d'identités, environ 60 millions d'identifiants |
| Rencontres par an | 60 millions (2 par patient et par an) | Environ 1,2 milliard de ressources FHIR par an (20 par rencontre) |
| Données structurées | 40 Ko par rencontre | Environ 2,4 To par an hors index, 5 To avec index et répliques locales |
| Documents | 100 Ko en moyenne, 30 millions par an | Environ 3 To par an, triplés par la réplication Ceph |
| Fiches d'urgence | 5 Ko par patient | Environ 150 Go, tient en mémoire |
| Consultations de fiche d'urgence | 100 000 par jour, pic à 10 fois la moyenne | Quelques dizaines de requêtes par seconde au pic : faible pour une base bien indexée |
| Appels API totaux | 2 000 requêtes par seconde au pic | Dimensionnement de la passerelle et du serveur FHIR |
| Journal d'audit | 300 millions de lignes par an | Partitionnement mensuel |

Ordre de grandeur des machines à terme (Hypothèse) : environ 40 serveurs sur le site principal (grappes PostgreSQL, nœuds Kubernetes, Kafka, Ceph, Vigie) et 30 sur le site de secours, plus le stockage de sauvegarde. Au pilote (un CHU, une compagnie du GSPM, le SAMU, une antenne CNTS), une douzaine de machines par site suffit.

### Coût d'infrastructure annuel (hypothèse)

Aucun tarif public de colocation à Abidjan n'a été trouvé. Le seul repère vérifié est le prix d'un serveur dédié d'entrée de gamme chez OVHcloud affiché en FCFA (RISE-S, 50 500 FCFA par mois), dont la page ne précise pas un hébergement en Côte d'Ivoire.

Hypothèse : 80 machines au total à terme. Plancher : 80 × 50 500 × 12 = 48 480 000 FCFA par an, avec des machines d'entrée de gamme, ce qui est irréaliste pour les bases. Plafond : en supposant un coût moyen de 300 000 FCFA par machine et par mois (valeur non vérifiée), 80 × 300 000 × 12 = 288 000 000 FCFA par an. Fourchette « hypothèse » retenue : 50 à 290 millions FCFA par an pour le calcul et le stockage, hors colocation, liaisons réseau entre sites, HSM, agrégateur SMS et USSD, et hors personnel d'exploitation. Les devis des hébergeurs cités remplaceront cette fourchette. Le budget global relève de Samuel.

---

## 7. Module Vigie

Vigie regroupe la surveillance, la détection, la réponse défensive automatique, la gestion des incidents et les rapports. Il s'appuie sur des composants séparés de la production : un attaquant qui prend la main sur un service applicatif ne doit pas pouvoir effacer ses traces dans Vigie.

```mermaid
flowchart LR
    subgraph sources["Sources"]
        H["Agents Wazuh sur les machines"]
        P["Journaux passerelle et pare-feu"]
        K["Journaux Keycloak"]
        AU["Journal d'audit métier"]
        M["Métriques Prometheus"]
    end
    subgraph collecte["Collecte"]
        C["Collecteur Wazuh"]
        O[("OpenSearch, index en ajout seul")]
    end
    subgraph detection["Détection"]
        R1["Règles techniques<br/>intrusion, intégrité, vulnérabilités"]
        R2["Règles d'usage<br/>volumes anormaux, bris de glace répétés,<br/>accès hors garde ou hors zone"]
    end
    subgraph reponse["Réponse"]
        AUTO["Actions automatiques bornées<br/>blocage d'adresse, limitation de débit,<br/>révocation de session"]
        HUM["Astreinte sécurité<br/>validation humaine"]
        INC["Gestion des incidents<br/>registre, chronologie"]
        RAP["Rapports<br/>mensuels, ARTCI, CI-CERT"]
    end
    H --> C
    P --> C
    K --> C
    AU --> C
    M --> R1
    C --> O
    O --> R1
    O --> R2
    R1 --> AUTO
    R2 --> AUTO
    R1 --> HUM
    R2 --> HUM
    AUTO --> INC
    HUM --> INC
    INC --> RAP
```

Les règles d'usage sont propres au projet. Exemples à affiner avec Caporal : un professionnel qui ouvre plus de 30 fiches en une heure hors d'une situation de catastrophe déclarée (Hypothèse de seuil) ; un bris de glace d'un compte qui n'est pas de garde ; des consultations d'un même patient par des structures très éloignées en quelques minutes ; des consultations du dossier d'une personnalité publique.

La réponse automatique est volontairement bornée. Elle peut bloquer une adresse réseau à la passerelle, ralentir un client, révoquer une session ou suspendre un compte individuel pendant 30 minutes (Hypothèse), avec alerte immédiate à l'astreinte. Elle ne peut jamais couper le service urgence pour tous ni suspendre une structure entière : ces décisions restent humaines, parce qu'une fausse alerte pendant une catastrophe coûterait des vies. Un mode « catastrophe » déclaré par la régulation relève les seuils pendant une durée limitée.

Chaque incident est consigné (qui, quoi, quand, actions, décision). Les rapports mensuels vont au comité de pilotage ; les violations de données sont notifiées selon les obligations de la loi n° 2013-450 et les procédures de l'ARTCI et du CI-CERT, à préciser par Caporal. Le patient voit dans son portail la liste des accès à son dossier, ce qui fait de lui un détecteur supplémentaire.

---

## 8. Exigences non fonctionnelles

| Domaine | Exigence | Mesure |
|---|---|---|
| Disponibilité | 99,95 % pour la fiche d'urgence, 99,9 % pour le reste | Sondes externes depuis plusieurs régions et réseaux mobiles |
| Temps de réponse | Fiche d'urgence : moins de 300 ms côté serveur au 95e centile, moins de 3 s de bout en bout en 3G ; recherche de dossier : moins de 1 s serveur ; ouverture d'un document : moins de 3 s | Traces OpenTelemetry ou équivalent, tests de charge avant chaque mise en production |
| Capacité | 30 millions de patients, 2 000 requêtes par seconde au pic, croissance de 20 % par an (Hypothèses) | Essais de charge à deux fois la cible |
| Poids des échanges | Fiche d'urgence sous 10 Ko compressée ; application mobile sous 30 Mo installée (Hypothèse) | Contrôle dans la chaîne de construction |
| Terminaux | Android 8 et plus, 2 Go de mémoire (Hypothèses à confirmer sur le parc des secouristes) ; démarrage à froid sous 3 s | Banc de trois modèles d'entrée de gamme |
| Hors ligne | Lecture du QR d'urgence et journal local sans réseau ; synchronisation au retour du réseau | Tests en mode avion |
| Accessibilité | WCAG 2.1 niveau AA pour le web et le mobile ; contrastes forts pour un usage en plein soleil ; cibles tactiles larges pour des gants | Audit d'accessibilité avec Aya |
| Langues | Français pour toutes les interfaces ; langues nationales (par exemple dioula et baoulé) pour le portail patient, le SMS et une éventuelle version vocale, à valider avec le porteur | Fichiers de traduction séparés du code |
| Sécurité | Second facteur pour tous les professionnels, sessions courtes, mTLS entre services, journal de tous les accès | Détail chez Caporal |
| Conformité | Déclaration ou autorisation ARTCI avant le pilote ; hébergement en Côte d'Ivoire | Dossier juridique |
| Exploitabilité | Tout est décrit en code (infrastructure et configuration), déploiement sans interruption, retour arrière en moins de 10 min | Exercices trimestriels |
| Interopérabilité | FHIR R4 et profils IHE ; terminologies CIM, ATC, LOINC | Tests de conformité du guide d'implémentation |
| Horodatage | Fuseau Africa/Abidjan, horloges synchronisées | Supervision NTP |

---

## 9. Risques techniques

| Risque | Probabilité | Effet | Mesure |
|---|---|---|---|
| Doublons et erreurs d'identité : une fiche d'urgence attachée à la mauvaise personne | Élevée sans identitovigilance | Grave (soin dangereux) | Index patient maître, seuils prudents, cellule d'identitovigilance, affichage de la photo ou de la date de naissance pour confirmation |
| Couverture partielle de l'enrôlement CMU et des cartes distribuées | Certaine au démarrage | Patients introuvables | Recherche secondaire par NNI, identités provisoires sur clé technique, signalement à la CNAM pour enrôlement |
| Chevauchement avec le DPI de la DISD, ou refus de la DISD | Moyenne | Projet perçu comme concurrent, double saisie, blocage institutionnel | Positionnement en couche d'agrégation, aucune saisie clinique dans un établissement équipé du DPI, conception commune des échanges avec la DISD, alignement sur le plan stratégique de santé digitale 2026-2030 |
| DPI sans interface d'échange standard ou hétérogène selon les établissements | Moyenne à élevée | Synthèse incomplète | Médiateur spécifique, lot quotidien en attendant, mention claire des données manquantes sur la fiche |
| Données anciennes ou fausses présentées comme fiables | Moyenne | Grave | Source et date obligatoires, statut déclaratif visible, groupe sanguin jamais suffisant pour transfuser |
| API des partenaires inexistantes, lentes ou non documentées | Élevée | Retard du pilote | Médiateurs, échanges par fichiers en attendant, accords d'échange signés tôt |
| Indisponibilité réseau en zone rurale | Élevée | Pas d'accès à la fiche | QR signé, repli SMS et USSD à évaluer, transmission par la régulation |
| Compétences d'exploitation (Kubernetes, Ceph, PostgreSQL en haute disponibilité) rares localement | Moyenne | Pannes longues | Formation, pilote sur machines virtuelles si besoin, contrat de support local, documentation d'exploitation |
| Deux sites trop proches, événement régional | Faible | Perte des deux sites | Copie hors ligne dans une autre région, exercices de restauration |
| Rançongiciel | Moyenne | Perte de données | Copie hors ligne, comptes de sauvegarde séparés, Vigie |
| Abus d'accès par un professionnel habilité | Moyenne | Atteinte à la vie privée | Journal visible par le patient, règles d'usage Vigie, contrôle des bris de glace |
| Performance de HAPI FHIR à l'échelle nationale | Moyenne | Lenteur du dossier, pas de la fiche d'urgence | Projection séparée pour l'urgence, partitionnement, essais de charge au pilote, alternative prévue |
| Évolutions majeures des briques (HAPI 9, PostgreSQL 19, FHIR R6) | Certaine | Coût de mise à niveau | Rester sur des branches stables, budget de maintenance annuel |
| Abandon d'un projet open source (cas MinIO en 2026) | Faible par brique | Migration forcée | Formats standards (S3, FHIR, SQL), briques portées par des fondations quand c'est possible |
| Énergie et climatisation des centres | Moyenne | Panne de site | Exigences Tier III dans l'appel d'offres, bascule testée |
| Terminaux trop modestes pour Flutter | Faible à moyenne | Lenteur sur le terrain | Banc de mesure au pilote, repli Kotlin |
| Durées de conservation non fixées par un texte | Certaine aujourd'hui | Purge impossible à décider | Conservation longue par défaut, avis juridique demandé |

---

## Décisions associées

- `decisions/D01-decoupage-services.md` : monolithe modulaire et cinq services séparés.
- `decisions/D02-fhir-r4-hapi.md` : FHIR R4 avec HAPI FHIR sur PostgreSQL.
- `decisions/D03-fiche-urgence-mode-degrade.md` : fiche d'urgence précalculée et QR signé.
- `decisions/D04-identifiant-sante-index-maitre.md` : numéro CMU clé principale, NNI clé secondaire, index patient maître.
- `decisions/D05-hebergement-deux-sites.md` : deux sites souverains, Kubernetes pour l'applicatif, bases hors Kubernetes.
- `decisions/D06-stockage-objet-ceph.md` : stockage objet Ceph.

## Sources

Population et identification
- RGPH 2021, résultats définitifs (29 389 150 habitants) : https://news.abidjan.net/articles/710138/resultats-globaux-definitifs-du-rgph-2021-la-population-vivant-habituellement-sur-le-territoire-ivoirien-se-chiffre-a-29-389-150-habitants
- CMU, enrôlés et cartes distribuées (septembre 2025) : https://www.koaci.com/article/2025/09/30/cote-divoire/sante/cote-divoire-cmu-plus-21-millions-de-personnes-enrolees-et-pres-de-10-millions-de-cartes-distribuees-a-fin-septembre-selon-la-cnam_190682.html
- CMU, bilan de décembre 2025 : https://fr.allafrica.com/stories/202512150302.html
- NNI comme référence des démarches : https://www.koaci.com/article/2025/09/10/cote-divoire/societe/cote-divoire-le-numero-national-didentification-nni-servira-de-reference-pour-toutes-les-demarches-administratives-a-venir_190043.html
- NNI, format (documentation tierce) : https://docs.trinsic.id/docs/côte-divoire-nni
- Numéro CMU identifiant de santé unique, décret du 10 juillet 2024 (repris de `.projet/etat-des-lieux.md`) : https://www.aip.ci/cote-divoire-aip-le-numero-dimmatriculation-de-la-cmu-reconnu-desormais-comme-unique-identifiant-de-sante-gouvernement/ et https://www.koaci.com/index.php/article/2024/07/10/cote-divoire/sante/cote-divoire-le-numero-dimmatriculation-de-la-cmu-desormais-utilise-comme-identifiant-de-sante-dans-les-etablissements-publics-et-prives_179335.html

DPI et DISD (repris de `.projet/etat-des-lieux.md`)
- DPI dans 258 établissements, DISD : https://digitalmag.ci/sante-numerique-vers-une-interoperabilite-dans-le-systeme-de-sante-en-cote-divoire/ et https://www.sikafinance.com/marches/cote-divoire-sante-le-dossier-patient-informatise-interconnecte-258-hopitaux_64481

Réglementation
- Loi n° 2013-450 : https://www.afapdp.org/wp-content/uploads/2018/05/Cote-Ivoire-LOI-SUR-LA-PROTECTION-DES-DONNEES-A-CARACTERE-PERSONNEL.pdf
- Loi portant réforme hospitalière : https://www.assnat.ci/IMG/pdf/loi_reforme_hospitaliere.pdf
- Biologie médicale, archivage renvoyé à un décret : https://loidici.biz/?p=79307

Hébergement
- Centre de données national : https://fr.allafrica.com/stories/202312150416.html et https://cioafrica.co/cote-divoire-to-build-its-first-state-owned-data-centre/
- Raxio CIV1 : https://capacitymedia.com/article/raxio-ivory-coast et https://developingtelecoms.com/telecom-technology/data-centres-networks/18633-raxio-data-centres-to-host-public-services-in-cote-d-ivoire.html
- ST Digital : https://www.financialafrik.com/2025/09/30/cote-divoire-st-digital-inaugure-un-data-center-de-nouvelle-generation-a-grand-bassam/
- Centres d'Abidjan : https://www.datacentermap.com/ivory-coast/abidjan/
- Repère de prix serveur dédié : https://www.ovhcloud.com/fr-sn/bare-metal/prices/
- Couverture mobile : https://ecofinagency.com/telecom/2402-46441-cote-d-ivoire-s-telecom-operators-to-expand-network-with-240-new-sites

Partenaires
- CNTS, applications 2025 : https://www.koaci.com/article/2025/09/02/cote-divoire/sante/cote-divoire-le-cnts-ci-digitalise-le-don-de-sang-avec-deux-applications-revolutionnaires_189839.html
- DHIS2 national : https://www.measureevaluation.org/resources/publications/fs-19-380
- DHIS2 versions : https://community.dhis2.org/t/dhis2-patch-release-v42-6-is-now-available/76334 et https://community.dhis2.org/c/announcements/22
- OpenCR, SantéMPI, OpenHIM : https://wiki.ohie.org/x/WIEtAg

Versions logicielles
- PostgreSQL 18.7 : https://www.postgresql.org/docs/release/18.7.0/
- pgBackRest 2.60.0 : https://pgbackrest.org/news.html
- HAPI FHIR : https://github.com/hapifhir/hapi-fhir/releases
- FHIR R6 en vote : https://hl7.org/fhir/6.0.0-ballot3/ballot-intro.html
- Keycloak 26.8.2 : https://www.keycloak.org/2026/11/keycloak-2682-released
- Apache APISIX : https://apisix.apache.org/blog/2026/08/20/release-apache-apisix-3.18.0/ et https://endoflife.date/apisix
- Apache Kafka : https://kafka.apache.org/blog/2026/09/29/apache-kafka-4.2.2-release-announcement/
- Ceph Tentacle : https://docs.ceph.com/en/latest/releases/tentacle
- MinIO archivé : https://www.infoq.com/news/2025/12/minio-s3-api-alternatives
- Kubernetes 1.35 : https://kubernetes.io/releases/1.35
- OpenSearch 3.6 LTS : https://www.linuxfoundation.org/press/opensearch-software-foundation-strengthens-enterprise-readiness-with-new-long-term-support-versions
- Wazuh 4.14.10 : https://documentation.wazuh.com/4.14/release-notes/release-4-14-10.html
- Flutter 3.50 : https://docs.flutter.dev/release/whats-new
- React 19.3 : https://react.dev/blog/2026/09/09/react-19-3
