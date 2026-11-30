# D05 : deux sites souverains, Kubernetes pour l'applicatif, bases hors Kubernetes

Auteur : Zana. Date : 30 novembre 2026. Statut : proposée.

## Contexte

La loi n° 2013-450 classe les données de santé parmi les données sensibles et soumet leur traitement à déclaration ou autorisation de l'ARTCI. Le centre de données national de l'État est en construction à Grand-Bassam, avec un jalon d'achèvement à l'horizon 2030. Des centres Tier III privés existent déjà : Raxio CIV1 (protocole d'accord de juin 2025 avec le ministère de la Transition numérique pour héberger des services publics) et ST Digital à Grand-Bassam (inauguré fin septembre 2025).

## Décision

Deux sites dans l'agglomération d'Abidjan, chez deux opérateurs distincts, l'un principal et l'autre en secours chaud, plus une copie de sauvegarde hors ligne dans une autre région. Services applicatifs sans état sur Kubernetes ; bases PostgreSQL, Kafka et Ceph sur machines dédiées ou virtuelles. Migration du site principal vers le centre de données national quand il sera opérationnel.

## Alternatives écartées

- Cloud public hors Côte d'Ivoire : contraire à l'hypothèse de souveraineté H8 et soumis aux règles de transfert vers les pays tiers.
- Un seul site : incompatible avec une disponibilité de 99,95 %.
- Bases dans Kubernetes : plus difficile à exploiter et à restaurer pour une jeune équipe.

## Conséquences

Coût de deux sites et des liaisons entre eux, à chiffrer par appel d'offres (aucun tarif public trouvé). Deux sites proches ne protègent pas contre un événement régional, d'où la troisième copie. La décision change si l'équipe d'exploitation ne maîtrise pas Kubernetes au pilote (on démarre alors sur machines virtuelles avec Ansible) ou si le centre de données national ouvre plus tôt.
