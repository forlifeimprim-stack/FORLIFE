# Rapport T02 : architecture technique et gestion des données

Auteur : Zana (architecte). Date : 30 novembre 2026.

## STATUT

TERMINÉ. Les neuf sections sont rédigées et les quatre schémas Mermaid sont écrits (flux général, séquence d'urgence, entité-relation, Vigie). Le message de Bérénice a été intégré en cours de tâche : le numéro CMU est la clé principale, le NNI la clé secondaire, et Carnet Vital CI est positionné comme couche nationale d'agrégation reliée au DPI de la DISD.

## RÉSUMÉ

Carnet Vital CI n'est pas un DPI de plus. C'est une couche nationale qui agrège la synthèse utile venue des DPI, des laboratoires, des pharmacies et du CNTS, et qui sert une fiche d'urgence précalculée, accessible aux secouristes en moins de 3 secondes après la saisie de l'identifiant. L'architecture est une application modulaire avec cinq services séparés : identité, dossier partagé, fiche d'urgence, audit, interconnexions. Données d'identité et données médicales sont dans des bases distinctes, reliées par un pseudonyme. Le mode hors réseau repose sur un QR signé et chiffré ; l'USSD et le SMS restent à évaluer. L'hébergement prévoit deux sites Tier III dans l'agglomération d'Abidjan, avec une copie hors ligne dans une autre région. La disponibilité visée est de 99,95 % pour l'urgence. La stack est open source : PostgreSQL 18, HAPI FHIR en FHIR R4, Keycloak, APISIX, Kafka, Ceph, Kubernetes pour l'applicatif, Flutter et React, Wazuh et OpenSearch pour Vigie.

## FICHIERS

- `.equipe/architecture.md`
- `.equipe/decisions/D01-decoupage-services.md`
- `.equipe/decisions/D02-fhir-r4-hapi.md`
- `.equipe/decisions/D03-fiche-urgence-mode-degrade.md`
- `.equipe/decisions/D04-identifiant-sante-index-maitre.md`
- `.equipe/decisions/D05-hebergement-deux-sites.md`
- `.equipe/decisions/D06-stockage-objet-ceph.md`
- `.equipe/rapports/T02-zana.md`

## VÉRIFICATIONS

Vérifié par recherche web le 30 novembre 2026, avec les sources en fin d'architecture.md :
- versions : PostgreSQL 18.7, pgBackRest 2.60.0, HAPI FHIR 8.12.1 et 9.0.0, Keycloak 26.8.2, APISIX 3.18.0 (3.19.0 d'après une source secondaire), Kafka 4.2.2, Ceph Tentacle 20.2.4, OpenSearch 3.6 LTS, Wazuh 4.14.10, Flutter 3.50, React 19.3, DHIS2 43.1, Kubernetes 1.35 (supportée jusqu'au 28 février 2027) ;
- MinIO communautaire est archivé, d'où le choix de Ceph ;
- FHIR R6 est encore en vote, d'où le choix de R4 ;
- population (29 389 150 habitants au RGPH 2021), enrôlés CMU (22 747 908 au 2 décembre 2025) ;
- hébergement : Raxio CIV1 (Tier III, 800 baies, protocole d'accord de juin 2025 avec l'État), ST Digital à Grand-Bassam, centre de données national en construction ;
- loi n° 2013-450 : données de santé sensibles, « pays tiers » = hors CEDEAO.

Le décret CMU et le DPI (258 établissements) sont repris de `.projet/etat-des-lieux.md`.

Non vérifié : les versions de Patroni, OpenCR, SantéMPI et Prometheus, et la branche Kubernetes la plus récente (kubernetes.io n'était pas joignable depuis la session). Aucune durée légale de conservation du dossier médical n'a été trouvée en droit ivoirien. Aucun tarif de colocation n'a été trouvé à Abidjan.

## HYPOTHÈSES

- Volumes : 30 millions de patients, 60 millions de rencontres par an, 100 000 fiches d'urgence consultées par jour, 2 000 requêtes par seconde au pic.
- RPO et RTO par type de données (section 4.9).
- Conservation : à vie, puis vingt ans après le décès ou la dernière rencontre, en attendant un texte.
- Terminaux : Android 8 et plus, 2 Go de mémoire.
- Coût d'infrastructure : 50 à 290 millions FCFA par an pour le calcul et le stockage seulement, à partir d'un seul repère de prix (OVHcloud) et d'un coût moyen non vérifié. Ce chiffre est indicatif.

## RISQUES ET POINTS OUVERTS

- Erreurs d'identité et doublons : il faut une cellule d'identitovigilance.
- Chevauchement avec le DPI : le contrat d'échange avec la DISD est le premier à négocier. Le format d'interface du DPI est inconnu.
- API de la CNAM, de l'ONECI et du CNTS non documentées, et service de correspondance NNI et CMU à confirmer.
- USSD et SMS : à trancher avec Caporal, l'ARTCI et les opérateurs.
- Numéro exact du décret CMU à vérifier au Journal officiel. Couverture NNI de 11 millions sans source primaire.
- Compétences locales d'exploitation (Kubernetes, Ceph, PostgreSQL en haute disponibilité).

## SUITE PROPOSÉE

1. Caporal : modèle de menaces sur la base des sections 2, 4.8 et 7, et avis sur le QR chiffré et l'USSD.
2. Aya : maquette de la fiche d'urgence (un écran, alertes en tête), choix de trois Android de test.
3. Samuel : intégrer la fourchette d'infrastructure en la marquant hypothèse, et lancer des demandes de devis aux hébergeurs.
4. Porteur et Bérénice : obtenir un contact à la DISD et à la CNAM pour les contrats d'échange.
