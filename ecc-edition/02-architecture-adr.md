# Revue d'architecture indépendante et décisions d'architecture : « Carnet Vital CI »

Rédigé le 30 novembre 2026 selon la méthode de l'agent « architect » du plugin ECC (Everything Claude Code, v2.2.3) et le format de la compétence « architecture-decision-records ». Ce document relit le travail de Zana (`.equipe/architecture.md` et décisions D01 à D06). Il le confronte au contexte (`.projet/contexte.md`) et à la charte (`.projet/charte.md`). Il ne remplace aucune de ces pièces.

Statut : proposition. Les ADR ci-dessous sont au statut « proposed » : elles demandent l'accord du porteur et de Zana avant d'être reprises dans `.equipe/decisions/`. Conformément à la compétence, aucun dossier `docs/adr/` n'a été créé. Les dates sont écrites au format jour mois année (règle H11 du projet), et non au format AAAA-MM-JJ du modèle ECC.

Aucune recherche web n'a été faite pour cette revue. Les versions et les faits cités viennent des documents de l'équipe. Ce qui relève de mon propre jugement est présenté comme tel.

---

## Synthèse en une page

L'architecture de Zana est solide sur l'essentiel. Le positionnement est le bon : une couche nationale au-dessus du DPI, pas un DPI concurrent. Séparer la fiche d'urgence du dossier, prendre le numéro CMU comme clé principale, s'appuyer sur FHIR R4 et refuser toute fusion automatique d'identités sont des choix justes. Je les approuve.

Mon désaccord porte sur quatre points. Ce sont des défauts de cohérence internes, pas de mauvais choix techniques :

1. **Le chemin d'urgence n'est pas aussi autonome qu'annoncé.** L'étape 6 écrit dans le service audit, de façon synchrone, *avant* l'envoi de la fiche. L'étape 5 lit des consentements qui vivent dans la plateforme modulaire. Ainsi, une panne de l'audit ou de la plateforme coupe la fiche d'urgence, ce qui contredit le premier principe directeur (ADR-0001).
2. **La clé de chiffrement hebdomadaire du QR ne convient pas à un autocollant imprimé.** Un QR imprimé dure des mois, alors que la clé change chaque semaine. Il faut donc soit garder toutes les anciennes clés sur les téléphones, ce qui annule la rotation, soit réimprimer chaque semaine, ce qui est irréaliste. De plus, une clé symétrique partagée par tous les appareils ne se révoque pas (ADR-0003).
3. **La fiche d'urgence mélange des faits calculés automatiquement et des consignes qui exigent une validation médicale** (hypothèse A4, exigence E4). Le document prévoit un recalcul automatique à chaque événement, sans dire ce qu'il advient de la partie « à faire et à éviter » validée par un médecin. En outre, la base urgence contient forcément de quoi reconnaître le patient (nom, date de naissance) : l'exception à la pseudonymisation doit être assumée et écrite (ADR-0002).
4. **La pile du pilote est dimensionnée pour la cible nationale.** Elle compte Kubernetes, Kafka, Ceph, quatre grappes PostgreSQL en haute disponibilité sur deux sites, un HSM, Wazuh et OpenSearch, alors que l'équipe elle-même classe la rareté de ces compétences parmi ses risques. Je propose un profil pilote réduit, explicite et réversible (ADR-0006).

J'ajoute deux compléments. Le premier est la propagation fiable des changements du dossier vers la fiche, par une boîte d'envoi transactionnelle et un rapprochement quotidien (ADR-0004). Le second est une limite claire du périmètre stocké dans HAPI FHIR, car le volume annoncé de 1,2 milliard de ressources par an est le vrai goulot de la plateforme (ADR-0005).

---

## 1. Analyse de l'existant

### 1.1 Ce qui est en place (en conception)

| Élément | Choix actuel | Source |
|---|---|---|
| Découpage | Application principale modulaire et cinq services : identité, dossier partagé, urgence, audit, interconnexions | D01, architecture § 1 |
| Données cliniques | FHIR R4 sur HAPI FHIR JPA et PostgreSQL 18, guide national dérivé de l'IPS | D02 |
| Urgence | Projection précalculée, QR signé et chiffré, repli USSD et SMS à évaluer | D03 |
| Identité | Numéro CMU comme clé principale, NNI comme clé secondaire, clé technique interne, index patient maître (OpenCR ou SantéMPI) | D04 |
| Hébergement | Deux sites à Abidjan, une copie hors ligne dans une autre région, Kubernetes pour les services sans état, bases hors Kubernetes | D05 |
| Documents | Ceph RGW, avec Garage acceptable au pilote | D06 |
| Bus | Kafka en mode KRaft | architecture § 3 |
| Sécurité | Keycloak avec second facteur, APISIX, mTLS, HSM en cible, Vigie (Wazuh, OpenSearch) | architecture § 3 et § 7 |

### 1.2 Conventions repérées

- Chaque choix porte une « condition de changement ». C'est une très bonne pratique, rare à ce stade.
- Les chiffres non vérifiés sont marqués « Hypothèse ». Les versions sont datées et sourcées.
- Les données d'identité et les données médicales sont séparées physiquement et reliées par un pseudonyme de 128 bits.
- La réponse automatique de Vigie est bornée : elle ne coupe jamais l'urgence pour tous.

### 1.3 Dette de conception déjà visible

| Dette | Où | Gravité |
|---|---|---|
| Dépendances synchrones du service urgence envers l'audit et les consentements | architecture § 2, étapes 5 et 6 | Haute |
| Rotation hebdomadaire de la clé du QR incompatible avec un support imprimé | D03, architecture § 2 | Haute |
| Fiche d'urgence : rien n'articule le recalcul automatique et la validation médicale | D03, charte A4 | Haute (sécurité clinique) |
| Base urgence identifiante, non déclarée comme exception à la pseudonymisation | architecture § 4.1 et § 4.2 | Moyenne |
| Mécanisme de publication des événements depuis HAPI FHIR vers Kafka non décrit (risque de double écriture) | architecture § 1 | Moyenne |
| Empreinte chaînée sur chaque ligne d'accès : une chaîne unique sérialise les écritures | architecture § 4.4 | Moyenne |
| Propagation de l'identité du professionnel quand la fiche s'affiche dans le DPI | architecture § 5 | Moyenne |
| RPO de 0 pour l'audit alors que la réplication entre sites est asynchrone | architecture § 4.9 | Faible à moyenne |

### 1.4 Limites de montée en charge

| Composant | Charge cible (hypothèses de l'équipe) | Appréciation |
|---|---|---|
| Fiche d'urgence | 100 000 lectures par jour, quelques dizaines de requêtes par seconde au pic, 150 Go | Aucune difficulté |
| Index patient maître | 30 millions d'identités, 60 millions d'identifiants | Faisable sur PostgreSQL. L'algorithme de rapprochement probabiliste, lui, doit être testé à ce volume (le banc d'essai OpenCR ou SantéMPI est bien prévu) |
| Dossier partagé HAPI JPA | 1,2 milliard de ressources par an, 2 000 requêtes par seconde au pic | **Goulot principal.** HAPI indexe chaque paramètre de recherche dans des tables dédiées, ce qui multiplie les lignes. Cela demande un essai de charge au volume de trois ans, pas au volume du pilote (ADR-0005) |
| Audit | 300 millions de lignes par an | Faisable avec un partitionnement mensuel, à condition de ne pas sérialiser les écritures dans une chaîne unique |
| Kafka | Faible débit en volume | Surdimensionné au pilote, adapté au national |

---

## 2. Exigences

### 2.1 Exigences fonctionnelles décisives pour l'architecture

| Exigence | Origine | Effet sur l'architecture |
|---|---|---|
| Fiche d'urgence en quelques secondes, à partir du numéro CMU ou du NNI | E1, E3, S1 | Chemin court et autonome, projection précalculée |
| « Quoi faire, quoi éviter » | E4, A4 | Contenu validé par un médecin, et non seulement calculé |
| Source et date pour toute donnée fiable, mention « déclaratif » sinon | E5, H5 | Provenance obligatoire jusque dans le QR |
| Bris de glace journalisé et contrôlé à 100 % | E7, O7 | Journal garanti même sans réseau, contrôle a posteriori à grande échelle |
| Accès tracés et visibles par le patient | E8 | Audit durable, lisible par le portail |
| Mode dégradé | E12, O2 | QR utilisable pendant des mois, sans réseau |
| Pas de contenu médical nominatif pour les profils non médicaux | E14 | Séparation des rôles jusque dans l'exploitation |

### 2.2 Exigences non fonctionnelles

Les cibles de Zana sont cohérentes et plus exigeantes que la charte : 3 s de bout en bout contre 10 s pour l'objectif O1. Je les garde. La seule incohérence chiffrée concerne l'audit : RPO de 0 et RTO d'1 h, alors que l'urgence a un RTO de 15 min et en dépend de façon synchrone. Le service le plus critique ne peut pas dépendre d'un service moins disponible que lui. L'ADR-0001 corrige ce point.

### 2.3 Points d'intégration

Les plus risqués sont, dans l'ordre : le DPI de la DISD (contrat inexistant), la CNAM (vérification CMU et correspondance NNI-CMU, dont l'existence n'est pas confirmée), le CNTS (hypothèse A3 non confirmée). Viennent ensuite les laboratoires et les pharmacies. Je suis d'accord avec Zana pour négocier le contrat DPI en premier.

### 2.4 Flux de données critiques

1. Partenaire → interconnexions → dossier partagé (FHIR) → événement → projection urgence. La cohérence de ce flux conditionne la sécurité clinique.
2. Lecture de la fiche → trace d'audit. Ce flux conditionne la légalité (E7, E8).
3. Projection urgence → QR imprimé ou affiché. Ce flux conditionne le mode dégradé.

---

## 3. Où je suis d'accord, où je ne le suis pas

| Sujet | Position | Raison |
|---|---|---|
| Positionnement en couche nationale au-dessus du DPI | **D'accord** | C'est la seule position tenable face à la DISD, et elle évite la double saisie |
| D01 : application modulaire et cinq services | **D'accord sur le découpage**, **en désaccord sur une dépendance** | Les cinq frontières se justifient par la disponibilité, la sécurité ou le cycle de vie. En revanche, l'appel synchrone urgence → audit et la lecture des consentements dans la plateforme recréent le couplage que le découpage devait supprimer (ADR-0001) |
| D02 : FHIR R4 et HAPI | **D'accord**, avec un complément | R4 est le bon choix d'interopérabilité. Le risque de volume est reconnu mais pas borné : il faut limiter ce qui est stocké et tester au volume de trois ans (ADR-0005) |
| D03 : projection précalculée | **D'accord** | Le choix est juste pour la latence et l'autonomie |
| D03 : QR chiffré par une clé hebdomadaire partagée | **En désaccord** | La rotation est incompatible avec un support imprimé, et une clé partagée ne se révoque pas (ADR-0003) |
| D03 : fiche recalculée automatiquement à chaque événement | **À compléter** | La partie « à faire et à éviter » doit rester validée par un médecin (A4). Un fait nouveau doit marquer la consigne comme « à revoir » au lieu de la réécrire (ADR-0002) |
| D04 : CMU principal, NNI secondaire, pas de fusion automatique sans contrôle | **D'accord** | Conforme au décret. La prudence sur les fusions est la bonne |
| D04 : liaison automatique « au-dessus d'un seuil haut et avec un identifiant officiel commun » | **D'accord, avec une réserve** | Pour la fiche d'urgence, toute liaison automatique doit rester visible et réversible. Je recommande d'afficher systématiquement sexe, année de naissance et photo si elle existe, avant les alertes, pour confirmer l'identité |
| D05 : deux sites à Abidjan et une copie hors ligne lointaine | **D'accord** | C'est réaliste vu l'offre locale vérifiée |
| D05 : Kubernetes dès le pilote, avec un repli conditionnel | **En désaccord sur l'ordre** | Je propose l'inverse : machines virtuelles avec Ansible au pilote, Kubernetes au passage régional, quand l'équipe d'exploitation existe (ADR-0006) |
| D06 : Ceph en cible, Garage au pilote | **D'accord** | Avec une précision : le chiffrement des documents doit être fait par l'application, par enveloppe, pour ne dépendre ni de Ceph ni de Garage (ADR-0006) |
| Kafka | **D'accord en cible**, **réservé au pilote** | Le rejeu et la réplication entre sites sont utiles au niveau national. Au pilote, la fiabilité vient de la boîte d'envoi transactionnelle, pas du broker (ADR-0004) |
| Empreinte chaînée sur chaque accès | **À revoir** | Une chaîne unique sérialise les écritures. Je propose une chaîne par partition et un ancrage quotidien signé (§ 5, point 6) |
| Vigie bornée, jamais de coupure globale | **Entièrement d'accord** | C'est le bon arbitrage entre sécurité et vie humaine |

---

## 4. Analyse des compromis (format de l'agent architect)

### 4.1 Audit sur le chemin d'urgence

- **Avantages de l'écriture synchrone dans le service audit** : garantie forte qu'aucune fiche n'est servie sans trace.
- **Inconvénients** : l'audit devient une dépendance de disponibilité de l'urgence, et le RTO de l'urgence (15 min) se trouve borné par celui de l'audit (1 h).
- **Alternatives** : écrire la trace dans la base urgence, dans la même transaction que la lecture, puis la relayer vers l'audit ; ou servir la fiche sans trace (refusé, contraire à E7).
- **Décision** : trace durable locale dans la même transaction, relais asynchrone garanti (ADR-0001).

### 4.2 Contenu et clé du QR

- **Avantages du chiffrement symétrique hebdomadaire** : simple, et une fuite n'expose qu'une semaine de QR générés.
- **Inconvénients** : un autocollant devient illisible après rotation, sauf à garder toutes les clés ; aucune révocation par appareil n'est possible ; une seule extraction de clé expose tous les QR de la période.
- **Alternatives** : QR en clair et signé, avec un contenu minimal ; QR ne contenant qu'un jeton à résoudre en ligne (inutile sans réseau) ; clés d'époque longues et identifiées, gardées dans le stockage matériel des téléphones.
- **Décision** : signature asymétrique et chiffrement par clé d'époque identifiée, contenu restreint aux alertes vitales (ADR-0003).

### 4.3 Profil du pilote

- **Avantages de la pile complète dès le pilote** : pas de migration ensuite, et une équipe formée tôt.
- **Inconvénients** : surface d'exploitation disproportionnée pour une douzaine de machines par site ; le risque « compétences rares » devient certain ; le coût d'entrée est élevé.
- **Alternatives** : pile complète ; pile réduite mais compatible par les interfaces (S3, SQL, FHIR, API d'événements).
- **Décision** : pile réduite, avec des interfaces identiques à la cible (ADR-0006).

---

## 5. Points faibles et recommandations

| N° | Point faible | Recommandation | Priorité |
|---|---|---|---|
| 1 | L'urgence dépend de l'audit et des consentements de façon synchrone | Appliquer l'ADR-0001 : trace locale dans la transaction, copie locale des consentements alimentée par événements | Avant la conception détaillée |
| 2 | Clé du QR hebdomadaire et partagée | Appliquer l'ADR-0003 | Avant la conception détaillée |
| 3 | Consignes médicales réécrites par le recalcul automatique | Appliquer l'ADR-0002 : deux niveaux, consignes versionnées et validées, statut « à revoir » | Avant la conception détaillée |
| 4 | Publication des événements par double écriture (base, puis Kafka) | Appliquer l'ADR-0004 : boîte d'envoi transactionnelle, rapprochement quotidien entre la projection et la source | Avant le pilote |
| 5 | Volume HAPI à l'échelle nationale | Appliquer l'ADR-0005 : périmètre « synthèse », essai au volume de trois ans avant le passage régional | Avant l'extension régionale |
| 6 | Empreinte chaînée unique sur l'audit | Une chaîne par partition, par exemple par jour et par nœud d'écriture. Chaque jour, la racine des empreintes est signée et horodatée, puis une copie est publiée hors de la plateforme (au comité de pilotage, par exemple). On garde l'inaltérabilité vérifiable sans sérialiser 300 millions d'écritures par an | Avant le pilote |
| 7 | Affichage de la fiche dans le DPI : risque de compte technique unique « DPI » qui masque le vrai lecteur | Le DPI transmet, à chaque appel, une assertion signée qui identifie le professionnel, sa structure et le motif (modèle des profils IHE d'autorisation, à négocier avec la DISD). L'audit enregistre la personne, pas le logiciel | Au contrat DPI |
| 8 | Contrôle a posteriori « à 100 % » des bris de glace (O7) : chez un secouriste, presque chaque accès sera un bris de glace, ce qui donne des dizaines de milliers de cas par jour au niveau national | Définir « contrôlé » comme suit : un contrôle automatique de 100 % des accès par les règles de Vigie (garde, zone, volume, rapprochement avec une intervention de régulation), puis une revue humaine des alertes et d'un échantillon aléatoire. À faire valider par l'ARTCI et les ordres | Avant le pilote |
| 9 | Erreur de saisie du numéro CMU qui tombe sur un autre patient réel | Afficher l'identité de confirmation avant les alertes (ADR-0002). Vérifier auprès de la CNAM si le numéro CMU contient une clé de contrôle et, si c'est le cas, la contrôler dès la saisie | Conception détaillée |
| 10 | RPO de 0 pour l'audit, incompatible avec une réplication asynchrone entre sites | Soit une réplication synchrone entre sites pour la seule base audit (latence à mesurer, distance de quelques kilomètres), soit un RPO affiché de 5 min, compensé par la trace locale de l'ADR-0001 et le tampon des appareils | Conception détaillée |
| 11 | Le repli USSD et SMS reste ouvert | Je suis d'accord pour ne pas le retenir avant l'avis de Caporal et de l'ARTCI. À mon avis, la transmission préalable par la régulation et le QR couvrent l'essentiel. L'USSD ne devrait servir qu'à vérifier l'existence d'une alerte vitale, sans contenu médical en clair | Après le pilote |

### Revue des signaux d'alerte de la méthode

| Anti-modèle | Constat |
|---|---|
| Big Ball of Mud | Non : les frontières sont nettes et justifiées |
| Golden Hammer | Léger : Kafka et Kubernetes sont proposés pour toutes les phases, y compris là où une solution plus simple suffit |
| Premature Optimization | Oui, pour l'exploitation du pilote (ADR-0006). Pas pour l'urgence, où l'optimisation est la raison d'être |
| Not Invented Here | Non : briques open source éprouvées, index patient maître existant |
| Analysis Paralysis | Risque modéré : beaucoup de points « à vérifier » chez les partenaires. Il faut bloquer le pilote sur les seuls contrats DPI, CNAM et CNTS |
| Magic | Oui, sur la publication des événements et sur le recalcul de la fiche (ADR-0002 et ADR-0004) |
| Tight Coupling | Oui, sur le chemin d'urgence (ADR-0001) |
| God Object | Non |

### Liste de contrôle de conception (méthode architect)

| Point | État |
|---|---|
| Parcours utilisateurs | Fait (parcours d'urgence, patient inconnu, hors ligne) |
| Contrats d'API | À faire : seul `GET /urgence/fiche` est esquissé. Les contrats partenaires sont à négocier |
| Modèle de données | Fait (entités, schéma, correspondance FHIR) |
| Cibles de performance | Fait |
| Cibles de disponibilité | Fait, à corriger pour l'audit (point 10) |
| Exigences de sécurité | Fait, renvoyées à Caporal |
| Schéma d'architecture | Fait |
| Stratégie de gestion des erreurs | Partielle : les comportements en cas de panne d'un partenaire sont décrits, mais pas ceux d'une panne interne du chemin d'urgence (ADR-0001) |
| Stratégie de tests | Partielle : essais de charge et banc des terminaux prévus. Il manque les tests de cohérence entre la projection et la source (ADR-0004) |
| Déploiement, supervision, sauvegardes | Fait |
| Plan de retour arrière | Fait (moins de 10 min) |

---

## 6. Plan de montée en charge

| Étape | Charge | Architecture recommandée |
|---|---|---|
| Pilote (un CHU, le SAMU, une compagnie du GSPM, une antenne CNTS) | Quelques milliers à quelques dizaines de milliers de patients | Profil réduit de l'ADR-0006 : machines virtuelles, deux grappes PostgreSQL, boîte d'envoi relayée par un petit broker ou par une simple lecture périodique, Garage, coffre logiciel de secrets |
| Extension régionale | Quelques millions de patients | Kubernetes pour les services sans état, Kafka à trois nœuds par site, quatre grappes PostgreSQL séparées comme prévu par Zana, HSM, essai de charge HAPI au volume de trois ans (ADR-0005) |
| National | 30 millions de patients, 2 000 requêtes par seconde au pic | Architecture cible de Zana : Ceph, partitionnement HAPI, entrepôt en colonnes si besoin, réplication Kafka entre sites |
| Après le national | Croissance de 20 % par an, données d'archive | Archivage froid au-delà de cinq ans, réplique en lecture seule du dossier pour l'entrepôt, éventuel passage du site principal au centre de données national |

---

## 7. Décisions d'architecture (ADR)

### Index

| ADR | Titre | Statut | Date | Lien avec l'existant |
|---|---|---|---|---|
| 0001 | Chemin d'urgence sans dépendance synchrone hors du service urgence | proposed | 30 novembre 2026 | Complète D01 et D03, conteste l'étape 6 du parcours |
| 0002 | Fiche d'urgence à deux niveaux et base urgence identifiante assumée | proposed | 30 novembre 2026 | Complète D03 et § 4.2 |
| 0003 | QR d'urgence : signature asymétrique et clé d'époque identifiée | proposed | 30 novembre 2026 | Remplace la partie « clé hebdomadaire » de D03 |
| 0004 | Boîte d'envoi transactionnelle et rapprochement quotidien | proposed | 30 novembre 2026 | Nouvelle, complète D01 et D02 |
| 0005 | Périmètre du dossier partagé limité à la synthèse et essai de charge au volume de trois ans | proposed | 30 novembre 2026 | Complète D02 |
| 0006 | Profil d'exploitation réduit pour le pilote | proposed | 30 novembre 2026 | Modifie l'ordre de D05, complète D06 |

---

### ADR-0001 : Chemin d'urgence sans dépendance synchrone hors du service urgence

**Date** : 30 novembre 2026
**Statut** : proposed
**Décideurs** : revue « architect » (proposition), à arbitrer par Zana, Caporal et le porteur

#### Contexte

Le premier principe directeur veut que la fiche d'urgence tienne même si le reste tombe. Or le parcours prévoit deux appels synchrones hors du service urgence. Le premier est la lecture du consentement (étape 5), dont le module vit dans la plateforme modulaire. Le second est l'écriture dans le service audit avec accusé de réception avant l'envoi de la fiche (étape 6). Le service audit a un RTO d'1 h, contre 15 min pour l'urgence. En pratique, la disponibilité de la fiche est donc celle du maillon le plus faible.

#### Décision

Le service urgence ne fait aucun appel synchrone hors de lui-même pour servir une fiche. Il écrit la trace d'accès dans sa propre base, dans la même transaction que la lecture, dans une table en ajout seul. Un relais la transmet ensuite au service audit avec une livraison garantie, au moins une fois, avec un identifiant unique pour éliminer les doublons. Les consentements et les identifiants nécessaires sont copiés dans la base urgence à partir des événements. Si la trace locale ne peut pas être écrite, la fiche n'est pas servie (aucune lecture sans trace).

#### Alternatives considérées

##### Alternative 1 : écriture synchrone dans le service audit (actuelle)
- **Avantages** : une seule source de vérité de l'audit, immédiatement.
- **Inconvénients** : l'urgence hérite de la disponibilité et de la latence de l'audit.
- **Pourquoi pas** : contraire au premier principe et aux cibles de reprise.

##### Alternative 2 : trace asynchrone sans écriture locale durable (message envoyé « au mieux »)
- **Avantages** : latence minimale.
- **Inconvénients** : des accès peuvent être perdus en cas de panne.
- **Pourquoi pas** : contraire à E7, E8 et O7 (100 % journalisé).

#### Conséquences

##### Positives
- La fiche ne dépend plus que du service urgence, de sa base et de la passerelle.
- L'écriture de la trace se fait en local : quelques millisecondes au lieu d'un aller-retour réseau.
- Le même modèle sert pour les journaux des appareils hors ligne.

##### Négatives
- La base urgence contient temporairement des traces d'accès : elle reçoit la même protection que la base audit.
- Le patient voit ses accès avec un léger décalage, de quelques secondes en temps normal.
- Une copie des consentements est à tenir cohérente.

##### Risques
- Un retard du relais pendant une panne longue de l'audit. Atténuation : alerte Vigie sur l'âge de la plus ancienne trace non relayée, et capacité de stockage locale dimensionnée pour 72 h.
- Une copie des consentements en retard, qui laisserait passer un accès que le patient venait de retirer. Atténuation : en urgence, c'est la règle du bris de glace qui s'applique, avec un motif obligatoire. Le retard est donc couvert par le contrôle a posteriori.

---

### ADR-0002 : Fiche d'urgence à deux niveaux et base urgence identifiante assumée

**Date** : 30 novembre 2026
**Statut** : proposed
**Décideurs** : revue « architect » (proposition), à arbitrer par Zana, un comité médical (SAMU, GSPM, CNTS) et Caporal

#### Contexte

La fiche contient deux natures de données. Les **faits** (allergies, traitements, groupe sanguin, maladies chroniques) viennent des sources et portent une provenance. Les **consignes** (« à faire, à éviter », point 7 de la charte) doivent être rédigées ou validées par un médecin (hypothèse A4). D03 prévoit un recalcul automatique à chaque événement, sans distinguer ces deux natures. Par ailleurs, le secouriste doit confirmer l'identité (nom, année de naissance, photo). La base urgence contient donc de quoi reconnaître le patient, ce qui fait exception au principe de base clinique sans nom (§ 4.2).

#### Décision

La projection a deux niveaux. Le premier est celui des faits, recalculés automatiquement, chacun avec sa source, sa date et son statut (validé ou déclaratif). Le second est celui des consignes, versionnées, signées par le médecin validateur, et jamais réécrites par le calcul. Quand un fait nouveau touche une rubrique couverte par une consigne (nouvelle allergie, nouveau traitement à risque), la consigne passe au statut « à revoir » et la fiche l'affiche. La base urgence est déclarée identifiante, de façon minimale : nom, prénoms, sexe, année de naissance, photo, numéro CMU. Elle reçoit le niveau de protection de la base identité (clés distinctes, accès restreint, chiffrement des champs).

#### Alternatives considérées

##### Alternative 1 : tout recalculer automatiquement (actuelle, implicite)
- **Avantages** : simple, toujours à jour.
- **Inconvénients** : une consigne validée peut être écrasée ou contredite sans que personne ne le voie.
- **Pourquoi pas** : contraire à A4 et dangereux sur le plan clinique.

##### Alternative 2 : base urgence pseudonymisée, identité demandée au service identité à chaque lecture
- **Avantages** : respecte la séparation stricte.
- **Inconvénients** : remet une dépendance synchrone sur le chemin d'urgence.
- **Pourquoi pas** : contraire à l'ADR-0001. Une identité minimale dans la base urgence est le prix à payer pour l'autonomie, et ce prix doit être assumé et documenté.

#### Conséquences

##### Positives
- La responsabilité médicale est traçable : chaque consigne a un auteur et une version.
- Le secouriste voit tout de suite si une consigne est périmée.
- L'identité affichée avant les alertes réduit le risque de fiche attribuée à la mauvaise personne.

##### Négatives
- Il faut un flux de travail de validation pour les médecins, donc une charge humaine.
- La base urgence devient une cible de valeur, avec identité et alertes vitales réunies.

##### Risques
- Des consignes « à revoir » qui restent longtemps sans révision. Atténuation : indicateur de suivi, notification du médecin traitant, et affichage des faits sourcés dans tous les cas.
- La fuite de la base urgence. Atténuation : chiffrement des champs, clés dans un HSM en cible, règles Vigie sur les lectures massives.

---

### ADR-0003 : QR d'urgence avec signature asymétrique et clé d'époque identifiée

**Date** : 30 novembre 2026
**Statut** : proposed (remplace la partie « clé hebdomadaire » de D03 une fois acceptée)
**Décideurs** : revue « architect » (proposition), à arbitrer par Caporal et Zana, avec avis de l'ARTCI

#### Contexte

D03 chiffre le QR avec une clé hebdomadaire détenue par toutes les applications de secouristes, et la signe. Or le QR est aussi imprimé sur un autocollant ou un support remis à l'enrôlement, qui vit des mois. Après une rotation hebdomadaire, soit les téléphones gardent toutes les anciennes clés (la rotation ne protège plus rien), soit le QR imprimé devient illisible. Une clé symétrique partagée ne se révoque pas pour un seul appareil : la perte d'un téléphone expose tous les QR de la période. La règle des 72 h (perte de clé sans remontée des journaux) ne retire pas une clé déjà copiée.

#### Décision

1. **Intégrité** : chaque QR est signé par la plateforme avec une clé asymétrique (ECDSA P-256 ou Ed25519, choix final par Caporal). Seule la clé publique est distribuée aux applications. Cette signature prouve l'origine, sans secret sur l'appareil.
2. **Confidentialité** : le contenu est chiffré (AES-256-GCM) avec une **clé d'époque** de longue durée (par exemple un an, valeur à fixer par Caporal), identifiée par un numéro de version inscrit dans le QR. Les appareils reçoivent les clés d'époque en cours et précédentes à la prise de garde. Ils les gardent dans le stockage matériel d'Android quand le modèle le permet (à vérifier au banc des trois modèles).
3. **Contenu restreint** : uniquement les alertes vitales, le groupe sanguin avec sa source, les traitements à risque, la date de génération et une date de validité imprimée. Aucune pathologie soumise à une règle de confidentialité (VIH, santé mentale). Taille visée : moins de 600 octets, pour rester lisible sur un autocollant usé.
4. **Révocation** : la compromission d'une clé d'époque entraîne la création d'une nouvelle époque et la réémission des QR (portail patient, prochaine venue dans une structure). Les appareils perdus sont révoqués dans Keycloak et ne reçoivent plus de clés.

#### Alternatives considérées

##### Alternative 1 : clé hebdomadaire partagée (actuelle)
- **Avantages** : fenêtre d'exposition courte pour les QR affichés à l'écran.
- **Inconvénients** : incompatible avec un support imprimé, pas de révocation par appareil.
- **Pourquoi pas** : le cas d'usage principal (patient inconscient avec son autocollant) échoue.

##### Alternative 2 : QR signé mais en clair
- **Avantages** : aucune gestion de clé sur l'appareil, lisible même sans application authentifiée.
- **Inconvénients** : n'importe quel lecteur de QR montre des données de santé.
- **Pourquoi pas** : contraire à la loi n° 2013-450 sur les données sensibles, sauf si l'ARTCI l'accepte pour un contenu minimal que le patient choisit de porter. C'est une option à lui soumettre.

##### Alternative 3 : QR ne contenant qu'un jeton à résoudre en ligne
- **Avantages** : aucune donnée sur le support.
- **Inconvénients** : inutile sans réseau.
- **Pourquoi pas** : ne répond pas à E12.

#### Conséquences

##### Positives
- Un autocollant reste lisible toute la durée de l'époque.
- L'authenticité ne dépend plus d'un secret présent sur les appareils.
- La fuite d'une clé d'époque a un traitement défini (nouvelle époque, réémission).

##### Négatives
- La fenêtre d'exposition, en cas de clé d'époque extraite, est plus longue qu'avec une clé hebdomadaire.
- Il faut une logistique de réémission des supports.

##### Risques
- Extraction d'une clé d'époque depuis un appareil sans stockage matériel. Atténuation : liste blanche des modèles autorisés, contenu minimal, détection Vigie des appareils qui ne remontent pas leurs journaux.
- Fiche périmée sur un vieil autocollant. Atténuation : date de génération et date de validité affichées en tête, exigence déjà posée par Zana.

---

### ADR-0004 : Boîte d'envoi transactionnelle et rapprochement quotidien pour la fiche d'urgence

**Date** : 30 novembre 2026
**Statut** : proposed
**Décideurs** : revue « architect » (proposition), à arbitrer par Zana

#### Contexte

La fiche est recalculée « à chaque événement clinique reçu par le bus ». Le document ne dit pas comment l'événement est produit. Si le dossier partagé écrit dans HAPI puis publie dans Kafka en deux étapes, une panne entre les deux laisse une fiche d'urgence fausse **sans que rien ne le signale**, par exemple une allergie enregistrée mais absente de la fiche. Pour une donnée vitale, l'absence silencieuse est le pire mode de défaillance.

#### Décision

Chaque écriture clinique produit son événement dans une table de boîte d'envoi de la même base, dans la même transaction (intercepteur HAPI FHIR, à confirmer en conception détaillée). Un relais lit cette table et publie sur le bus, avec un identifiant d'événement et une version de ressource qui rendent le traitement idempotent. Chaque nuit, un travail de rapprochement recalcule un échantillon, puis à terme la totalité, des fiches modifiées dans les sept derniers jours à partir de la source, et signale tout écart à Vigie. La fiche porte la version de la source qui l'a produite.

#### Alternatives considérées

##### Alternative 1 : double écriture (base puis broker), implicite aujourd'hui
- **Avantages** : simple.
- **Inconvénients** : perte silencieuse d'événements possible.
- **Pourquoi pas** : risque clinique inacceptable.

##### Alternative 2 : capture des changements par lecture du journal PostgreSQL (outil de type Debezium)
- **Avantages** : aucune modification de l'application.
- **Inconvénients** : couplage au schéma interne de HAPI, qui change à chaque version majeure (la 9.0 vient de sortir). Brique de plus à exploiter.
- **Pourquoi pas** : fragile lors des montées de version de HAPI. À reconsidérer si l'intercepteur se révèle impossible.

#### Conséquences

##### Positives
- Aucun événement n'est perdu : il est écrit avec la donnée ou pas du tout.
- La cohérence est mesurée chaque jour au lieu d'être supposée.
- Le broker devient remplaçable : au pilote, le relais peut publier vers un broker léger ou être lu directement par le service urgence (ADR-0006).

##### Négatives
- Une table de plus à purger et à superviser.
- Un code d'intercepteur à maintenir à chaque version de HAPI.

##### Risques
- Le rapprochement complet devient coûteux à l'échelle nationale. Atténuation : se limiter aux fiches modifiées, et échantillonner au-delà.

---

### ADR-0005 : Périmètre du dossier partagé limité à la synthèse et essai de charge au volume de trois ans

**Date** : 30 novembre 2026
**Statut** : proposed
**Décideurs** : revue « architect » (proposition), à arbitrer par Zana et la DISD

#### Contexte

Le dimensionnement table sur 20 ressources FHIR par rencontre, soit 1,2 milliard par an. Le DPI reste pourtant « le dossier de travail » et Carnet Vital CI une « copie de synthèse ». HAPI JPA indexe chaque paramètre de recherche dans des tables annexes, ce qui multiplie le nombre de lignes. D02 renvoie la preuve de performance au pilote. Or au pilote, les volumes sont cent à mille fois plus faibles que la cible : l'essai ne prouvera rien sur l'échelle nationale.

#### Décision

Le dossier partagé ne stocke que la synthèse, sur le modèle du résumé patient international : allergies, problèmes actifs et antécédents significatifs, traitements, résultats marquants (dont le groupe sanguin), résumés de séjour et de consultation, transfusions. Les autres pièces sont référencées (DocumentReference vers le DPI ou le stockage objet), et non copiées en ressources détaillées. Les paramètres de recherche actifs dans HAPI sont réduits à ceux qu'utilisent les profils nationaux. Avant l'extension régionale, un essai de charge est mené sur des données synthétiques représentant trois ans au niveau national, à 2 000 requêtes par seconde. Son échec déclenche la condition de changement prévue par D02.

#### Alternatives considérées

##### Alternative 1 : copie détaillée de toutes les ressources de chaque rencontre (actuelle, d'après le dimensionnement)
- **Avantages** : dossier national très complet.
- **Inconvénients** : volume massif, duplication du DPI, risque de concurrence perçue par la DISD.
- **Pourquoi pas** : dépasse le besoin exprimé par la charte et aggrave le principal risque de performance.

##### Alternative 2 : modèle relationnel propre avec une façade FHIR
- **Avantages** : maîtrise totale des performances.
- **Inconvénients** : beaucoup de développement, conformité FHIR à prouver soi-même.
- **Pourquoi pas** : à garder comme repli si l'essai de charge échoue, pas comme choix de départ.

#### Conséquences

##### Positives
- Un volume probablement divisé de façon importante (ordre de grandeur à mesurer), donc moins de machines et des sauvegardes plus courtes.
- Un positionnement plus clair face au DPI.
- Une preuve de performance obtenue avant l'engagement national, et non après.

##### Négatives
- Pour le détail, il faut interroger le DPI ou ouvrir un document.
- Il faut produire le jeu de données synthétique et l'environnement d'essai.

##### Risques
- Une définition trop étroite de la « synthèse ». Atténuation : liste arrêtée avec le comité médical et la DISD, et révisable.

---

### ADR-0006 : Profil d'exploitation réduit pour le pilote

**Date** : 30 novembre 2026
**Statut** : proposed
**Décideurs** : revue « architect » (proposition), à arbitrer par Zana, Samuel (budget) et le porteur

#### Contexte

Au pilote, la pile prévue compte Kubernetes, Kafka, Ceph (ou Garage), quatre grappes PostgreSQL en haute disponibilité sur deux sites, Patroni, pgBackRest, Keycloak, APISIX, OpenSearch, Wazuh, Prometheus et Grafana, plus un coffre de secrets. Cela représente une douzaine de machines par site pour quelques milliers de patients. L'équipe range elle-même la rareté des compétences Kubernetes, Ceph et PostgreSQL en haute disponibilité parmi ses risques. Le pilote doit d'abord prouver l'usage clinique et les interfaces, sans créer de pannes d'exploitation.

#### Décision

Le pilote tourne sur machines virtuelles déployées par Ansible, sans Kubernetes. Il utilise deux grappes PostgreSQL au lieu de quatre. La première porte l'identité seule. La seconde porte les bases clinique, urgence et audit, séparées par base, par rôle et par clé. Le stockage objet est Garage. Les documents sont chiffrés par l'application (une clé par document, enveloppée par une clé maîtresse du coffre), ce qui rend le stockage interchangeable. Le relais de l'ADR-0004 publie vers un Kafka à trois nœuds, ou, si l'équipe le préfère, le service urgence lit directement la table de boîte d'envoi. Les interfaces restent celles de la cible (S3, SQL, FHIR, format d'événement), et le passage à la pile complète se fait à l'extension régionale.

#### Alternatives considérées

##### Alternative 1 : pile cible complète dès le pilote (actuelle)
- **Avantages** : pas de migration ensuite, et une équipe formée sur la pile définitive.
- **Inconvénients** : coût et surface de panne élevés, risque de compétences qui se réalise dès le départ.
- **Pourquoi pas** : le pilote serait jugé sur des pannes d'exploitation plutôt que sur sa valeur clinique.

##### Alternative 2 : une seule grappe PostgreSQL pour tout
- **Avantages** : la plus simple à exploiter.
- **Inconvénients** : identité et données médicales réunies sur les mêmes machines et les mêmes comptes d'administration.
- **Pourquoi pas** : la séparation de l'identité est une mesure de sécurité de fond, à garder dès le premier jour.

#### Conséquences

##### Positives
- Moins de machines et de compétences rares au pilote, donc un coût d'entrée plus bas (à chiffrer par Samuel).
- Des restaurations plus simples à exercer.
- Un chiffrement des documents indépendant du stockage.

##### Négatives
- Une migration à planifier à l'extension régionale (Kubernetes, séparation en quatre grappes, éventuellement Ceph).
- Clinique, urgence et audit partagent des machines au pilote : une panne de grappe touche les trois.

##### Risques
- Que la migration « plus tard » n'arrive jamais. Atténuation : en faire un jalon d'entrée de l'extension régionale dans le planning de Houphouet, avec des critères mesurables.
- Que la grappe partagée devienne un point unique de défaillance pour l'urgence. Atténuation : secondaire synchrone et bascule automatique dès le pilote, QR en mode dégradé pendant la bascule.

---

## 8. Suites proposées

1. Zana relit les ADR 0001 à 0006 et indique, pour chacune : acceptée, modifiée ou refusée, avec la raison.
2. Caporal arbitre les choix cryptographiques de l'ADR-0003 (algorithme, durée d'époque, modèles Android autorisés) et la définition du contrôle a posteriori (point 8 du § 5).
3. Le comité médical valide le principe des deux niveaux de l'ADR-0002.
4. Les ADR acceptées sont reportées dans `.equipe/decisions/` avec un numéro D07 et suivants. D03 est alors marquée « remplacée en partie par » la décision qui reprend l'ADR-0003.
