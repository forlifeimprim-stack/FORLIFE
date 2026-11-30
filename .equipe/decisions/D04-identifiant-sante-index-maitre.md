# D04 : numéro CMU clé principale, NNI clé secondaire, index patient maître

Auteur : Zana. Date : 30 novembre 2026. Statut : proposée.

## Contexte

Un décret adopté le 10 juillet 2024 (numéro 2024-623 selon une source, à vérifier au Journal officiel) fait du numéro d'immatriculation CMU l'identifiant de santé unique des établissements publics et privés. La CMU comptait 22 747 908 enrôlés au 2 décembre 2025 et près de 10 millions de cartes distribuées fin septembre 2025. Le NNI est l'identifiant civil ; sa couverture serait d'environ 11 millions de personnes en juin 2026 (à vérifier). Des patients arrivent sans carte, inconscients, ou ne sont pas encore enrôlés.

## Décision

Le numéro CMU est la clé principale du dossier et le seul identifiant de santé échangé avec le DPI et les partenaires. Le NNI sert de clé de recherche secondaire, traduit en numéro CMU par une correspondance fournie par la CNAM ou l'ONECI (à vérifier). Une clé technique interne, jamais montrée, rattache les identités provisoires jusqu'à l'attribution d'un numéro CMU. Un index patient maître open source (OpenCR ou SantéMPI, choix par banc d'essai sur des données réelles au pilote) gère vérification, doublons, fusions réversibles et identités provisoires, avec une cellule humaine d'identitovigilance.

## Alternatives écartées

- NNI comme clé principale : contraire au décret et couverture plus faible.
- Identifiant de santé propre à la plateforme et visible : crée un troisième numéro, contraire au décret.
- Fusion automatique des doublons : risque de fiche d'urgence attribuée à la mauvaise personne.

## Conséquences

Dépendance forte à la CNAM pour la vérification et l'enrôlement des patients inconnus. Un accord d'échange avec la CNAM est un préalable au pilote. La décision change si le décret est modifié ou si l'État fait du NNI l'identifiant unique de toutes les démarches, y compris de santé.
