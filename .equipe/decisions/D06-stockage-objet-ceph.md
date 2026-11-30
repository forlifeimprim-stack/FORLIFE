# D06 : stockage objet Ceph pour les documents

Auteur : Zana. Date : 30 novembre 2026. Statut : proposée.

## Contexte

Les comptes rendus, ordonnances numérisées et pièces jointes ne doivent pas être stockés dans PostgreSQL. Il faut un stockage objet compatible S3, chiffré, répliqué entre deux sites, open source. MinIO, souvent choisi pour cet usage, a mis son édition communautaire en maintenance le 3 décembre 2025 puis l'a archivée en 2026 ; le support passe par une offre commerciale.

## Décision

Ceph avec sa passerelle objet RGW (branche Tentacle 20.2.x), chiffrement côté serveur avec des clés gérées hors du stockage, réplication vers le site de secours.

## Alternatives écartées

- MinIO communautaire : plus maintenu.
- Système de fichiers partagé : pas de réplication ni de contrôle d'accès adaptés.
- Stockage d'un fournisseur de cloud étranger : contraire à la souveraineté.

## Conséquences

Ceph demande des compétences d'exploitation réelles et au moins trois nœuds par site. Pour le pilote, Garage, plus léger, est acceptable si l'équipe ne maîtrise pas encore Ceph ; l'interface S3 commune rend le changement possible sans toucher aux applications.
