# Indicateurs de succès de « Carnet Vital CI »

Rédigé par Samuel (contrôleur) le 30 novembre 2026, tâche T06. Quatre indicateurs suffisent pour piloter le projet du pilote à la généralisation. Ils regroupent les objectifs O1 à O8 de `.projet/charte.md` en quatre mesures suivies chaque mois au comité de pilotage, et servent à la décision J4 Go extension du planning. Les cibles sont des propositions (Hypothèse) à fixer avec le ministère après une mesure de départ en phase 1 : aucune n'a de référence publiée.

## Les quatre indicateurs

| N° | Indicateur | Définition | Formule | Source | Cible proposée |
|---|---|---|---|---|---|
| I1 | Fiche d'urgence disponible à temps | Part des tentatives de consultation par un agent authentifié qui affichent la fiche d'urgence en 10 secondes au plus, en ligne ou en mode dégradé | Consultations affichées en 10 s au plus ÷ tentatives de consultation, sur le mois | Journaux de la plateforme et de l'application mobile (horodatage de la demande et de l'affichage) | 95 % à la fin du pilote (Hypothèse) |
| I2 | Complétude de la fiche d'urgence | Part des patients suivis sur les sites pilotes dont la fiche contient les quatre rubriques minimales, chacune sourcée et datée : groupe sanguin confirmé par un laboratoire ou le CNTS, allergies (y compris « aucune connue »), traitements en cours, pathologies à risque (drépanocytose, diabète, insuffisance rénale, anticoagulants) | Fiches complètes ÷ patients enregistrés sur la période | Base de données de la plateforme | Reprend les cibles proposées par la charte : groupe sanguin sourcé dans 60 % des dossiers du pilote (O3), allergies et traitements renseignés dans 80 % des fiches (O4) ; le taux des quatre rubriques réunies est fixé après la mesure de départ |
| I3 | Usage en situation d'urgence | Part des prises en charge urgentes sur les sites pilotes (SAMU, compagnie GSPM, urgences du CHU) au cours desquelles la fiche a été consultée | Prises en charge avec consultation ÷ prises en charge urgentes recensées | Journaux de la plateforme, rapprochés des registres d'intervention du SAMU, du GSPM et des urgences | À fixer après mesure du volume d'interventions de la zone pilote, comme l'objectif O6 de la charte ; ordre de grandeur proposé : 50 % (Hypothèse) |
| I4 | Sécurité des accès et des données | Deux mesures suivies ensemble : la part des accès « bris de glace » revus dans les 72 heures, et le nombre d'événements indésirables graves liés à une donnée erronée de la plateforme | Bris de glace revus sous 72 h ÷ bris de glace ; nombre d'événements graves déclarés et confirmés | Journal d'audit, comité de revue des accès, système de déclaration des événements indésirables des sites | 100 % des bris de glace revus ; zéro événement grave imputable (Hypothèse) |

I1 et I3 disent si l'outil sert vraiment au moment où il compte. I2 conditionne tous les autres : une fiche vide affichée en deux secondes n'aide personne. I4 est un indicateur d'arrêt : un événement grave confirmé suspend l'extension jusqu'à l'analyse des causes.

## Impact attendu

L'impact ne peut pas être chiffré aujourd'hui. Aucune étude trouvée ne mesure, en Côte d'Ivoire, les décès survenus faute d'information médicale à la prise en charge ou pendant l'attente d'un groupage sanguin. Le dossier de projet doit donc présenter l'impact comme une hypothèse à mesurer pendant le pilote, avec une situation de départ relevée en phase 1.

Les chiffres de contexte disponibles sont les suivants, avec leurs limites. L'OSER fait état de plus de 12 000 accidents et près de 1 300 décès sur les routes en 2024, d'après la presse [1]. Une dépêche de l'AIP cite 24 tués pour 100 000 habitants [2], un classement publié par Le360 donne 20,6 [3] ; les estimations de l'OMS sont à reprendre directement dans son rapport 2023 [4]. Pour le sang, le CNTS estimait le besoin 2024 à 300 000 poches, soit environ 35 000 par mois, et la presse rapporte 298 134 poches collectées en 2024 puis 309 567 en 2025 [5][6]. Ces chiffres situent l'enjeu. Ils ne disent pas combien de décès la plateforme éviterait.

Les effets attendus, formulés prudemment :

Des vies, par la réduction des erreurs évitables lors des premiers soins (allergie connue, anticoagulant, drépanocytose, interaction médicamenteuse), dans les cas où l'information existait déjà quelque part et n'était pas accessible. Mesure proposée : revue des dossiers d'urgence des sites pilotes avant et pendant le pilote, avec le médecin référent.

Du temps, entre l'arrivée du patient et le premier acte adapté, parce que les antécédents et le traitement sont lisibles tout de suite. Mesure proposée : chronométrage sur un échantillon de prises en charge avant et pendant le pilote.

Des examens évités, mais pas le groupage de contrôle avant transfusion, qui reste obligatoire (H4). Les gains possibles portent sur les examens refaits faute d'accès aux résultats récents. Mesure proposée : comparaison des examens prescrits aux urgences pour des patients dont le résultat récent était disponible, à partir des données du laboratoire du CHU pilote.

Des économies, pour les patients et la CNAM, si les examens redondants diminuent. Aucune estimation n'est avancée ici ; une étude avec les données de remboursement de la CNAM permettrait de chiffrer ce point après le pilote.

## Sources

1. Le360 Afrique, sécurité routière en Côte d'Ivoire : https://afrique.le360.ma/afrique-de-louest/cote-divoire/securite-routiere-en-cote-divoire-le-paradoxe-de-la-strategie-nationale-entre-succes-ephemere-et_BC2YHVUKHZGJJNVT6FM76CTJSU/ ; AllAfrica : https://fr.allafrica.com/stories/202411130506.html
2. AIP, sécurité routière : https://www.aip.ci/?p=414115
3. Le360 Afrique, les 30 pays d'Afrique où la route tue le plus : https://afrique.le360.ma/societe/securite-routiere-les-30-pays-dafrique-ou-la-route-tue-le-plus-et-saigne-les-economies_HPQ3OW4RQRBO3MYK5KAFQKTDU4/
4. OMS, rapport de situation sur la sécurité routière dans le monde 2023 : https://www.who.int/teams/social-determinants-of-health/safety-and-mobility/global-status-report-on-road-safety-2023
5. AllAfrica, 300 000 poches attendues pour 2024 : https://fr.allafrica.com/stories/202408260187.html ; AIP, objectif national de 300 000 poches : https://www.aip.ci/cote-divoire-aip-la-region-de-san-pedro-sollicitee-pour-latteinte-de-lobjectif-national-de-300-000-poches-de-sang-par-an/
6. Abidjan.net, disponibilité des produits sanguins : https://news.abidjan.net/articles/745829/acces-au-sang-la-disponibilite-des-produits-sanguins-renforcee ; AIP, fidélisation des donneurs : https://www.aip.ci/cote-divoire-aip-le-cntsci-veut-renforcer-la-fidelisation-des-donneurs-pour-garantir-la-disponibilite-du-sang/

Les chiffres ci-dessus proviennent d'extraits de résultats de recherche consultés le 30 novembre 2026. L'attribution précise de chaque chiffre à l'une ou l'autre des pages citées est « à vérifier » avant publication dans le dossier.
