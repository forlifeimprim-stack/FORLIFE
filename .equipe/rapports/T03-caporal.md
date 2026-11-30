# Rapport T03, Caporal (sécurité)

Date : 30 novembre 2026.

## STATUT

TERMINÉ, sous réserve de la relecture juridique des références marquées « à vérifier ».

## RÉSUMÉ

Le modèle de menaces et le dispositif de sécurité de « Carnet Vital CI » sont rédigés. `.equipe/architecture.md` n'existait pas au démarrage : l'analyse part des composants du contexte (web, mobile secouristes, portail patient, passerelle d'API, identité type Keycloak, PostgreSQL, FHIR, interconnexions CNAM, ONECI, CNTS, laboratoires, pharmacies).

`menaces.md` couvre 12 actifs, 14 acteurs, 9 frontières de confiance et 22 scénarios d'abus (8 critiques, 9 élevés, 5 moyens), chacun avec sa parade et sa règle de détection de la Vigie, plus les sept exigences imposées à toute interconnexion avec un système de l'État.

`dispositif.md` est rédigé pour le ministère : principes, gouvernance, cadre légal ivoirien avec URL, authentification des professionnels, modèle d'autorisation par rôle et contexte de soin, bris de glace en huit étapes, droits du patient, données ultra sensibles masquées par défaut, chiffrement et HSM, journal infalsifiable, mobile (MASVS), interconnexions, développement, continuité, incidents et notifications, formation, audits, liste de contrôle par phase avec exigences bloquantes.

Ajustement après le message de Bérénice : numéro CMU identifiant principal et NNI clé secondaire, raccordement au DPI de la DISD traité comme interconnexion avec un système de l'État (frontière F5, scénario S14, section 12), et tableau de couverture des exigences E2, E7, E8, E9, E10 et E14 de la charte en tête de `dispositif.md`. Précisions ajoutées : le patient voit aussi les modifications (E8), hébergement en Côte d'Ivoire devenu exigence bloquante (E10), aucun profil non médical ni autorité de contrôle sans contenu médical nominatif (E14).

## FICHIERS

- `.equipe/securite/menaces.md`
- `.equipe/securite/dispositif.md`
- `.equipe/rapports/T03-caporal.md`

## VÉRIFICATIONS

Recherches web du 30 novembre 2026. La lecture directe des pages a échoué (hôtes non autorisés par le réseau de la session) : les informations viennent des extraits de recherche. Confirmés par plusieurs sources : loi n° 2013-450 (données de santé sensibles, formalité préalable ARTCI, transferts hors CEDEAO encadrés), loi n° 2013-451 et sa modification de 2023, décret n° 2024-958 créant l'ANSSI et transfert du CI-CERT sous sa tutelle (30 avril 2025), loi n° 2024-240 sur l'exercice de la médecine, loi n° 2014-430 sur le VIH et décret n° 2017-846. Pas de test actif, conformément à la consigne.

## HYPOTHÈSES

A1 (composants), A2 (la Vigie comme fonction de détection de type SIEM), G1 (ministère responsable du traitement, FOR LIFE sous-traitant), C1 (base légale d'intérêt public pour la fiche d'urgence). Tous les seuils de détection, durées de session et de bris de glace, et objectifs de reprise sont des valeurs de départ à calibrer.

## RISQUES ET POINTS OUVERTS

- À vérifier : numéros d'articles de la loi n° 2013-450 (autorisation pour la santé, transferts), obligation et délai de notification des violations à l'ARTCI, numéro de la loi modificative de 2023 (2023-593 ou 2023-393), numéro du nouveau code de déontologie médicale (cité 2025-524), loi sur les transactions électroniques, décret télémédecine n° 2018-361, canaux actuels de signalement CI-CERT et ANSSI, audits ANSSI annoncés pour 2027, existence d'un régime d'hébergeur de données de santé.
- La règle de détection des consultations de proches (S09) surveille elle-même les agents : avis du DPO et du comité d'éthique nécessaire.
- Le contenu de la fiche d'urgence quand une donnée ultra sensible change la conduite à tenir doit être tranché par des cliniciens.
- SMS et USSD ne sont pas chiffrés de bout en bout : à arbitrer avec l'architecte avant de les retenir.

## SUITE PROPOSÉE

Relire les deux fichiers contre `.equipe/architecture.md` dès sa livraison par Zana. Faire vérifier la section 3 de `dispositif.md` par un juriste ivoirien. Ouvrir à la session les domaines artci.ci, aip.ci et loidici.biz si une vérification sur texte intégral est souhaitée.
