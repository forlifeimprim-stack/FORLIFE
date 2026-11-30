# Rapport T01 : charte du projet et état des lieux

Agent : Aundjuè (analyste). Date : 30 novembre 2026.

## STATUT

TERMINÉ, avec des points « à vérifier » listés ci-dessous.

## RÉSUMÉ

La charte reprend la demande d'origine sans l'enrichir, pose huit objectifs mesurables (cibles marquées « cible proposée »), un tableau de dix-sept parties prenantes, le périmètre et les exclusions, quatorze exigences obligatoires séparées de huit souhaits, les fonctionnalités des neuf profils, onze rubriques de fiche d'urgence, les critères de réussite, contraintes, hypothèses (H1 à H11 reprises, A1 à A4 ajoutées) et cinq questions au porteur.

L'état des lieux, sourcé par 69 références URL, établit trois faits qui pèsent sur le projet. Le ministère s'intitule « Ministère de la Santé, de l'Hygiène publique et de la Couverture maladie universelle ». Un décret de juillet 2024 (n° 2024-623 selon une source) fait du numéro CMU le seul identifiant de santé valable dans les établissements publics et privés. La DISD du ministère déploie déjà un dossier patient informatisé (258 établissements selon la presse) et un plan stratégique de santé digitale 2026-2030 aurait été validé fin 2025.

## FICHIERS

- `.projet/charte.md`
- `.projet/etat-des-lieux.md`
- `.projet/rapports/T01-analyste.md`

## VÉRIFICATIONS

Recherches web du 30 novembre 2026 sur : intitulé du ministère, CMU et CNAM, ONECI et NNI, CNTS, SAMU, GSPM, DISD, DHIS2, DPI, plan de santé digitale, lois n° 2013-450 et 2013-451, hébergement, déontologie, France, Estonie, Rwanda, Ghana, Sénégal. Les sites news.abidjan.net, sikafinance.com et id4africa.com étaient bloqués par le réseau de la session : les informations qui en viennent sont lues en extrait et signalées comme telles.

Restent « à vérifier » : numéro du décret CMU au Journal officiel ; format du NNI ; existence d'un service de correspondance NNI et CMU ; base des groupes sanguins au CNTS ; organisation régionale du SAMU et tutelle du GSPM ; intitulé officiel de la DISD et texte du plan 2026-2030 ; régime ARTCI exact (déclaration ou autorisation) pour un dossier de santé national ; règle d'hébergement local des données de santé ; numéro de la loi de 2023 modifiant la loi n° 2013-451 ; référence du code de déontologie médicale ; rattachement du CI-CERT.

## HYPOTHÈSES

A1 : numéro CMU clé principale, NNI clé secondaire. A2 : le projet est une couche nationale de partage reliée aux DPI, pas un nouveau DPI. A3 : le CNTS dispose de groupages exploitables. A4 : la fiche d'urgence n'est affichée comme fiable qu'après validation médicale. Toutes les cibles chiffrées sont des propositions de l'analyste.

## RISQUES ET POINTS OUVERTS

- Contradiction à arbitrer : la demande cite CMU ou NNI comme clé, le décret impose le numéro CMU (Q1).
- Risque de doublon avec le DPI de la DISD si le projet est présenté comme une plateforme distincte (Q2).
- Payeur non identifié (Q3).
- Constat d'origine fondé sur un témoignage non documenté (Q5).
- La loi n° 2013-450 n'est pas taillée pour les données de santé selon un atelier de l'INSP : délais ARTCI possibles.
- Distribution des cartes CMU inférieure au nombre d'enrôlés : une partie des patients n'aura pas de carte sur elle.

## SUITE PROPOSÉE

Faire valider la charte et les cinq questions par le porteur. Transmettre à Zana (architecte) les contraintes d'interopérabilité DPI, CNAM, CNTS et DHIS2, et à Caporal (sécurité) les exigences E2, E7, E8, E9, E10 et E14. Demander à la DISD le plan stratégique de santé digitale 2026-2030 avant la rédaction du dossier final.
