# D02 : FHIR R4 avec HAPI FHIR sur PostgreSQL

Auteur : Zana. Date : 30 novembre 2026. Statut : proposée.

## Contexte

La plateforme agrège des données venues du DPI de la DISD, de laboratoires, de pharmacies, du CNTS et de cliniques privées, et alimente DHIS2. Un modèle de données maison obligerait chaque partenaire à apprendre un format propre. HL7 FHIR est le standard ouvert le plus répandu ; la version R6 est en vote et sa publication finale n'était pas confirmée au 30 novembre 2026.

## Décision

FHIR R4 (4.0.1) comme format d'échange et de stockage du dossier partagé, avec un guide d'implémentation national dérivé du résumé patient international (IPS). Serveur HAPI FHIR JPA (branche 8.12, ou 9.x après stabilisation de la 9.0.0 publiée le 18 novembre 2026) sur PostgreSQL 18.

## Alternatives écartées

- FHIR R5 : peu d'outils et de partenaires l'utilisent ; R6 doit le remplacer.
- Serveurs FHIR commerciaux : dépendance à un éditeur, licences.
- Modèle relationnel maison avec une API propre : travail d'interopérabilité reporté sur chaque partenaire.

## Conséquences

Compétences Java nécessaires. La performance de HAPI à l'échelle nationale doit être prouvée par des essais de charge au pilote ; la fiche d'urgence ne dépend pas de ces performances (D03). Une migration vers R6 sera à budgéter une fois R6 publié et outillé. La décision change si les essais de charge échouent : on passerait alors à un autre serveur FHIR open source sur la même base de données.
