# Revue de sécurité indépendante de la conception : « Carnet Vital CI »

Agent : security-reviewer (méthode ECC v2.2.3, appliquée sans le plugin). Date : 30 novembre 2026.
Matière revue : `.equipe/securite/menaces.md` (v0.1), `.equipe/securite/dispositif.md` (v0.1), `.equipe/architecture.md` (T02 : sections 1, 2, 4.7 à 4.11, 5 et 7 surtout).

## Portée et limites

- Il s'agit d'une **revue de conception**. Il n'existe ni code, ni dépôt applicatif, ni configuration. Les étapes outillées de la méthode ECC (`npm audit`, `eslint-plugin-security`, recherche de secrets dans le code) sont **sans objet** et n'ont pas été lancées. Elles sont reportées en exigences de la chaîne d'intégration (section 6).
- Aucun secret, aucune clé, aucun identifiant réel n'a été trouvé dans les trois documents.
- Les références OWASP citées sont celles de l'**OWASP API Security Top 10, édition 2023** (https://owasp.org/API-Security/editions/2023/en/0x11-t10/), de l'OWASP Top 10 web et d'ASVS/MASVS, déjà retenus par le dispositif. La vérification en ligne a échoué, car owasp.org n'est pas joignable depuis l'environnement de travail (nom de domaine non résolu). Les intitulés API1 à API10 ci-dessous viennent donc de la connaissance de l'édition 2023 et doivent être relus sur la page citée avant la remise.
- Les gravités suivent l'échelle ECC (CRITIQUE, ÉLEVÉE, MOYENNE, FAIBLE), recoupée avec l'échelle de `menaces.md` : est critique ce qui peut tuer ou exposer une grande partie de la population.

## 1. Synthèse

| Gravité | Nombre | Constats |
|---|---|---|
| CRITIQUE | 4 | R01 clé QR hebdomadaire partagée ; R02 bus d'événements sans contrôle d'intégrité vers la fiche d'urgence ; R03 corrections DPI qui contournent la double validation ; R04 repli USSD/SMS tel que décrit |
| ÉLEVÉE | 9 | R05 API FHIR exposée sans restriction de fonctions (API3, API5) ; R06 lecture de la fiche par secouriste non liée à une intervention (API1, API6) ; R07 rattachement du compte patient au numéro CMU ; R08 Vigie, cible et arme ; R09 rotation et garde des clés ; R10 accès régulation SAMU/GSPM ; R11 fusions automatiques d'identités ; R12 SSRF et XXE dans les médiateurs (API7, API10) ; R13 chaîne d'approvisionnement mobile et correctifs urgents |
| MOYENNE | 7 | R14 identifiant dans l'URL ; R15 route directe passerelle vers service identité ; R16 incohérences entre documents ; R17 horodatage hors ligne ; R18 notifications au patient ; R19 rejeu d'ordonnance QR ; R20 consommation de ressources et fraude SMS (API4) |
| FAIBLE | 3 | R21 inventaire d'API (API9) ; R22 entrepôt et petits effectifs ; R23 épinglage de certificat sans plan de rotation |

**Verdict** : la conception est sérieuse et au-dessus de la moyenne pour un projet à ce stade. Elle comporte un modèle STRIDE par frontière, vingt-deux scénarios d'abus ancrés dans le terrain, un bris de glace complet, un masquage des données ultra sensibles, un journal chaîné, des sauvegardes 3-2-1 et une réponse automatique bornée. **Elle ne peut pas être figée en l'état.** Le mode dégradé (QR, USSD, SMS) et le chemin d'écriture vers la fiche d'urgence (bus, DPI) ont été conçus dans `architecture.md` après `menaces.md`. Ils réintroduisent des risques que le modèle de menaces croyait traités. La reprise du modèle de menaces sur l'architecture validée (exigence bloquante de la phase de conception, `dispositif.md` §18) doit d'abord traiter R01 à R04.

## 2. Surface d'attaque

| Point d'entrée | Exposé à | Données en jeu | Constats |
|---|---|---|---|
| Application web (React) via pare-feu applicatif et passerelle APISIX | Internet, postes des structures sans DPI | Dossier, fiche, écriture clinique | R05, R14 |
| Application mobile secouristes (Flutter, hors ligne partiel) | Vol du terminal, rétro-ingénierie | Clé QR de la semaine, cache, journal local, jeton de garde | R01, R06, R13, R17, R23 |
| Portail et application patient (Android, iOS, web) | Internet, hameçonnage, échange de carte SIM | Dossier complet du patient, consentements | R07, R18 |
| QR code d'urgence (autocollant, application, support d'enrôlement) | Tout porteur d'un lecteur, durée de vie de plusieurs années | Fiche minimale chiffrée et signée | R01 |
| Passerelle USSD/SMS et agrégateur des opérateurs | Opérateurs, agrégateur, réseau GSM | Identifiant, code personnel, alertes vitales | R04, R20 |
| API de régulation SAMU/GSPM | Systèmes de régulation | Toute fiche d'urgence | R10 |
| Service interconnexions (médiateurs FHIR, HL7 v2, fichiers) | DPI de 258 établissements, CNAM, ONECI, CNTS, laboratoires, pharmacies, cliniques privées | Écriture clinique, identité, groupage | R02, R03, R12 |
| Bus Kafka | Services internes, médiateurs | Événements cliniques pseudonymisés | R02 |
| Service identité et index patient maître | Passerelle (route directe), médiateurs | Identité, correspondance CMU, NNI et pseudonyme | R11, R15 |
| Interfaces d'administration (Keycloak, APISIX, HAPI, Kafka, Ceph, OpenSearch, Wazuh) | Administrateurs, bastion | Tout | R05, R08 |
| Vigie (Wazuh, OpenSearch, réponse automatique) | Agents à privilèges sur chaque machine | Journaux contenant des données de santé ; pouvoir de suspendre des comptes | R08 |
| Chaîne de construction (dépôts, pub.dev, Maven, images, signature Play) | Développeurs, prestataires | Code de tout le système | R13 |
| Entrepôt anonymisé vers DHIS2 | Chercheurs, DHIS2 | Agrégats | R22 |

## 3. Ce que le dossier couvre déjà bien

À conserver tel quel. Ces points ont été vérifiés contre les catégories ECC.

1. **Contrôle d'accès objet par objet (OWASP API1, Broken Access)** : rôle, contexte de soin et relation thérapeutique contrôlés côté serveur (`dispositif.md` §5) ; recherche par identifiant exact seulement (S04) ; tests automatisés de chaque refus attendu (§18).
2. **Authentification (API2, Broken Auth)** : FIDO2 ou carte en cible, OTP SMS en dernier recours, OAuth 2.1, jetons de quelques minutes liés au client (mTLS ou DPoP), comptes génériques interdits, suspension à 90 jours.
3. **Bris de glace** : huit étapes, réauthentification, durée et périmètre bornés, revue sous 72 heures, notification au patient. C'est le meilleur élément du dossier.
4. **Données sensibles (OWASP A02/A04 et Sensitive Data)** : masquage par défaut étendu aux déductions (antirétroviraux, libellés de service), chiffrement par champ avec clés par catégorie, administrateurs sans données en clair.
5. **Intégrité clinique** : versions sans suppression physique, double validation du retrait d'allergie (S01), statut « déclaratif » ou « confirmé » du groupe sanguin, blocage sur discordance (S02), source et date affichées (H5).
6. **Journalisation (OWASP A09)** : journal en ajout seul, chaîné, empreinte scellée hors plateforme, visible par le patient, règles de détection chiffrées pour chaque scénario.
7. **Interconnexions de l'État** : les sept exigences de `menaces.md` §6 (privilège minimal, lecture seule par défaut, données entrantes non fiables, coupure testée) sont justes et vérifiables.
8. **Résilience** : 3-2-1 avec copie hors ligne et hors région, restauration trimestrielle, réponse automatique qui ne peut jamais couper l'urgence pour tous.
9. **Chaîne d'approvisionnement (S06, §13)** : SBOM, signatures, dépendances figées, revue à deux, pas d'accès des développeurs à la production. La base est bonne, à compléter (R13).
10. **Gouvernance** : RSSI indépendant du développement, DPO distinct, comité d'éthique saisi des règles de détection qui surveillent les agents.

## 4. Constats

Format ECC pour chaque constat : localisation, problème, scénario, impact, correction.

### CRITIQUE

#### R01. QR d'urgence chiffré avec une clé hebdomadaire symétrique partagée par tous les terminaux

- **Localisation** : `architecture.md` §2 (étape 0, « clé de déchiffrement des QR de la semaine téléchargée sur l'appareil ») et « Comportement sans réseau » point 1 ; §4.8 (« hebdomadaire pour les clés des QR ») ; §4.1 (clés de QR dans la base urgence).
- **Problème** : la confidentialité de toutes les fiches imprimées repose sur un secret présent en clair dans la mémoire de milliers de téléphones Android d'entrée de gamme. La rotation hebdomadaire ne protège pas un texte chiffré **statique** : un autocollant imprimé reste lisible par quiconque obtient un jour la clé de sa semaine. La conception est aussi incohérente. Soit les terminaux gardent toutes les clés passées, et un seul terminal compromis ouvre tous les QR jamais émis. Soit ils ne les gardent pas, et les autocollants deviennent illisibles au bout d'une semaine, ce qui oblige à réimprimer toute la population chaque semaine. La règle « perd sa clé après 72 heures sans synchronisation » est appliquée par le client lui-même, donc contournable sur un terminal rooté ou une application modifiée.
- **Scénario** : un téléphone de secouriste est volé, rooté, ou l'application Flutter est extraite et instrumentée (Frida). La clé de la semaine, ou l'historique des clés, est publiée. Tout QR photographié (autocollant sur une carte, dans un portefeuille, sur un casque de moto) devient lisible par un employeur, un assureur ou un voisin : traitements en cours, maladies chroniques. Les antiépileptiques, l'insuline ou un traitement révélateur se lisent en clair.
- **Impact** : divulgation à l'échelle de la population (critère « critique » de `menaces.md`). Cela contredit S21, qui prévoyait un « identifiant opaque » sans donnée médicale.
- **Correction** :
  1. Revenir à S21 par défaut : le QR porte un **jeton opaque aléatoire** (au moins 128 bits, révocable) et une **signature** (Ed25519 ou ECDSA P-256, avec identifiant de clé et date). La fiche se lit en ligne, ou dans le cache de l'événement déclaré.
  2. Si une fiche hors ligne est indispensable, la limiter à ce que le patient et le comité d'éthique acceptent de voir **lisible sans clé**, ou à des codes d'alerte non nominatifs (« ALLERGIE GRAVE : PÉNICILLINE », « ANTICOAGULANT »). C'est le modèle du bracelet médical, assumé comme public.
  3. Si l'on maintient un contenu chiffré : chiffrement d'enveloppe par **génération** de QR (clé longue durée, identifiant de clé dans le QR), clé de déchiffrement **non exportable**, tenue dans le TEE ou StrongBox, et délivrée seulement après attestation du terminal (Play Integrity ou Key Attestation). Chaque déchiffrement exige une présence biométrique. Dans ce schéma, la compromission d'un terminal doit être considérée comme exposant toute la cohorte de cette génération : le documenter comme risque résiduel accepté par le comité de pilotage.
  4. Séparer la clé de signature (HSM, jamais sur les terminaux) de toute clé de déchiffrement. Publier la liste de révocation des jetons et des clés.

#### R02. Bus Kafka : chemin d'écriture vers la fiche d'urgence sans contrôle d'intégrité ni d'origine

- **Localisation** : `architecture.md` §1 (`INT --> BUS`, `BUS --> URG`, `BUS --> AUD`, `BUS --> EDW`) ; §4.3 (fiche « recalculée à chaque événement clinique »).
- **Problème** : la fiche d'urgence est une projection recalculée à partir des événements du bus. Rien ne précise qui a le droit de produire sur quel sujet (ACL Kafka), l'authentification des producteurs, la signature des événements, ni le registre de schémas. Le médiateur d'interconnexion, qui traite des données venues de 258 établissements et de partenaires privés, écrit directement sur le bus. Les contrôles applicatifs de S01 (rôle clinique, motif, double validation du retrait d'allergie) s'appliquent à l'interface, pas à ce chemin.
- **Scénario** : un médiateur compromis (S14) ou un compte de service mal cloisonné publie un événement `AllergyIntolerance` au statut `entered-in-error` pour un pseudonyme. Le service urgence recalcule la projection, et l'allergie disparaît de la fiche sans double validation ni notification au patient. Autre cas : un producteur publie sur le sujet lu par l'audit et noie le journal de fausses entrées.
- **Impact** : mort possible (S01), contournement de l'audit.
- **Correction** : mTLS avec identité par producteur ; ACL Kafka par sujet (un producteur, un sujet, en écriture seule) ; registre de schémas en mode strict ; événements signés par le service émetteur et vérifiés par le consommateur ; le service urgence **rejoue les règles S01** (rétrogradation ou retrait d'allergie mis en attente de double validation, quelle que soit la source) ; sujets d'audit non accessibles aux producteurs métier ; alerte Vigie sur tout producteur inconnu.

#### R03. Les corrections venues du DPI contournent la double validation de S01

- **Localisation** : `dispositif.md` §12 (« une donnée corrigée dans le DPI est corrigée dans la plateforme par le même flux, sans saisie parallèle ») face à `menaces.md` S01 (« une suppression d'allergie passe par une double validation »).
- **Problème** : les deux règles se contredisent. Le DPI est utilisé par 258 établissements, avec des comptes dont la plateforme ne contrôle ni la force d'authentification ni les habilitations. Toute personne qui a un accès en écriture au DPI d'un établissement peut retirer une allergie de la fiche nationale.
- **Scénario** : un agent d'un établissement A, ou un attaquant qui a pris pied dans le DPI d'un établissement à la sécurité faible, « corrige » l'allergie d'un patient suivi dans un établissement B. La fiche nationale suit.
- **Impact** : critique (S01), et propagation latérale entre établissements, que `dispositif.md` §12 interdit pourtant.
- **Correction** : un établissement ne peut modifier ou retirer que les données **dont il est la source** (Provenance) ; tout retrait ou toute rétrogradation d'une donnée de la fiche d'urgence venant d'une autre source passe par la double validation et la notification au patient ; l'auteur nominatif de la correction (pas seulement l'établissement) est exigé dans le flux ; un quota de corrections par établissement et par heure est contrôlé par la Vigie.

#### R04. Repli USSD/SMS : code personnel exposé et données de santé chez des tiers

- **Localisation** : `architecture.md` §2 (« le secouriste compose un code avec l'identifiant et son code personnel, la plateforme répond par SMS avec les seules alertes vitales »), §5 (opérateurs) ; `dispositif.md` §11, dernier point.
- **Problème** : la chaîne USSD est visible en clair par l'opérateur, par l'agrégateur, dans leurs journaux et dans l'historique d'appels du téléphone. Un **code personnel statique** saisi en USSD est donc un secret partagé avec des tiers non maîtrisés : c'est une authentification par mot de passe en clair. La réponse SMS est stockée chez l'opérateur et sur le téléphone, s'affiche dans les aperçus de l'écran verrouillé, et reste exposée à l'échange de carte SIM et à l'interception sur le réseau GSM. L'agrégateur devient un sous-traitant de données de santé, peut-être hébergé hors de Côte d'Ivoire, ce qui contredit le principe 6. L'identifiant CMU peut être devinable, d'où un risque d'énumération par USSD.
- **Scénario** : un employé de l'agrégateur relève dans les journaux les couples identifiant de secouriste et code, puis interroge par USSD des numéros CMU successifs depuis une carte SIM quelconque, ou depuis la SIM d'un secouriste obtenue par échange frauduleux.
- **Impact** : prise de contrôle de comptes de secours et consultation de fiches à grande échelle, par un canal peu surveillé.
- **Correction** : ne retenir ce canal qu'après refonte et avis de l'ARTCI. La requête n'est acceptée que depuis un MSISDN enrôlé, rattaché à un terminal géré. Pas de code statique : un code à usage unique (TOTP) généré par l'application, ou par une carte de codes pour les terminaux sans données. La réponse ne contient ni nom ni identifiant : seulement des codes d'alerte standardisés et une référence courte. Plafond par MSISDN et par heure. Alertes Vigie sur les séquences de numéros CMU. Contrat avec l'agrégateur : hébergement en Côte d'Ivoire, conservation minimale, clause de confidentialité. Pas de SMS en « flash » ou en aperçu.

### ÉLEVÉE

#### R05. API FHIR (HAPI) : propriétés et fonctions dangereuses exposées par défaut (OWASP API3 et API5)

- **Localisation** : `architecture.md` §1 (passerelle vers `DOS`, serveur HAPI), §4.5.
- **Problème** : HAPI FHIR expose par défaut des opérations puissantes (`$everything`, recherche chaînée, `_include` et `_revinclude`, `_history`, export de masse, `$meta`, `Subscription`, transactions `Bundle`, interface de test) et renvoie des ressources entières. Le masquage des données ultra sensibles est décrit au niveau métier, mais rien n'impose qu'il soit fait **côté serveur, propriété par propriété** (API3 : autorisation au niveau des propriétés). Les consoles d'administration de Keycloak, APISIX, HAPI, Kafka, Ceph et OpenSearch ne figurent pas dans l'inventaire des surfaces (API5 : autorisation au niveau des fonctions). L'API d'administration d'APISIX, protégée par une clé, ne doit jamais être joignable depuis l'extérieur.
- **Scénario** : un médecin légitime appelle `Patient/$everything` ou une recherche `MedicationStatement?_include=*`, et reçoit les antirétroviraux masqués à l'écran mais présents dans le JSON.
- **Correction** : liste blanche d'opérations FHIR par rôle à la passerelle et dans un intercepteur HAPI ; désactivation d'export de masse, `$everything`, `_history`, `Subscription` et de l'interface de test en production ; filtrage des étiquettes de sécurité (`meta.security`) côté serveur avant sérialisation ; consoles d'administration seulement depuis le bastion ; tests automatisés « une donnée masquée n'apparaît dans aucune réponse brute ».

#### R06. Fiche d'urgence lisible par tout secouriste pour tout patient (API1 et API6)

- **Localisation** : `architecture.md` §2 (étapes 3 et 5 : motif « secours en cours » ; bris de glace avec motif saisi localement) ; `dispositif.md` §6.
- **Problème** : pour un secouriste, le contexte de soin est déclaratif. Avec 30 lectures par heure avant alerte, des milliers de comptes de secours suffisent à aspirer une part importante des fiches. La numérotation CMU, si elle est séquentielle ou structurée, facilite l'énumération. Le flux métier « bris de glace » est un flux sensible à protéger contre l'automatisation (API6).
- **Correction** : exiger le **numéro d'intervention vérifié par le serveur** auprès de la régulation, quand il existe ; sinon un plafond très bas (par exemple 5 fiches par garde sans intervention), puis une escalade. Faire la différence entre la preuve de possession (scan de la carte ou du QR, plafond normal) et le numéro saisi au clavier (plafond bas, revue systématique). Contrôler la cohérence géographique entre le terminal et l'intervention. Préciser que le motif saisi hors ligne n'ouvre que la lecture du QR, jamais l'API.

#### R07. Rattachement du compte patient à son dossier non spécifié

- **Localisation** : `dispositif.md` §7 et S16 ; `architecture.md` §1 (portail patient).
- **Problème** : le dossier décrit l'authentification du patient, mais pas la **preuve initiale** qu'il est le titulaire du numéro CMU. Si l'enrôlement repose sur « numéro CMU et OTP envoyé au téléphone saisi », n'importe qui qui connaît un numéro CMU (imprimé sur la carte, photocopié à chaque guichet) peut ouvrir le compte et lire le dossier complet. Les données ultra sensibles sont visibles par le titulaire du compte.
- **Correction** : rattachement initial seulement par un canal de confiance (guichet avec la CNI ou la carte CMU, numéro de téléphone déjà connu de la CNAM, ou code d'activation remis en main propre). Délai de carence avant tout accès aux données ultra sensibles après le rattachement ou un changement de téléphone. Notification sur l'ancien canal. Un seul compte actif par dossier ; les comptes de tutelle et de délégation sont tracés.

#### R08. La Vigie est à la fois une cible et une arme

- **Localisation** : `architecture.md` §7 ; `dispositif.md` §10.
- **Problème** :
  1. Le gestionnaire Wazuh pilote des agents qui ont des privilèges élevés sur chaque machine, avec une « réponse active » possible. Le compromettre revient à exécuter des commandes partout.
  2. OpenSearch indexe le journal d'audit métier, qui contient des données de santé (`dispositif.md` §10). Le contrôle d'accès, le chiffrement et la pseudonymisation de cet index ne sont pas précisés.
  3. La suspension automatique de comptes pendant 30 minutes peut être déclenchée volontairement par un attaquant, qui fabrique le motif (par exemple de nombreux échecs de connexion) pour verrouiller les urgentistes de garde pendant un événement.
  4. Le « mode catastrophe » déclaré par la régulation relève les seuils. Un initié peut donc aveugler la détection.
- **Correction** : gestionnaire Wazuh sur un réseau d'administration isolé, réponse active limitée à la passerelle et à l'IAM, sans commande sur les hôtes ; OpenSearch avec contrôle d'accès par rôle, index d'audit pseudonymisés, chiffrement et accès journalisé ; pas de verrouillage de compte sur échecs d'authentification pour les rôles d'urgence de garde (limitation de débit par source à la place) ; mode catastrophe déclaré à deux personnes (régulation et astreinte sécurité), limité dans le temps et dans l'espace, et lui-même alerté.

#### R09. Rotation, garde et versionnement des clés

- **Localisation** : `architecture.md` §4.2 et §4.8 (coffre logiciel au pilote, rotation annuelle, hypothèse) ; `dispositif.md` §9 (« rotation planifiée »).
- **Problème** : le pilote traite des **données réelles** avec la clé de correspondance identité et pseudonyme dans un coffre logiciel. Aucun procédé de rotation n'est décrit : versionnement des clés, rechiffrement progressif, clé de chiffrement des données (DEK) enveloppée par une clé maîtresse (KEK), révocation après compromission, rotation des clés HMAC d'index aveugle (qui oblige à recalculer tout l'index), rotation des certificats mTLS des partenaires, durée de vie des clés de signature des résultats de laboratoire et vérification des anciennes signatures.
- **Correction** : HSM, ou au minimum un coffre adossé à un HSM, **dès le pilote**, pour la KEK et la clé de correspondance ; chiffrement d'enveloppe avec identifiant de version dans chaque champ chiffré ; procédure de rotation et de rechiffrement testée avant le pilote ; procédure de **rotation d'urgence** en moins de 24 heures pour toute clé soupçonnée ; certificats partenaires de 90 jours au plus, renouvelés automatiquement (ACME interne ou EST) ; registre des clés (usage, propriétaire, date d'expiration) revu chaque trimestre.

#### R10. API de régulation SAMU et GSPM : un compte de service qui lit toutes les fiches

- **Localisation** : `architecture.md` §2 (« la régulation peut pousser la fiche vers l'appareil de l'équipe ») et §5 (SAMU et GSPM).
- **Problème** : un système de régulation qui appelle l'API du service urgence avec un compte de service peut lire n'importe quelle fiche, sans identité de l'opérateur ni limite. Le poussage vers un terminal crée aussi un flux sortant dont le destinataire doit être vérifié.
- **Correction** : appel avec l'identité nominative du régulateur (échange de jeton, OAuth Token Exchange), en plus du compte de service ; numéro d'intervention obligatoire et journalisé ; poussage seulement vers un terminal enrôlé et affecté à l'équipe engagée ; plafond par régulateur et alerte Vigie.

#### R11. Fusions automatiques d'identités : un vecteur de substitution de dossier

- **Localisation** : `architecture.md` §4.7 (« au-dessus d'un seuil haut et avec un identifiant officiel commun, la liaison est automatique ») ; `menaces.md` S15.
- **Problème** : un attaquant qui contrôle les données d'enrôlement (agent d'accueil, flux d'un établissement) peut provoquer une liaison automatique avec la victime : la fiche d'urgence est recalculée et mélange les données (groupe sanguin, allergies). L'inverse est possible aussi : une défusion qui fait disparaître des allergies.
- **Correction** : aucune fusion automatique ne modifie la fiche d'urgence sans validation humaine ; après fusion, les éléments de sécurité de la fiche (groupe sanguin, allergies graves) sont marqués « à vérifier » jusqu'à revue ; alerte au patient ; quota de fusions par agent et par établissement ; journal des fusions dans le journal chaîné.

#### R12. Médiateurs d'interconnexion : SSRF, XXE et désérialisation (API7, API10, OWASP A04 et A08)

- **Localisation** : `architecture.md` §5 (HL7 v2 ORU converti, fichiers, FHIR `DocumentReference`, médiateur propre au format du DPI).
- **Problème** : les références FHIR absolues, les `Attachment.url`, les `DocumentReference` et les `Subscription` poussent un serveur à aller chercher une URL fournie par un tiers (SSRF vers les services internes, le stockage Ceph ou les métadonnées). Les échanges XML (CDA, FHIR XML, certains DPI) exposent à XXE. Les médiateurs Java et Kafka exposent à la désérialisation non sûre. Les fichiers déposés sont traités dans S20, mais pas les messages.
- **Correction** : pas de téléchargement d'URL fournie par un partenaire ; les pièces sont jointes en ligne ou par référence interne, sinon par une liste blanche de domaines avec un proxy de sortie. JSON seulement quand c'est possible ; parseurs XML sans DTD ni entités externes. Aucune désérialisation native Java ; schémas stricts. Médiateurs dans des conteneurs sans route vers les bases et avec sortie réseau fermée par défaut. Taille maximale des messages.

#### R13. Chaîne d'approvisionnement : angles morts mobiles et correctifs urgents

- **Localisation** : `menaces.md` S06 ; `dispositif.md` §13 ; `architecture.md` §3 (règle « jamais une version majeure de moins de trois mois »).
- **Problème** : la base est bonne, mais il manque :
  1. les dépendances Flutter (pub.dev) et les greffons natifs Android, absents de l'analyse ;
  2. la **garde de la clé de signature de l'application** (signature Google Play ou clé propre) et celle de la clé de signature des QR ;
  3. la solution de gestion de flotte (MDM), qui a un pouvoir total sur les terminaux et constitue elle-même une chaîne d'approvisionnement ;
  4. la confusion de dépendances (dépôts Maven et pub internes) ;
  5. l'isolement des exécuteurs de la chaîne d'intégration ;
  6. un **délai de correctif de sécurité**. La règle des trois mois vise les versions majeures, mais rien ne fixe le délai d'application d'un correctif critique (Keycloak, APISIX, HAPI, Wazuh et OpenSearch en ont régulièrement) ;
  7. la provenance vérifiable (attestations SLSA) des images et des artefacts.
- **Correction** : voir exigences EX-27 à EX-31.

### MOYENNE

#### R14. Identifiant de santé dans l'URL

`GET /urgence/fiche?identifiant=...` (`architecture.md` §2, étape 3) écrit le numéro CMU dans les journaux de la passerelle, du pare-feu applicatif, des mandataires et de la supervision. Ces journaux partent dans OpenSearch. **Correction** : `POST` avec l'identifiant dans le corps, ou jeton opaque issu du scan ; masquage des paramètres dans tous les journaux techniques ; test « aucun numéro CMU ni NNI dans les journaux techniques ».

#### R15. Route directe de la passerelle vers le service identité

Le schéma (`GW --> IDN`) expose l'index patient maître aux canaux externes. Une recherche d'identité est un **oracle** : elle révèle si une personne existe dans le système et ses données d'état civil. **Correction** : le service identité n'est appelé que par les services internes ; les recherches démographiques (PDQm) passent par des profils restreints, avec un résultat minimal et un plafond par compte (S18).

#### R16. Incohérences entre les documents

| Sujet | `menaces.md` et `dispositif.md` | `architecture.md` | À trancher |
|---|---|---|---|
| Contenu du QR | Identifiant opaque, aucune donnée médicale (S21) | Fiche minimale chiffrée | R01 |
| Champs chiffrés | CMU et NNI chiffrés, empreinte à clé pour la recherche (§9) | NNI et téléphone ; le CMU n'est pas cité | Chiffrer le CMU, ou motiver l'exception |
| HSM | Clés maîtresses en HSM (§9) | Coffre logiciel au pilote | R09 |
| Correction depuis le DPI | Double validation du retrait d'allergie (S01) | Corrigé par le même flux | R03 |
| Journal hors ligne | Non traité | Journal local chiffré, horodatage du terminal | R17 |
| Agrégateur SMS | Hébergement en Côte d'Ivoire pour tout | Non précisé | R04 |

#### R17. Horodatage et intégrité des accès hors ligne

Les accès hors ligne sont horodatés par le terminal et transmis plus tard. Un terminal manipulé peut antidater, ou ne jamais transmettre. **Correction** : entrées locales chaînées et signées par une clé du Keystore attestée ; compteur monotone ; écart d'horloge signalé à la synchronisation ; un terminal qui ne synchronise pas est révoqué côté serveur (jetons, clés), pas seulement côté client.

#### R18. Notifications au patient qui révèlent des soins

La notification d'un bris de glace ou d'un accès par SMS révèle une prise en charge (urgence, service) à quiconque partage le téléphone, ce qui est fréquent dans un foyer. **Correction** : message neutre (« nouvel accès à votre carnet, consultez le portail ») ; aucun libellé de service ou de motif dans le SMS ; le patient choisit le canal.

#### R19. Ordonnance papier avec QR signé : rejeu

`architecture.md` §5 (pharmacies hors ligne) : une ordonnance signée peut être délivrée plusieurs fois dans des officines différentes, car la dispensation est saisie plus tard. **Correction** : nonce à usage unique par ligne ; rapprochement à la synchronisation et alerte sur double délivrance (psychotropes et stupéfiants en priorité).

#### R20. Consommation de ressources et fraude SMS (API4)

La limitation de débit est prévue (S07), mais rien ne couvre : les recherches FHIR coûteuses (chaînées, sans pagination bornée) ; la **fraude au pompage SMS** (déclenchement massif d'OTP vers des numéros surtaxés, aux frais du projet) ; les quotas vers l'ONECI et la CNAM, qu'un attaquant peut épuiser pour bloquer l'enrôlement. **Correction** : plafonds de coût par requête FHIR ; OTP limités par numéro, par préfixe et par heure, avec liste blanche des préfixes ivoiriens ; budget SMS sous alerte ; quotas partenaires répartis par client.

### FAIBLE

#### R21. Inventaire des API (API9)

Médiateurs propres à chaque partenaire, versions FHIR, environnements de test et API de régulation : sans inventaire, des points d'entrée anciens restent ouverts. **Correction** : catalogue des API (OpenAPI et CapabilityStatement) tenu dans la passerelle ; tout point d'entrée absent du catalogue est refusé ; retrait daté des anciennes versions.

#### R22. Entrepôt anonymisé et petits effectifs

Le k-anonymat est prévu (§4.11), mais les envois vers DHIS2 par district et par pathologie rare (drépanocytose dans une petite localité, VIH par établissement) restent réidentifiants. **Correction** : seuil minimal d'effectif appliqué aussi aux envois DHIS2 ; suppression des petites cellules ; revue par le comité d'éthique des indicateurs portant sur des catégories ultra sensibles.

#### R23. Épinglage de certificat sans plan de rotation

L'épinglage (`dispositif.md` §9 et §11) peut rendre inutilisable toute la flotte en cas de changement de certificat. **Correction** : épingler la clé publique de l'autorité intermédiaire, avec au moins une clé de secours ; procédure de rotation testée avant la mise en production.

## 5. Grille OWASP API Security Top 10 (2023)

| Catégorie | Couverture actuelle | Écart | Constat |
|---|---|---|---|
| API1 Autorisation au niveau des objets | Bonne (S04, §5) | Secouristes et régulation trop larges | R06, R10 |
| API2 Authentification | Bonne pour les professionnels | Patient (rattachement), USSD | R04, R07 |
| API3 Autorisation au niveau des propriétés | Masquage métier seulement | Filtrage serveur des ressources FHIR | R05 |
| API4 Consommation de ressources | Limitation de débit générale | Coût FHIR, pompage SMS, quotas partenaires | R20 |
| API5 Autorisation au niveau des fonctions | Rôles définis | Opérations FHIR et consoles d'administration | R05 |
| API6 Flux métier sensibles | Bris de glace bien encadré | Énumération par secouriste, fusions, changement de téléphone | R06, R07, R11 |
| API7 SSRF | Absent | Références et pièces jointes FHIR | R12 |
| API8 Mauvaise configuration | ASVS et en-têtes cités | Valeurs par défaut de HAPI, APISIX et Keycloak | R05 |
| API9 Gestion de l'inventaire | Absent | Catalogue des API | R21 |
| API10 Consommation non sûre des API | Bonne (§6 point 4) | Bus et corrections du DPI | R02, R03, R12 |

## 6. Exigences de sécurité vérifiables pour le cahier des charges

Chaque exigence porte un moyen de vérification. B : bloquante avant le pilote.

**Mode dégradé et QR**

- EX-01 (B). Le QR d'urgence ne contient aucune donnée de santé lisible ou déchiffrable avec une clé présente sur plus d'un terminal, sauf le contenu public choisi par le patient et validé par le comité d'éthique. *Vérification* : revue du format et test d'intrusion mobile (extraction de l'application, recherche de clés).
- EX-02 (B). Chaque QR est signé (Ed25519 ou ECDSA P-256) par une clé gardée en HSM, avec un identifiant de clé et une date d'émission ; l'application refuse un QR à la signature invalide ou à la clé révoquée. *Vérification* : tests unitaires et QR falsifiés lors du test d'intrusion.
- EX-03. Les jetons de QR sont révocables individuellement, et la liste de révocation est synchronisée à chaque connexion. *Vérification* : test de bout en bout.
- EX-04 (B). Si l'USSD/SMS est retenu : aucun secret statique ne transite par USSD ; requêtes acceptées seulement depuis des MSISDN enrôlés ; réponses sans nom ni identifiant ; agrégateur hébergé en Côte d'Ivoire sous contrat de sous-traitance. *Vérification* : revue du protocole, des contrats et des journaux de l'agrégateur.

**Intégrité de la fiche d'urgence**

- EX-05 (B). Tout retrait ou toute rétrogradation d'une allergie, d'un antécédent grave ou d'un groupe sanguin, **quel que soit le canal** (interface, DPI, bus, partenaire), est mis en attente de double validation et notifié au patient. *Vérification* : tests automatisés sur chaque canal d'entrée.
- EX-06 (B). Kafka : mTLS, ACL par sujet et par producteur, registre de schémas en mode strict, événements signés vérifiés par le consommateur. *Vérification* : revue de configuration, puis tentative de publication par un producteur non autorisé (refus attendu).
- EX-07. Un établissement ne modifie que les données dont il est la source (Provenance). *Vérification* : test d'autorisation inter-établissements.
- EX-08. Aucune fusion d'identités ne modifie la fiche d'urgence sans validation humaine ; après fusion, les éléments de sécurité sont marqués « à vérifier ». *Vérification* : scénario de test de fusion.

**API et autorisation**

- EX-09 (B). Liste blanche des opérations FHIR par rôle ; export de masse, `$everything`, `_history`, `Subscription` et interface de test désactivés en production. *Vérification* : balayage automatisé des points d'entrée et CapabilityStatement de production.
- EX-10 (B). Le filtrage des données masquées se fait côté serveur avant la sérialisation. *Vérification* : test « aucune donnée étiquetée ultra sensible dans une réponse brute » pour chaque rôle.
- EX-11. Aucun identifiant de santé (CMU, NNI) dans les URL ni dans les journaux techniques. *Vérification* : recherche d'expressions régulières dans un échantillon de journaux du pilote.
- EX-12. Lecture d'une fiche par un secouriste liée à un numéro d'intervention vérifié, ou plafonnée (valeur fixée par le comité, par exemple 5 par garde) sans intervention. *Vérification* : test fonctionnel et règle Vigie.
- EX-13. Les appels de la régulation portent l'identité nominative du régulateur et un numéro d'intervention. *Vérification* : revue des jetons et du journal.
- EX-14. Le service identité n'est pas joignable depuis la passerelle externe. *Vérification* : test réseau depuis la zone d'entrée.
- EX-15. Aucune récupération d'URL fournie par un tiers ; parseurs XML sans DTD ni entités externes ; aucune désérialisation native Java. *Vérification* : analyse statique (règles SSRF, XXE, désérialisation) et charges SSRF et XXE pendant le test d'intrusion.
- EX-16. Catalogue des API à jour ; la passerelle refuse tout chemin hors catalogue. *Vérification* : comparaison automatisée entre le catalogue et les routes.
- EX-17. Plafonds par requête FHIR (taille de page, profondeur de chaînage, délai maximal) et quotas d'OTP par numéro et par préfixe. *Vérification* : test de charge ciblé.

**Comptes et patients**

- EX-18 (B). Rattachement initial d'un compte patient seulement par un canal de confiance (guichet avec pièce d'identité, téléphone connu de la CNAM, ou code remis en main propre) ; délai de carence avant l'accès aux données ultra sensibles. *Vérification* : revue du parcours et test d'usurpation.
- EX-19. Notifications au patient sans libellé de service, de motif ni de diagnostic. *Vérification* : revue des modèles de message.
- EX-20. Aucun verrouillage automatique de compte sur échecs d'authentification pour les rôles d'urgence de garde ; limitation de débit par source à la place. *Vérification* : test de verrouillage forcé.

**Clés et cryptographie**

- EX-21 (B). KEK et clé de correspondance identité et pseudonyme gardées en HSM, ou dans un coffre adossé à un HSM, **dès le pilote**. *Vérification* : revue d'architecture et attestation de l'hébergeur.
- EX-22 (B). Chiffrement d'enveloppe avec version de clé dans chaque valeur chiffrée ; procédure de rotation et de rechiffrement exécutée une fois avant le pilote ; rotation d'urgence possible en moins de 24 heures. *Vérification* : exercice chronométré.
- EX-23. Certificats mTLS des partenaires valables 90 jours au plus, renouvelés automatiquement ; registre des clés revu chaque trimestre. *Vérification* : inventaire des certificats.
- EX-24. Épinglage de certificat avec au moins une clé de secours, et rotation testée. *Vérification* : test sur la flotte de recette.

**Vigie**

- EX-25. Gestionnaire Wazuh sur un réseau d'administration isolé, sans réponse active sur les hôtes de production ; index OpenSearch d'audit pseudonymisés, sous contrôle d'accès par rôle, journalisés. *Vérification* : revue de configuration et test d'accès.
- EX-26. Le mode catastrophe est déclaré par deux personnes, limité dans le temps et dans l'espace, et génère une alerte. *Vérification* : exercice de crise.

**Chaîne d'approvisionnement**

- EX-27 (B). Analyse de composition à chaque intégration, sur Maven, npm **et pub.dev**, construction bloquée sur toute vulnérabilité critique connue et exploitable. *Vérification* : rapports de la chaîne d'intégration.
- EX-28 (B). Recherche de secrets (gitleaks ou équivalent) sur chaque commit et sur l'historique. *Vérification* : rapport de la chaîne.
- EX-29. Artefacts et images signés, avec attestation de provenance (SLSA niveau 2 au moins en cible), vérifiés par une politique d'admission Kubernetes. *Vérification* : déploiement d'une image non signée (refus attendu).
- EX-30. Délai d'application des correctifs de sécurité : critique sous 72 heures sur le chemin d'urgence, élevé sous 14 jours, par dérogation à la règle des trois mois. *Vérification* : indicateur mensuel.
- EX-31. Clé de signature de l'application mobile et console de gestion de flotte sous double contrôle, avec authentification forte matérielle. *Vérification* : revue des accès.

**Hors ligne**

- EX-32. Entrées du journal hors ligne chaînées et signées par une clé Keystore attestée ; un terminal non synchronisé depuis 72 heures est révoqué **côté serveur**. *Vérification* : test en mode avion et rejeu d'un journal modifié (refus attendu).
- EX-33. Délivrance sur ordonnance papier avec QR à nonce unique par ligne ; une double délivrance est détectée à la synchronisation. *Vérification* : scénario de test.

**Méta**

- EX-34 (B). Le modèle de menaces est repris sur `architecture.md` et les incohérences du tableau R16 sont tranchées par écrit avant le gel de la conception. *Vérification* : version 0.2 de `menaces.md`, signée par le RSSI.
- EX-35 (B). Le test d'intrusion indépendant d'avant le pilote couvre explicitement l'application mobile (MASTG), le format QR, le canal USSD/SMS s'il est retenu, les médiateurs et le bus. *Vérification* : périmètre contractuel du test.

## 7. Liste de contrôle ECC (état en conception)

- [x] Pas de secret dans les documents
- [x] Authentification forte des professionnels conçue
- [ ] Authentification du patient complète (rattachement) : R07
- [x] Autorisation objet par objet conçue
- [ ] Autorisation au niveau des propriétés et des fonctions : R05
- [ ] Validation et intégrité de toutes les entrées, y compris le bus et le DPI : R02, R03
- [x] Chiffrement en transit et au repos
- [ ] Gestion des clés (HSM au pilote, rotation) : R09
- [ ] Mode dégradé sûr (QR, USSD, SMS) : R01, R04
- [x] Journalisation et détection
- [ ] Durcissement de la Vigie : R08
- [ ] Limitation de débit et de coût complète : R20
- [~] Chaîne d'approvisionnement (bonne base, à compléter) : R13
- [ ] SSRF, XXE et désérialisation : R12

Contrôles outillés ECC (`npm audit`, `eslint-plugin-security`, recherche de secrets) : à exécuter dès qu'un dépôt existe (EX-27, EX-28).
