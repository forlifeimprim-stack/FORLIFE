# D01 : monolithe modulaire et cinq services séparés

Auteur : Zana. Date : 30 novembre 2026. Statut : proposée.

## Contexte

La plateforme est nationale, touche des données de santé et doit rester disponible 24 heures sur 24 pour les urgences. L'équipe qui l'exploitera en Côte d'Ivoire sera de taille limitée. Une architecture en dizaines de microservices multiplierait les déploiements, la supervision et les pannes possibles sans bénéfice clair. Carnet Vital CI se branche sur le DPI de la DISD et ne le remplace pas.

## Décision

Une application principale découpée en modules (référentiels des structures et des professionnels, consentements, portail patient, notifications, administration), et cinq services séparés : identité (index patient maître), dossier partagé (serveur FHIR de synthèse), fiche d'urgence, audit, interconnexions. Chaque service séparé a sa propre base.

## Alternatives écartées

- Un seul monolithe : la fiche d'urgence tomberait avec le reste, et les données d'identité et médicales partageraient la même base.
- Microservices par entité (allergies, prescriptions, etc.) : coût d'exploitation élevé, cohérence plus difficile, aucune exigence ne le justifie.

## Conséquences

Cinq chaînes de déploiement à tenir en plus de l'application principale. La séparation permet des cibles de disponibilité différentes (99,95 % pour l'urgence) et limite l'effet d'une intrusion. Un module pourra devenir un service plus tard si sa charge ou son équipe l'exige ; la décision change si le ministère confie l'exploitation à une équipe large habituée aux microservices.
