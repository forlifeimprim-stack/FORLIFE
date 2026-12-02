# FORLIFE COM' — Fiches de poste

**Employeur :** FORLIFE COM' (start-up numérique en création), Bingerville — montée de la colline du Collège Saint Cyrille.
**Contact recrutement :** forlifeimprim@gmail.com · WhatsApp +225 07 49 56 70 82 (à remplacer par l'adresse professionnelle dès sa création).
**Salaires :** montants bruts mensuels indicatifs en FCFA, à confronter au marché d'Abidjan et à la convention collective applicable (à vérifier) ; tous supérieurs au SMIG (75 000). Contrats soumis au Code du travail ivoirien ; période d'essai selon catégorie (durées à vérifier).

| Poste | Arrivée prévue | Contrat | Salaire brut indicatif |
|---|---|---|---:|
| Développeur·se full-stack (× 2) | 11 janvier et 1er février 2027 | CDI (ou CDD 12 mois) | 350 000 – 550 000 |
| Designer UI/UX & marketing | 11 janvier 2027 (mi-temps jusqu'en avril) | CDD puis CDI | 250 000 – 380 000 (temps plein) |
| Chargé·e support & implantation | 1er mars 2027 | CDI | 180 000 – 250 000 |
| Commercial·e secteur public | Janvier 2028 (An 2) | CDI | 300 000 – 450 000 fixe + variable |

**Pour tous les postes :** nous recrutons sur les compétences démontrées, pas sur le diplôme seul ; candidatures féminines vivement encouragées ; aucun frais demandé aux candidats.

---

## 1. Développeur·se full-stack (PHP/Laravel – Vue.js)

### Annonce (prête à publier)
> **FORLIFE COM' recrute deux développeur·ses full-stack à Bingerville.**
> Nous construisons FORLIFE École (gestion scolaire avec paiement Mobile Money) et FORLIFE Gestion (facturation, caisse, stock pour PME). Vous travaillerez sur des logiciels utilisés chaque jour par des écoles et des commerçants ivoiriens, avec un vrai impact. Stack : Laravel, PostgreSQL, Vue 3 (PWA), Docker. Poste basé à Bingerville, CDI, 350 000 à 550 000 FCFA brut selon expérience.
> Envoyez votre CV + un lien GitHub ou un projet que vous avez réalisé à [adresse] avant le [date]. Objet : « Dev full-stack ».

### Missions
- Concevoir et développer les fonctionnalités des MVP (API Laravel, interfaces Vue 3) en sprints de 2 semaines.
- Intégrer les services externes : agrégateur Mobile Money (webhooks, rapprochement), API WhatsApp Business, SMS, génération de PDF.
- Écrire les tests automatisés (unitaires et fonctionnels) et faire relire son code (revue obligatoire).
- Construire le mode hors-ligne (service worker, IndexedDB, synchronisation).
- Participer au déploiement, à la supervision et aux sauvegardes ; corriger les incidents de niveau 2.
- Encadrer les stagiaires (pour le développeur n° 1 : rôle de **lead technique**, choix d'architecture, revue de code).
- Participer aux projets sur mesure (sites web, automatisations) selon le plan de charge.

### Profil
| Indispensable | Apprécié |
|---|---|
| 2 ans d'expérience minimum en développement web (1 an pour le poste n° 2) | Expérience Mobile Money (CinetPay, PayDunya, API opérateurs) |
| PHP 8 et Laravel (ou framework MVC équivalent), SQL | PostgreSQL, Redis, files d'attente |
| JavaScript moderne, un framework (Vue, React) | PWA, mode hors-ligne |
| Git, GitHub, travail en équipe | Docker, CI/CD, Linux |
| Rigueur sur la sécurité (injections, authentification) | Tests automatisés (PHPUnit / Pest) |
| Français écrit clair | Anglais technique |

**Lead technique (poste n° 1) :** 4 ans d'expérience, a déjà mis une application en production et l'a maintenue.

### Test technique (4 heures, à la maison ou sur place, rémunéré 20 000 FCFA s'il est rendu)
**Sujet : « Mini-caisse scolaire »**
1. API Laravel : élèves, échéances de scolarité, paiements.
2. Point d'entrée **webhook de paiement** simulé : vérifier une signature HMAC, rendre le traitement **idempotent** (le même webhook reçu 3 fois ne crée qu'un paiement), affecter le paiement à l'échéance la plus ancienne.
3. Un écran (Vue ou Blade) listant les élèves avec leur reste à payer.
4. Au moins 3 tests automatisés.
5. Un README : comment lancer le projet, choix faits, ce qui manque.

**Barème (sur 20) :** fonctionne et se lance facilement (4) · idempotence et signature correctes (5) · qualité et lisibilité du code (4) · tests (3) · README et honnêteté sur les limites (2) · interface (2).
**Entretien de restitution (30 min) :** le candidat explique son code ; on lui demande d'ajouter en direct le paiement partiel.

### Grille d'entretien (noter de 1 à 5)
| Critère | Questions | Note |
|---|---|---|
| Expérience réelle | « Racontez une application que vous avez mise en production. Qu'est-ce qui a cassé, comment l'avez-vous réparé ? » | /5 |
| Sécurité | « Comment empêcher un utilisateur d'une école de voir les données d'une autre école ? » | /5 |
| Fiabilité des paiements | « Le webhook n'arrive jamais : que se passe-t-il pour le parent ? Que faites-vous ? » | /5 |
| Contexte local | « Comment rendre l'application utilisable en 3G instable sur un petit Android ? » | /5 |
| Travail en équipe | « Un collègue rejette votre code en revue. Comment réagissez-vous ? » | /5 |
| Autonomie et apprentissage | « Quelle technologie avez-vous apprise seul·e cette année ? Comment ? » | /5 |
| Motivation | « Pourquoi une start-up à Bingerville plutôt qu'une grande entreprise au Plateau ? » | /5 |

**Décision :** test ≥ 12/20 **et** entretien ≥ 24/35, aucun critère à 1. Prise de références auprès de 2 anciens employeurs ou clients.

---

## 2. Designer UI/UX & marketing

### Annonce
> **FORLIFE COM' recrute un·e designer UI/UX & marketing.** Vous dessinerez les écrans de nos logiciels (écoles, PME, collectivités) pour qu'ils soient simples pour tous, et vous porterez notre image : réseaux sociaux, vidéos, plaquettes. Mi-temps jusqu'en avril 2027, puis temps plein. Envoyez votre portfolio (Figma, Behance ou PDF).

### Missions
- **UX/UI (60 %)** : entretiens utilisateurs avec le fondateur, parcours, maquettes Figma, prototypes cliquables, tests avec les écoles et PME pilotes, système de design (composants, couleurs, typographie Poppins, accessibilité).
- **Marketing (40 %)** : calendrier éditorial, visuels et vidéos courtes (matériel vidéo et drone de FORLIFE, voix off IA « FOR LIFE voix off »), plaquettes, page produits du site, dossiers de candidature (pitch deck), événements.
- Mesurer : abonnés, portée, demandes de démo générées.

### Profil
- Portfolio montrant **au moins un projet d'interface** (application ou site) et des créations marketing.
- Maîtrise de Figma ; Adobe ou Canva ; montage vidéo simple (CapCut, Premiere).
- Sens du terrain : capable d'observer une secrétaire d'école et de simplifier un écran pour elle.
- Bonne plume en français.
- Apprécié : notions HTML/CSS, Meta Ads, motion design.

### Test pratique (3 heures)
1. Redessiner l'écran « encaisser un paiement de scolarité » pour un smartphone (à partir d'une capture de tableur fournie) : 2 écrans Figma.
2. Créer un visuel Facebook annonçant le programme « écoles fondatrices » aux couleurs FORLIFE.
**Barème (sur 20) :** clarté et simplicité (6) · respect de la charte (4) · justification des choix (4) · lisibilité sur petit écran et contraste (3) · accroche marketing (3).

### Grille d'entretien (1 à 5)
| Critère | Question |
|---|---|
| Démarche UX | « Comment savez-vous qu'un écran est réussi ? » |
| Empathie utilisateur | « Comment concevoir pour un utilisateur peu à l'aise avec le numérique ? » |
| Marketing | « Quelle publication de marque ivoirienne vous a marqué·e cette année, et pourquoi ? » |
| Organisation | « Comment partagez-vous votre temps entre un sprint produit et une campagne urgente ? » |
| Collaboration | « Un développeur dit que votre maquette est irréalisable. Que faites-vous ? » |

---

## 3. Chargé·e de support & implantation clients

### Annonce
> **FORLIFE COM' recrute un·e chargé·e de support & implantation.** Vous installez nos logiciels chez les écoles et commerces, formez leurs équipes et répondez à leurs questions sur WhatsApp et au téléphone. Profil patient, pédagogue, à l'aise avec Excel et le terrain. Basé à Bingerville, déplacements en Abidjan Est. 180 000 à 250 000 FCFA brut + forfait transport et communication.

### Missions
- **Implantation** : récupérer et nettoyer les fichiers Excel des clients, importer les données, paramétrer (classes, frais, produits), former le personnel sur place (sessions de 2 h), suivre les 30 premiers jours.
- **Support niveau 1** : répondre sur WhatsApp, téléphone et e-mail selon les délais du processus support ; créer et suivre les tickets ; escalader au niveau 2 avec un ticket complet.
- Rédiger et tenir à jour la base de connaissances (fiches pas-à-pas, vidéos courtes).
- Recueillir les retours des utilisateurs et les remonter à l'équipe produit chaque semaine.
- Aider aux démonstrations et aux journées portes ouvertes des écoles (aide au paiement Mobile Money des parents).
- Suivre les indicateurs : délai de mise en service, tickets, satisfaction.

### Profil
- BTS / licence (gestion, informatique de gestion, communication) ou expérience équivalente ; 1 an en service client, formation ou secrétariat d'école apprécié.
- Excel courant (tri, filtres, recherche de doublons).
- Excellente expression orale ; patience ; le dioula ou une autre langue locale est un plus.
- Permis A ou B apprécié.

### Mise en situation (1 h)
1. **Jeu de rôle (15 min)** : une économe appelle, énervée : « Un parent dit avoir payé par Orange Money mais je ne vois rien ! » — le candidat doit rassurer, poser les bonnes questions (numéro, heure, référence), expliquer la suite.
2. **Excel (20 min)** : nettoyer une liste de 80 élèves (doublons, numéros mal formatés, classes mal orthographiées).
3. **Pédagogie (15 min)** : expliquer à l'évaluateur, comme à une secrétaire, comment envoyer un reçu par WhatsApp.
**Barème (sur 20) :** calme et empathie (6) · méthode de diagnostic (5) · Excel (5) · clarté pédagogique (4).

---

## 4. Commercial·e grands comptes / secteur public (recrutement prévu fin 2027 pour janvier 2028)

### Annonce
> **FORLIFE COM' recrute un·e commercial·e grands comptes / secteur public.** Vous développerez nos solutions numériques auprès des mairies, directions régionales, établissements publics et grandes entreprises : prospection, rendez-vous avec les décideurs, réponses aux appels d'offres, partenariats avec des intégrateurs. Fixe 300 000 à 450 000 FCFA brut + variable sur les contrats signés.

### Missions
- Cartographier les collectivités et administrations d'Abidjan Est puis du Grand Abidjan : décideurs, budgets, calendrier budgétaire, projets numériques.
- Obtenir des audiences, présenter les démonstrateurs, transformer les besoins en notes de proposition.
- Assurer la **veille des marchés publics** (DGMP / SIGMAP, journaux officiels, bailleurs) et piloter les réponses aux appels d'offres avec l'équipe technique (processus dédié).
- Monter des **consortiums** avec des intégrateurs et des opérateurs pour les marchés importants.
- Suivre l'exécution administrative des contrats (bons de commande, attestations de service fait, paiements).
- Tenir le CRM et le prévisionnel de ventes.

### Profil
- 4 ans d'expérience en vente B2B ou B2G, dont au moins une vente à une administration ou collectivité ivoirienne.
- Connaissance du **Code des marchés publics** et des procédures (cotations, appels d'offres, dossiers administratifs).
- Réseau dans les collectivités ou administrations apprécié ; éthique irréprochable (aucune pratique de corruption — clause de conformité dans le contrat).
- Aisance rédactionnelle (offres techniques), présentation, négociation.

### Rémunération variable (proposition)
- 5 % de la marge brute sur projets publics encaissés ; 1 mois d'abonnement pour chaque abonnement SaaS d'administration signé ; plafond annuel = 6 mois de fixe.

### Grille d'entretien (1 à 5)
| Critère | Question |
|---|---|
| Expérience secteur public | « Racontez un marché public que vous avez remporté : étapes, durée, difficultés. » |
| Procédures | « Quelle différence entre une demande de cotation et un appel d'offres ouvert ? Quels documents administratifs prépare-t-on ? » |
| Éthique | « Un interlocuteur vous demande une "facilitation". Que faites-vous ? » (réponse attendue : refus et remontée immédiate) |
| Prospection | « Comment obtenez-vous un rendez-vous avec un maire que vous ne connaissez pas ? » |
| Cycle long | « Comment gardez-vous un dossier vivant pendant 9 mois ? » |
| Chiffres | « Quel chiffre d'affaires et quelle marge avez-vous générés l'an dernier ? » |

**Étude de cas (1 h 30) :** préparer en 5 diapositives une proposition de démonstrateur « recouvrement des taxes de marché par Mobile Money » pour une commune de 100 000 habitants, puis la présenter (15 min) au fondateur jouant le Secrétaire général.

---

## 5. Processus de recrutement commun

1. Publication (LinkedIn, Educarriere, Emploi.ci, écoles : ESATIC, INP-HB, UVCI ; groupes tech ; bouche-à-oreille).
2. Tri sur dossier sous 5 jours ; réponse à **tous** les candidats.
3. Appel de présélection de 15 min (motivation, prétentions, disponibilité).
4. Test pratique.
5. Entretien final avec le fondateur (+ évaluateur technique externe pour les développeurs).
6. Références, offre écrite, contrat, déclaration CNPS.
7. **Intégration :** poste prêt le jour 1, accès nominatifs, présentation de la charte de développement et de la sécurité, objectifs à 30, 60 et 90 jours, point hebdomadaire pendant la période d'essai.
