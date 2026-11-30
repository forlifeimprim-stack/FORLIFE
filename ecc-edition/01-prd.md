# Carnet Vital CI (nom provisoire) : document d'exigences produit (PRD)

*Produit avec la commande `/plan-prd` du plugin ECC (v2.2.3), en démonstration pour le porteur. Date : 30 novembre 2026. Emplacement prévu par la commande : `.claude/prds/carnet-vital-ci.prd.md` ; écrit ici à la demande, dans `ecc-edition/01-prd.md`.*

## Réponses aux phases FRAME, GROUND, DECIDE

La commande pose ses questions au porteur en trois temps et attend ses réponses. Faute d'échange en direct, chaque réponse ci-dessous est tirée des travaux déjà rédigés dans `.projet/` (contexte, charte, état des lieux, indicateurs, risques). Ce qui n'y figure pas est marqué « TBD — à valider par {méthode} ». Aucun chiffre n'a été ajouté.

**Phase 1, FRAME (cadrer)**

- Reformulation : *un dossier médical d'urgence national, retrouvé par le numéro CMU (le NNI en clé secondaire), qui montre en quelques secondes à un secouriste ou un soignant authentifié ce qu'il faut faire et éviter, avec un groupe sanguin sourcé relié au CNTS.* Validation de la reformulation par le porteur : TBD — à valider par relecture du porteur (questions Q1 et Q4 de la charte).
- Qui : sapeurs-pompiers du GSPM, équipes du SAMU, urgentistes des CHU, face à un patient inconscient ou incapable de s'exprimer (source : charte, sections 4 et 8).
- Douleur observée : des gestes de premiers soins faits sans connaître l'état du patient (cas de la perfusion rapporté par le porteur) ; des examens refaits à l'arrivée, groupe sanguin compris, avant de pouvoir traiter (source : contexte, charte section 2).
- Pourquoi l'existant ne suffit pas : le DPI du ministère est organisé par établissement ; aucune source consultée ne décrit une fiche d'urgence lisible sur le terrain par un secouriste, ni un groupe sanguin validé et partagé entre hôpitaux et CNTS (source : état des lieux, sections 6 et 9).
- Pourquoi maintenant : le numéro CMU est devenu l'identifiant de santé unique (décret de juillet 2024, numéro à vérifier), le DPI est en déploiement, le CNTS s'équipe d'applications depuis septembre 2025, et un plan stratégique de santé digitale 2026-2030 est mentionné (texte non trouvé) (source : état des lieux).

**Phase 2, GROUND (preuves)**

- Preuves disponibles : deux témoignages du porteur, sans données nominatives ni chiffrées. Aucune donnée nationale trouvée sur les décès liés à l'absence d'information médicale en urgence.
- Conséquence appliquée selon la règle de la commande : la section « Preuves » est marquée « Hypothèse », à valider par une revue de dossiers d'urgence et une mesure de départ en phase 1.

**Phase 3, DECIDE (décider)**

- Hypothèse : reprise des objectifs O1 à O8 de la charte et des indicateurs I1 à I4.
- MVP : la fiche d'urgence et son accès dans un pilote multi-acteurs (H10, charte O5).
- Hors périmètre : reprise des exclusions de la charte, section 6.
- Questions ouvertes : Q1 à Q5 de la charte, plus les points « à vérifier » de l'état des lieux qui peuvent changer l'approche.

---

## Problème

Lors d'une urgence, les sapeurs-pompiers, le SAMU et les urgentistes soignent souvent un patient inconscient dont ils ne connaissent ni les allergies, ni les traitements (anticoagulants par exemple), ni les maladies à risque (drépanocytose, diabète, insuffisance rénale), ni le groupe sanguin. Ils peuvent alors faire un geste contre-indiqué, ou perdre du temps à refaire des examens avant de traiter. Le porteur rapporte un décès après une perfusion posée sans information et des décès pendant l'attente de résultats ; le coût global de ce manque n'est pas mesuré à ce jour.

## Preuves

- Témoignage du porteur : lors d'un accident, une perfusion posée en urgence par des sapeurs-pompiers sans information sur le blessé a contribué à son décès. Cas non documenté (date, lieu, structure) : TBD — à valider par documentation du cas par le porteur (question Q5).
- Témoignage du porteur : à l'arrivée à l'hôpital, il faut refaire des examens, dont le groupe sanguin, et des patients meurent pendant l'attente. Hypothèse — à valider par chronométrage et revue de dossiers d'urgence sur les sites pilotes, avant le pilote (mesure de départ).
- Recherche documentaire (30 novembre 2026) : aucun projet national de fiche d'urgence accessible aux secouristes trouvé en Côte d'Ivoire ; aucune base nationale des groupes sanguins des patients trouvée. À confirmer auprès de la DISD et du CNTS.
- Chiffres de contexte, qui situent l'enjeu sans mesurer le problème : environ 40 000 interventions du GSPM en 2025 (presse) ; plus de 12 000 accidents et près de 1 300 décès sur les routes en 2024 selon l'OSER (presse, attribution à vérifier) ; environ 1 250 poches de sang distribuées par jour par le CNTS en 2025 (presse).
- Nombre de décès ou d'incidents évitables : Hypothèse — à valider par revue des dossiers d'urgence des sites pilotes avec le médecin référent.

## Utilisateurs

- **Principaux** : secouristes et sapeurs-pompiers du GSPM sur le lieu de l'intervention ; équipes du SAMU (régulateur avant l'arrivée, équipe sur place) ; urgentistes des CHU à l'accueil d'un patient inconscient ou incapable de s'exprimer. Déclencheur : une prise en charge urgente d'une personne dont l'état de santé est inconnu.
- **Alimentateurs nécessaires** (sans eux la fiche est vide) : médecins traitants qui valident la fiche, laboratoires et CNTS qui fournissent le groupe sanguin validé, pharmacies pour les délivrances.
- **Bénéficiaires** : patients, en priorité ceux atteints de drépanocytose, diabète, insuffisance rénale, épilepsie, allergie grave ou sous anticoagulant.
- **Pas pour** : les administrateurs et autorités de contrôle n'accèdent pas au contenu médical nominatif ; aucun usage par les assureurs, employeurs ou à des fins commerciales ; pas un outil de facturation ni de remboursement (reste à la CNAM).

## Hypothèse

Nous pensons qu'**une fiche d'urgence nationale, retrouvée par le numéro CMU, sourcée et datée, lisible même sans réseau fiable** permettra d'**éviter les gestes contre-indiqués et de réduire le délai avant le premier acte adapté** pour **les secouristes, le SAMU et les urgentistes**.
Nous saurons que nous avons raison quand **95 % des consultations afficheront la fiche en 10 secondes au plus (cible proposée), qu'elle sera consultée lors d'une part des prises en charge urgentes à fixer après mesure de départ, et qu'aucun événement grave ne sera imputé à une donnée affichée**.

## Indicateurs de réussite

| Indicateur | Cible | Mode de mesure |
|---|---|---|
| Fiche d'urgence disponible à temps (I1, O1) | 95 % des consultations en 10 s au plus, fin du pilote (cible proposée) | Horodatage de la demande et de l'affichage dans les journaux |
| Accès en mode dégradé (O2) | 90 % des tests terrain réussis (cible proposée) | Tests terrain sans réseau ou réseau insuffisant |
| Groupe sanguin validé et sourcé (I2, O3) | 60 % des dossiers ouverts dans le pilote (cible proposée) | Base du pilote, source laboratoire ou CNTS et date |
| Allergies et traitements renseignés (I2, O4) | 80 % des fiches (cible proposée) | Base du pilote, « aucune connue » compté comme renseigné |
| Usage en urgence (I3, O6) | TBD — à valider par mesure du volume d'interventions de la zone pilote (ordre de grandeur proposé : 50 %, hypothèse) | Journaux rapprochés des registres du SAMU, du GSPM et des urgences |
| Délai avant transfusion (O8) | TBD — à valider par mesure de la situation de départ dans le service pilote | Comparaison avec et sans fiche disponible |
| Bris de glace revus (I4, O7) | 100 % revus sous 72 h (exigence) | Journal d'audit et comité de revue des accès |
| Événements graves imputables (I4) | Zéro (hypothèse) ; un événement confirmé suspend l'extension | Système de déclaration des événements indésirables des sites |
| Utilité perçue | 70 % des utilisateurs du pilote (cible proposée, seuil à fixer) | Enquête auprès des utilisateurs du pilote |

Toutes les cibles sont des propositions sans référence nationale ; elles sont à confirmer avec le ministère après la mesure de départ.

## Périmètre

**MVP** : une fiche d'urgence minimale (identité, personne à prévenir, groupe sanguin avec mention « validé » ou « déclaratif », allergies, maladies à risque, traitements en cours, « à faire, à éviter » validé par un médecin, date et validateur), consultable en quelques secondes par un professionnel authentifié à partir du numéro CMU, avec un accès d'urgence justifié, tracé et contrôlé a posteriori, et une lecture possible sans réseau fiable. Testée dans un pilote réunissant un CHU d'Abidjan, le SAMU, une compagnie du GSPM, une structure du CNTS et une pharmacie ou un laboratoire. Contenu exact de la fiche : TBD — à valider par atelier avec le SAMU, le GSPM, le CNTS et un comité médical.

**Hors périmètre**
- Remplacer le DPI ou les logiciels hospitaliers : le projet s'y connecte (éviter un système concurrent, risque R01).
- Décider à la place du soignant ou autoriser une transfusion sur le seul groupe affiché : règles transfusionnelles maintenues (H4).
- Facturation, remboursement, cotisations CMU : rôle de la CNAM.
- Gestion des stocks de poches de sang : rôle du CNTS.
- Téléconsultation, prise de rendez-vous, stockage d'imagerie : reportés, sauf décision ultérieure.
- Enrôlement CMU et délivrance de la CNI : rôle de la CNAM et de l'ONECI.
- Toute exploitation commerciale des données.
- Pour le MVP, reportés à après le pilote : dossier de santé complet, espace patient complet, alertes automatiques d'interactions (S4), réutilisation de la feuille de soins (S6), messages vocaux en langues nationales (S7). Raison : non nécessaires pour tester l'hypothèse d'urgence. Ce report est une proposition de la commande, TBD — à valider par le porteur.

## Jalons de livraison

| N° | Jalon | Résultat visible | Statut | Plan |
|---|---|---|---|---|
| 0 | Dossier de projet remis | Le porteur valide le dossier et le support de présentation au ministère | in-progress | — |
| 1 | Étude et cadrage | Le ministère décide de lancer ; positionnement avec la DISD tranché ; conventions et dossier ARTCI engagés ; mesure de départ faite | pending | — |
| 2 | Pilote | Les secouristes, le SAMU et les urgentistes du pilote consultent des fiches réelles en intervention | pending | — |
| 3 | Extension régionale | Décision « Go extension » prise sur les indicateurs I1 à I4 ; d'autres régions accèdent à la fiche | pending | — |
| 4 | Généralisation nationale | Tout intervenant d'urgence authentifié du pays accède à la fiche | pending | — |

Durée, zone et dates du pilote : TBD — à valider par le planning (Houphouet) et le ministère.

## Questions ouvertes

- [ ] Le NNI reste-t-il une simple clé de recherche secondaire derrière le numéro CMU, et la CNAM ou l'ONECI ont-elles été contactées ? (Q1)
- [ ] Module national d'urgence relié au DPI, ou plateforme distincte ? Un résumé patient national est-il déjà prévu dans le plan de santé digitale 2026-2030 de la DISD ? (Q2)
- [ ] Qui finance l'étude, le pilote et l'exploitation, et quel rôle FOR LIFE garde-t-il après l'adoption ? (Q3)
- [ ] Le nom « Carnet Vital CI » est-il retenu ? (Q4)
- [ ] Le cas de l'accident peut-il être documenté, ainsi que d'autres cas ? (Q5)
- [ ] Le CNTS dispose-t-il d'une base de groupages de patients exploitable ? (hypothèse A3, non confirmée)
- [ ] Régime ARTCI applicable (déclaration ou autorisation) et base légale du bris de glace et de l'hébergement ?
- [ ] Le patient peut-il s'opposer à l'avance à l'accès d'urgence ? Règle d'affichage du VIH sur la fiche ? Cadre légal des directives du patient ?
- [ ] Que montrer pour un patient sans carte CMU sur lui (environ 22,7 millions d'enrôlés pour près de 10 millions de cartes distribuées selon la presse) ?
- [ ] Quelle forme du mode dégradé retenir (support remis au patient, fiche hors ligne, message court) ? Arbitrage à faire avec le GSPM et le SAMU, détail renvoyé à `/plan`.
- [ ] Combien d'établissements utilisent réellement le DPI ? Les sources du dossier divergent (258 selon une source, 203 selon une autre) : à vérifier auprès de la DISD.

## Risques

| Risque | Probabilité | Impact | Parade |
|---|---|---|---|
| Projet jugé redondant avec le DPI, non adopté (R01) | Forte | Fort | Rencontrer la DISD en phase 1 ; se présenter comme module d'urgence alimenté par le DPI |
| Donnée fausse ou périmée conduisant à un geste dangereux (R02) | Moyenne | Fort | Source et date obligatoires, mention « déclaratif », validation du groupe par laboratoire ou CNTS |
| Mauvais patient affiché (R04) | Moyenne | Fort | Vérification croisée de l'identité, règles d'identito-vigilance |
| Excès de confiance : transfusion sur le groupe affiché (R08) | Moyenne | Fort | Message bloquant, formation, protocole validé avec le CNTS |
| Accès illégitime ou fuite de données de santé (R03) | Moyenne | Fort | Comptes nominatifs, authentification forte, revue de chaque bris de glace |
| Autorisation ARTCI tardive ou refusée (R05) | Moyenne | Fort | Dossier ARTCI préparé en phase 1 avec un juriste |
| Pas de financement après le pilote (R06) | Moyenne | Fort | Chiffrer l'exploitation en phase 1 ; s'inscrire dans les programmes nationaux de santé numérique |
| Fiches vides, donc inutiles (R10) | Forte | Moyen | Alimentation depuis le DPI, les laboratoires et le CNTS ; suivi mensuel de la complétude |
| Outil non utilisé sur le terrain (R09) | Forte | Moyen | Ateliers utilisateurs dès la phase 1, pas de double saisie |
| Pas de réseau au moment de l'urgence (R11) | Forte | Moyen | Mode dégradé, procédure papier de repli |
| Partenaires (CNAM, ONECI, CNTS) qui tardent à ouvrir l'accès (R13) | Forte | Moyen | Conventions en phase 1 ; pilote avec saisie manuelle contrôlée |

Registre complet (20 risques) : `.projet/risques.md`.

---
*Statut : BROUILLON — exigences seulement. Planification de la mise en œuvre à faire avec `/plan`.*

---

## Rapport à l'utilisateur

```
PRD créé : ecc-edition/01-prd.md
  (emplacement par défaut de la commande : .claude/prds/carnet-vital-ci.prd.md)

Problème :   les intervenants d'urgence soignent des patients inconscients sans connaître
             allergies, traitements, maladies à risque ni groupe sanguin.
Hypothèse :  une fiche d'urgence nationale par numéro CMU, sourcée et lisible sans réseau,
             évite les gestes contre-indiqués et réduit les délais (95 % en 10 s au plus, proposé).
MVP :        fiche d'urgence minimale + accès d'urgence tracé + mode dégradé, testés dans un
             pilote CHU, SAMU, GSPM, CNTS, pharmacie ou laboratoire.

État de validation :
  Problème      hypothèse (témoignages du porteur, aucune donnée nationale)
  Utilisateurs  concrets (GSPM, SAMU, urgentistes des CHU)
  Indicateurs   partiellement définis (cibles proposées ; usage et délai de transfusion TBD)

Questions ouvertes : 11

Étape suivante : /plan ecc-edition/01-prd.md
  → /plan prendra le prochain jalon en attente et produira un plan de mise en œuvre.
```
