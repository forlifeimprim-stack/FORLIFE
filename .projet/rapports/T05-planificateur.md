# Rapport T05, planificateur (Houphouet)

Date : 30 novembre 2026.

## STATUT

TERMINÉ. Les durées administratives restent des hypothèses à vérifier.

## RÉSUMÉ

`.projet/planning.md` découpe le programme en six phases, de la présentation au ministère (M-2 à M0) jusqu'à la généralisation et au transfert (fin M62). M1 est le mois de l'accord de principe. Chaque phase a son objectif, ses livrables, ses tâches (T0.1 à T5.8), ses acteurs, une durée en fourchette et un critère go/no go. Un volet institutionnel (conventions CNAM, ONECI, CNTS, établissements pilotes, hébergement, autorisation ARTCI) tourne en parallèle de M2 à M12.

Le planning engagé dure 62 mois : 52 mois de base et 10 mois de marge, soit 19 % en moyenne (de 17 % à 25 % selon la phase). La marge apparaît en fin de chaque phase, dans le tableau comme dans le Gantt. Selon les fourchettes, le programme tient entre 42 et 78 mois.

La phase 2 compte 16 sprints de deux semaines (M8 à M15). Le backlog est détaillé sprint par sprint, avec une définition de « terminé » en huit points. On y trouve la recette métier, un audit de sécurité externe, un test d'intrusion indépendant suivi d'un contre-test, et la formation des formateurs. Quatre sprints de réserve (M16 et M17) précèdent le Go pilote.

Le document contient aussi : un tableau CSV de 75 lignes à coller dans un tableur, un Gantt Mermaid (calendrier fictif où A01-01 correspond à M1), le chemin critique, deux chaînes quasi critiques, neuf jalons de décision, et les effectifs indicatifs par phase (de 1,7 à 31,5 ETP).

## FICHIERS

- `.projet/planning.md` (créé)
- `.projet/rapports/T05-planificateur.md` (ce rapport)

## VÉRIFICATIONS

- Intitulé du ministère relevé dans des documents de 2025 : « Ministère de la Santé, de l'Hygiène publique et de la Couverture maladie universelle ». À reconfirmer pour 2026.
- Depuis le 2 juillet 2026, les demandes d'autorisation se déposent sur Certinum, la plateforme de l'ARTCI (sources de presse AIP et Fraternité Matin).
- Je n'ai trouvé aucune source fiable pour le délai d'instruction de l'ARTCI, la durée de signature des conventions ni le mode de passation du marché. Ces points sont notés « à vérifier ».
- Le texte de la loi n° 2013-450 n'a pas pu être consulté : les hôtes afapdp.org et dlapiperdataprotection.com sont inaccessibles depuis l'environnement.
- Le Gantt a été relu à la main, ligne par ligne (syntaxe, dates de début et de fin, correspondance avec les mois relatifs). Il n'a pas été rendu par un moteur Mermaid : les règles interdisent les commandes shell.
- J'ai recompté à la main les totaux d'ETP et le pourcentage de marge de chaque phase.

## HYPOTHÈSES

- P1 : chaque livrable soumis à l'administration passe par un cycle de validation de 4 à 6 semaines.
- P2 : le développement démarre sur données synthétiques avec des connecteurs simulés, sans attendre l'ARTCI ni les conventions.
- P3 : le mode de contractualisation entre le ministère et FOR LIFE prend de 2 à 6 mois.
- Instruction de l'ARTCI : 3 à 6 mois. Conventions : 4 à 9 mois.
- Effectifs, couverture de tests (70 %), appareil Android de référence et indicateurs du pilote.

## RISQUES ET POINTS OUVERTS

- La contractualisation (T1.2) est sur le chemin critique. Si le ministère exige un appel d'offres ouvert, la phase 2 est retardée et FOR LIFE n'est pas sûr d'être retenu. C'est au porteur de trancher.
- Chaîne quasi critique : conventions CNAM et ONECI, ouverture des accès techniques, puis sprint S10. La marge libre est d'environ un mois.
- Chaîne ARTCI : 7 mois de marge libre en base, mais elle devient critique si l'ARTCI exige une autorisation séparée pour l'interconnexion au NNI.
- Le support doit fonctionner 24 h sur 24 dès le pilote. C'est un coût à transmettre à Samuel.
- Le contenu des sprints sera à revoir quand `.equipe/architecture.md` (Zana) sera disponible. `.projet/charte.md` n'existait pas non plus au moment de la rédaction.

## SUITE PROPOSÉE

- Le porteur valide les hypothèses P1 à P3 et le choix des sites pilotes.
- Samuel chiffre le budget à partir du tableau des effectifs et des prestations externes (audit, test d'intrusion, contre-test, audits annuels).
- Zana confirme le découpage des sprints quand l'architecture est arrêtée.
- Le juriste interroge l'ARTCI sur le délai d'instruction et sur une éventuelle autorisation propre à l'interconnexion.
