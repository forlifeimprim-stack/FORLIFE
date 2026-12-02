# FORLIFE COM' — Spécifications fonctionnelles des MVP

**Produits :** FORLIFE École (gestion scolaire) · FORLIFE Gestion (facturation, caisse, stock) · fiche courte FORLIFE Connect
**Version :** 0.1 — décembre 2026 · **Référence :** `00_CADRAGE_HYPOTHESES.md`, `Plan_90_jours.md`
**Statut :** à valider par le fondateur, puis par 2 écoles et 2 PME lors de la découverte terrain (tâche F1, janvier 2027).

> Convention : **Must** = sans cela, on ne met pas en production chez les pilotes. **Should** = attendu pour la v1.0 (fin avril 2027). **Could** = si le temps le permet. **Won't** = exclu de cette version (mais l'architecture doit le permettre).

---

## Partie 0 — Principes communs aux deux produits

1. **Mobile d'abord, faible connexion d'abord.** Utilisable sur un Android d'entrée de gamme (2 Go de RAM, écran 5,5") en 3G instable. Page d'accueil < 300 Ko, temps d'affichage < 3 s en 3G.
2. **Mobile Money natif.** Orange Money, MTN MoMo, Moov Money et Wave via un agrégateur ; l'argent va **directement sur le compte marchand du client** (école ou PME), jamais sur un compte FORLIFE.
3. **WhatsApp et SMS comme canaux principaux** ; e-mail en complément.
4. **Français simple**, montants en FCFA sans décimales, dates au format jj/mm/aaaa, numéros au format +225 XX XX XX XX XX.
5. **Multi-établissements** : un seul logiciel pour toutes les écoles et PME clientes, données strictement cloisonnées ; un groupe scolaire peut gérer plusieurs sites.
6. **Traçabilité** : toute opération sur l'argent ou les notes est journalisée (qui, quoi, quand, avant/après) et aucune pièce financière n'est supprimée (annulation par écriture inverse).

---

## Partie 1 — FORLIFE École

### 1.1 Problème

Les écoles privées de Bingerville et d'Abidjan Est suivent inscriptions, scolarités et notes sur registres papier, Excel et WhatsApp. Conséquences observées : impayés mal suivis (souvent 20 à 40 % des scolarités en retard — hypothèse à confirmer en découverte), files d'attente à la caisse en début de trimestre, erreurs et retards dans les bulletins, fraude sur les reçus, parents mal informés. Les logiciels existants sont souvent installés en local (pertes de données), chers ou sans Mobile Money.

### 1.2 Objectifs mesurables (fin du pilote, juin 2027)

| Objectif | Cible pilote | Cible ambitieuse |
|---|---|---|
| Part des scolarités payées par Mobile Money | ≥ 30 % des montants encaissés | 50 % |
| Taux de recouvrement à échéance (vs situation de départ) | + 10 points | + 20 points |
| Temps de production des bulletins d'une classe | < 30 min après saisie des notes | < 10 min |
| Parents joignables (numéro valide) | ≥ 90 % des élèves | 98 % |
| Écoles pilotes prêtes à payer | 2 sur 3 | 3 sur 3 |

### 1.3 Hors périmètre du MVP (Won't)

- Emploi du temps et gestion des salles (complexe, faible lien avec le paiement).
- Paie des enseignants (relève d'un logiciel de paie ; risque réglementaire).
- Application mobile native (la PWA suffit ; empaquetage Android prévu en octobre 2027).
- Cahier de textes, devoirs en ligne, e-learning.
- Interface avec les systèmes du ministère de l'Éducation nationale (à étudier quand l'API existera).

### 1.4 Personas

| Persona | Contexte | Ce qu'il/elle veut | Crainte |
|---|---|---|---|
| **M. Yao, fondateur-directeur** d'un groupe scolaire (maternelle–primaire–collège, 450 élèves) | Smartphone Android, peu de temps, décide seul de l'achat | Savoir chaque soir combien est rentré et qui doit encore | Perdre le contrôle de l'argent, logiciel compliqué pour son personnel |
| **Mme Koné, secrétaire-comptable (économe)** | PC de bureau partagé, Excel, cahier de caisse | Encaisser vite, sortir des reçus et la liste des impayés sans recompter | Erreurs de caisse qui lui sont reprochées |
| **M. Bamba, professeur principal** | Smartphone, enseigne dans 2 écoles, connexion limitée | Saisir ses notes une fois, même sans réseau | Double saisie, retards de bulletins imputés aux enseignants |
| **Mme Aka, parent d'élève** (2 enfants) | Paie souvent par Orange Money ou Wave, WhatsApp quotidien | Payer sans se déplacer, recevoir un reçu fiable, voir les notes | Payer et que l'école dise ne pas avoir reçu |

### 1.5 User stories priorisées (MoSCoW)

#### Paramétrage et structure
| ID | Priorité | User story | Critères d'acceptation |
|---|---|---|---|
| E-01 | Must | En tant que directeur, je veux créer mon école (nom, logo, cycles, année scolaire) pour démarrer sans aide technique. | Assistant en 4 étapes ; année scolaire « 2026-2027 » par défaut ; découpage **trimestres ou semestres** au choix. |
| E-02 | Must | En tant qu'économe, je veux créer les classes et niveaux (PS à Terminale) et leurs effectifs. | Classes rattachées à un niveau et un cycle ; copie possible d'une année sur l'autre. |
| E-03 | Must | En tant que directeur, je veux donner des accès par rôle (directeur, économe/caissier, secrétaire, enseignant, parent). | Un enseignant ne voit que ses classes et matières ; un caissier ne peut pas modifier un tarif. |
| E-04 | Should | En tant que fondateur d'un groupe scolaire, je veux gérer plusieurs sites dans un seul compte. | Tableau de bord consolidé + filtre par site. |

#### Élèves et inscriptions
| ID | Priorité | User story | Critères d'acceptation |
|---|---|---|---|
| E-10 | Must | En tant que secrétaire, je veux importer la liste des élèves depuis Excel pour ne pas tout ressaisir. | Modèle Excel fourni ; rapport d'erreurs ligne par ligne ; doublons détectés (nom + date de naissance + parent). |
| E-11 | Must | En tant que secrétaire, je veux inscrire ou réinscrire un élève avec ses responsables (2 maximum) et leurs numéros. | Numéro ivoirien validé (10 chiffres) ; matricule national facultatif ; statut affecté/non affecté de l'État. |
| E-12 | Must | En tant qu'économe, je veux qu'un élève inscrit reçoive automatiquement ses frais selon sa classe. | Échéancier généré à l'inscription ; remise fratrie ou bourse appliquée avec motif. |
| E-13 | Should | En tant que parent, je veux pré-inscrire mon enfant en ligne pour éviter la file d'attente. | Formulaire public + paiement des frais d'inscription ; validation par la secrétaire. (Prévu pour la rentrée 2027.) |
| E-14 | Could | En tant que secrétaire, je veux éditer des certificats de scolarité. | PDF avec QR code de vérification. |

#### Frais, caisse et paiement Mobile Money
| ID | Priorité | User story | Critères d'acceptation |
|---|---|---|---|
| E-20 | Must | En tant qu'économe, je veux définir les frais par niveau (inscription, scolarité en tranches, cantine, transport, tenue, APE/COGES) avec leurs échéances. | Rubriques libres ; tranches avec date limite ; frais obligatoires ou optionnels. |
| E-21 | Must | En tant que caissier, je veux encaisser un paiement en espèces et imprimer/envoyer un reçu. | Reçu numéroté sans trou, non modifiable ; envoi WhatsApp ou SMS au parent ; impression A5 ou ticket 58 mm. |
| E-22 | Must | En tant que parent, je veux payer la scolarité par Mobile Money depuis un lien reçu par SMS/WhatsApp. | Lien de paiement par élève et par échéance ; montant libre ≥ 1 000 ou montant de l'échéance ; reçu automatique dès confirmation. |
| E-23 | Must | En tant qu'économe, je veux voir en temps réel les paiements Mobile Money reçus et leur état. | Statuts : initié, confirmé, échoué, remboursé ; rapprochement avec le relevé de l'agrégateur. |
| E-24 | Must | En tant que directeur, je veux la liste des impayés par classe et par échéance. | Export Excel/PDF ; tri par montant ; total général. |
| E-25 | Must | En tant qu'économe, je veux clôturer la caisse chaque jour. | Total espèces attendu vs compté ; écart justifié ; journal non modifiable après clôture. |
| E-26 | Should | En tant qu'économe, je veux annuler un reçu erroné. | Annulation avec motif obligatoire, par un rôle habilité, création d'une pièce d'annulation ; reçu d'origine conservé et marqué « annulé ». |
| E-27 | Could | En tant que parent, je veux payer pour mes 2 enfants en une seule opération. | Répartition automatique par ancienneté de l'échéance. |

#### Communication parents (SMS / WhatsApp)
| ID | Priorité | User story | Critères d'acceptation |
|---|---|---|---|
| E-30 | Must | En tant qu'économe, je veux envoyer des relances d'impayés automatiques avant et après l'échéance. | J-7, J0, J+7 (paramétrable) ; message avec montant dû et lien de paiement ; arrêt automatique dès paiement. |
| E-31 | Must | En tant que directeur, je veux envoyer un message à toute l'école, un niveau ou une classe. | Choix du canal ; aperçu du coût en SMS avant envoi ; historique des envois et statuts de remise. |
| E-32 | Should | En tant que parent, je veux recevoir les notes de composition et le bulletin de mon enfant. | Notification + lien sécurisé (code à usage unique) vers le bulletin PDF. |
| E-33 | Could | En tant que surveillant, je veux signaler une absence au parent le jour même. | Saisie en 3 clics ; message automatique. |

#### Notes et bulletins
| ID | Priorité | User story | Critères d'acceptation |
|---|---|---|---|
| E-40 | Must | En tant que directeur des études, je veux définir matières, coefficients et barème par niveau. | Notes sur 10 ou sur 20 selon le niveau ; coefficients ; regroupement en pôles possible. |
| E-41 | Must | En tant qu'enseignant, je veux saisir les notes d'une évaluation pour toute la classe, même hors connexion. | Grille rapide clavier/tactile ; sauvegarde locale ; synchronisation automatique au retour du réseau ; indicateur « non synchronisé ». |
| E-42 | Must | En tant que directeur des études, je veux calculer moyennes, rangs et appréciations automatiquement. | Règles § 1.7 ; recalcul à chaque modification ; verrouillage de la période après validation. |
| E-43 | Must | En tant que secrétaire, je veux générer les bulletins PDF de toute une classe en un clic. | Modèle avec en-tête de l'école, logo, cachet et signature scannés ; QR code de vérification ; impression A4 recto. |
| E-44 | Should | En tant que directeur, je veux personnaliser le modèle de bulletin (mentions, distinctions, décision de fin d'année). | 3 modèles de base (primaire, collège, lycée). |
| E-45 | Could | En tant que directeur, je veux des statistiques par classe (moyenne, taux de réussite, meilleure note). | Graphique simple par période. |

#### Tableau de bord
| ID | Priorité | User story | Critères d'acceptation |
|---|---|---|---|
| E-50 | Must | En tant que directeur, je veux voir chaque soir encaissements du jour, du mois et reste à recouvrer. | Écran unique lisible sur smartphone ; résumé WhatsApp quotidien à 19 h (optionnel). |
| E-51 | Should | En tant que directeur, je veux comparer recouvrement par classe et par mois. | Graphique en barres ; export. |

### 1.6 Parcours clés

**Parcours A — Paiement Mobile Money d'une tranche de scolarité**
1. J-7 avant l'échéance, le système envoie au parent : « Bonjour Mme Aka, la 2e tranche de scolarité de Koffi (CM2 A) — 75 000 FCFA — est due le 15/01. Payez ici : [lien]. Groupe scolaire Les Bâtisseurs. »
2. Le parent ouvre le lien (page légère < 100 Ko), voit l'élève, le montant, choisit son opérateur (Orange Money, MTN MoMo, Moov Money, Wave).
3. L'agrégateur demande la confirmation sur le téléphone du parent (code ou validation dans l'application).
4. L'agrégateur notifie FORLIFE par **webhook** ; FORLIFE vérifie la signature puis interroge l'API de l'agrégateur pour confirmer le statut.
5. Le paiement est affecté à l'échéance la plus ancienne ; reçu numéroté généré ; envoyé au parent par WhatsApp (ou SMS si échec) ; la relance J0 est annulée.
6. L'économe voit le paiement dans son tableau ; le directeur dans son résumé de 19 h.

**Parcours B — Bulletins de fin de trimestre**
1. Le directeur des études ouvre la période de saisie (dates de début/fin).
2. Les enseignants saisissent les notes (hors-ligne possible) ; un tableau indique les classes/matières complètes.
3. Le directeur des études contrôle les anomalies (notes manquantes, notes > barème), valide et verrouille la période.
4. Calcul automatique des moyennes, rangs, mentions ; génération des PDF par classe.
5. Impression à l'école et/ou envoi aux parents d'un lien sécurisé.

**Parcours C — Démarrage d'une école (onboarding)** : voir `Processus_operationnels.md` § 3 (objectif : école opérationnelle en 5 jours ouvrés).

### 1.7 Règles métier

**Paiements**
- R-P1 : un paiement n'est **confirmé** que lorsque le statut est validé par l'API de l'agrégateur (jamais sur la seule redirection du navigateur).
- R-P2 : **idempotence** — un identifiant de transaction ne peut être enregistré qu'une fois ; les webhooks répétés sont ignorés.
- R-P3 : paiement partiel autorisé ; affectation à l'échéance la plus ancienne non soldée, sauf choix explicite du caissier.
- R-P4 : trop-perçu conservé comme **avoir** sur le compte de l'élève, jamais rendu automatiquement.
- R-P5 : les **frais de l'agrégateur** (taux à vérifier, souvent 1,5 à 3,5 %) sont soit absorbés par l'école, soit ajoutés au montant payé par le parent — paramètre par école, affiché au parent avant paiement.
- R-P6 : chaque école dispose **de son propre compte marchand** (ou sous-compte) auprès de l'agrégateur ; FORLIFE ne détient jamais les fonds (évite le statut d'établissement de paiement — point à confirmer avec l'agrégateur et la réglementation BCEAO).
- R-P7 : rapprochement automatique quotidien avec le relevé de l'agrégateur ; tout écart crée une alerte.
- R-P8 : numérotation des reçus continue par école et par année scolaire (ex. `BAT-2627-000154`) ; aucun trou, aucune suppression.

**Notifications**
- R-N1 : envoi entre **7 h et 20 h** uniquement (file d'attente sinon).
- R-N2 : WhatsApp en priorité si le parent a accepté (opt-in enregistré à l'inscription) ; sinon SMS ; e-mail en complément.
- R-N3 : messages WhatsApp hors fenêtre de 24 h = **modèles pré-approuvés par Meta** (catégorie « utilitaire ») ; tarification par message à vérifier.
- R-N4 : SMS ≤ 160 caractères (sans accents si nécessaire pour éviter le découpage) ; nom d'expéditeur de l'école ou « FORLIFE ».
- R-N5 : chaque école a un **solde de crédits SMS/WhatsApp** ; alerte à 20 % ; blocage à zéro sauf messages de reçu.
- R-N6 : lien de désinscription des messages non essentiels (annonces), conformément à la protection des données.

**Notes et bulletins**
- R-B1 : moyenne de matière = moyenne des notes de la période (pondérées si l'évaluation a un poids) ; moyenne générale = Σ (moyenne matière × coefficient) / Σ coefficients des matières notées.
- R-B2 : arrondi au centième ; rang avec ex-aequo (« 3e ex »).
- R-B3 : élève sans note dans une matière : matière exclue du calcul et mention « NC » (non classé si plus de N matières manquantes, N paramétrable).
- R-B4 : mentions par défaut (paramétrables) : Félicitations ≥ 16 ; Tableau d'honneur + encouragements ≥ 14 ; Tableau d'honneur ≥ 12 ; Avertissement travail < 8,5 ; Blâme sur décision du conseil de classe.
- R-B5 : moyenne annuelle = moyenne des périodes (pondération paramétrable, ex. T1 = T2 = T3, ou T3 renforcé).
- R-B6 : après **verrouillage**, toute modification passe par le directeur des études, avec motif, et régénère le bulletin en version 2 (la v1 est conservée).
- R-B7 : la rétention du bulletin pour impayés est une **option désactivée par défaut** (pratique sensible pour les familles et à vérifier juridiquement) ; si l'école l'active, le bulletin reste consultable par l'école.
- R-B8 : chaque bulletin porte un **QR code** vers une page de vérification (nom, classe, moyenne) pour lutter contre les faux bulletins.

**Données personnelles (élèves mineurs)**
- R-D1 : données minimales (pas de religion, pas d'ethnie) ; photo facultative.
- R-D2 : consentement du responsable recueilli à l'inscription (case + date).
- R-D3 : export complet des données d'une école sur demande, et suppression sous 3 mois après résiliation (après export remis).

### 1.8 Indicateurs produit à suivre
Écoles actives / semaine · élèves gérés · part des paiements par Mobile Money · taux d'échec des paiements · messages envoyés et coût par école · bulletins générés · tickets de support par école.

---

## Partie 2 — FORLIFE Gestion

### 2.1 Problème
Les PME et commerces (quincailleries, boutiques, prestataires, pharmacies non hospitalières, restaurants) suivent ventes et stock dans des cahiers ou Excel, émettent des factures Word sans numérotation fiable, n'ont aucune vision des impayés et mélangent caisse et dépenses personnelles. Les obligations de **facture normalisée** de la DGI renforcent le besoin d'un outil fiable (exigences exactes à vérifier).

### 2.2 Objectifs mesurables (juin 2027)
- 10 PME pilotes actives chaque semaine ; ≥ 6 converties en payantes.
- Délai moyen de création d'une facture < 1 min.
- ≥ 20 % des factures payées via lien Mobile Money.
- Écart de stock constaté à l'inventaire < 5 %.

### 2.3 Hors périmètre du MVP (Won't)
Comptabilité générale complète (export vers le comptable à la place) · paie · e-commerce · multi-devises · gestion de production/fabrication · terminal de paiement par carte.

### 2.4 Personas
| Persona | Contexte | Ce qu'il/elle veut |
|---|---|---|
| **M. Diabaté, gérant de quincaillerie** (3 employés, Bingerville) | Smartphone, vend beaucoup à crédit à des artisans | Savoir qui lui doit quoi, ne plus perdre de stock |
| **Mlle Traoré, caissière** | Tablette ou PC au comptoir, coupures d'électricité | Encaisser vite, ticket imprimé, caisse qui tombe juste |
| **Mme N'Guessan, consultante / prestataire** | Ordinateur portable, clients entreprises | Devis et factures professionnels, relances automatiques |
| **Comptable externe** | Gère 20 TPE | Export propre des ventes, encaissements et TVA chaque mois |

### 2.5 User stories priorisées (MoSCoW)
| ID | Priorité | User story | Critères d'acceptation |
|---|---|---|---|
| G-01 | Must | En tant que gérant, je veux créer mon entreprise (raison sociale, RCCM, NCC, régime fiscal, logo) pour des factures conformes. | Mentions obligatoires sur les documents ; TVA 18 % activable (taux à vérifier selon régime). |
| G-02 | Must | En tant que gérant, je veux créer mes produits/services (prix, unité, TVA, stock initial) ou les importer d'Excel. | Import avec rapport d'erreurs ; code-barres facultatif. |
| G-03 | Must | En tant que gérant, je veux un fichier clients (nom, téléphone, entreprise, NCC). | Recherche par nom ou téléphone ; historique des achats. |
| G-04 | Must | En tant que prestataire, je veux faire un devis et le transformer en facture en un clic. | Statuts devis : brouillon, envoyé, accepté, refusé, expiré. |
| G-05 | Must | En tant que gérant, je veux émettre une facture numérotée et l'envoyer par WhatsApp avec un lien de paiement Mobile Money. | Numérotation continue `FAC-2027-00001` ; PDF ; lien de paiement ; statut payé/partiel/impayé. |
| G-06 | Must | En tant que caissière, je veux enregistrer une vente au comptoir rapidement, même sans connexion. | Recherche produit ; espèces, Mobile Money ou crédit client ; ticket 58 mm Bluetooth ; synchronisation ultérieure. |
| G-07 | Must | En tant que gérant, je veux que le stock baisse à chaque vente et augmente à chaque réception. | Mouvements tracés ; alerte de stock minimum. |
| G-08 | Must | En tant que gérant, je veux voir les ventes du jour, le chiffre du mois et les créances clients. | Tableau de bord mobile. |
| G-09 | Must | En tant que gérant, je veux clôturer la caisse chaque soir. | Écart justifié ; impossible de modifier une vente après clôture. |
| G-10 | Should | En tant que gérant, je veux relancer automatiquement les factures impayées par WhatsApp. | J+3, J+10, J+30 paramétrables ; arrêt au paiement. |
| G-11 | Should | En tant que comptable externe, je veux exporter ventes, encaissements et TVA du mois. | Export Excel par période. |
| G-12 | Should | En tant que gérant, je veux faire un inventaire et voir les écarts. | Saisie par comptage ; ajustements motivés. |
| G-13 | Should | En tant que gérant, je veux enregistrer mes dépenses (achats, loyer, transport). | Catégories ; marge brute approximative. |
| G-14 | Could | En tant que gérant, je veux gérer 2 boutiques et des transferts de stock. | Stock par dépôt. |
| G-15 | Could | En tant que gérant, je veux émettre des **factures normalisées électroniques** DGI. | Selon spécifications officielles et API DGI (à vérifier) — prévu avril–juin 2027. |
| G-16 | Won't | Programme de fidélité, e-commerce, comptabilité complète. | — |

### 2.6 Parcours clés
**Facture avec paiement Mobile Money :** client → devis → accepté → facture → envoi WhatsApp avec lien → paiement → webhook → facture « payée » → reçu envoyé → export du mois pour le comptable.
**Vente au comptoir hors-ligne :** ouverture de caisse (fond de caisse) → ventes (stockées localement si pas de réseau) → retour du réseau : synchronisation, numéros définitifs attribués → clôture du soir.

### 2.7 Règles métier
- R-G1 : numérotation des factures continue par entreprise et par année ; une facture émise **n'est jamais supprimée ni modifiée** : correction par **facture d'avoir**.
- R-G2 : hors-ligne, les ventes reçoivent un numéro **provisoire** (`T-<appareil>-<séquence>`) puis un numéro définitif à la synchronisation ; le ticket mentionne le numéro provisoire et le serveur conserve la correspondance.
- R-G3 : calcul TVA ligne par ligne, arrondi à l'unité ; total HT, TVA, TTC ; mention « TVA non applicable » pour les régimes concernés (à vérifier avec le comptable).
- R-G4 : le stock peut devenir négatif (vente réelle à ne pas bloquer) mais génère une alerte.
- R-G5 : vente à crédit autorisée seulement à un client identifié, avec plafond facultatif.
- R-G6 : règles de paiement identiques à FORLIFE École (R-P1, R-P2, R-P5, R-P6, R-P7).
- R-G7 : la conformité « facture normalisée électronique » de la DGI est **un prérequis commercial à vérifier en priorité** (semaine 1) : si elle est obligatoire pour les cibles visées, G-15 passe en Must et l'intégration à la plateforme DGI entre dans le planning.

---

## Partie 3 — Fiche courte FORLIFE Connect

| Rubrique | Contenu |
|---|---|
| **Promesse** | « Votre entreprise répond sur WhatsApp 24 h/24 : commandes, rendez-vous, questions, relances. » |
| **Cibles** | Restaurants et maquis, boutiques, cliniques et cabinets, écoles (FAQ inscriptions), églises et associations. |
| **Fonctions v1 (bêta mai–juin 2027)** | Menu WhatsApp (catalogue, horaires, localisation) ; FAQ par IA à partir des documents du client ; prise de commande avec récapitulatif ; prise de rendez-vous avec créneaux ; transfert à un humain ; relances (paniers, rendez-vous) ; tableau des conversations. |
| **Intégrations** | API WhatsApp Business (Cloud API Meta) ; FORLIFE Gestion (catalogue, création de facture) ; lien de paiement Mobile Money ; agenda Google. |
| **Brique existante** | Moteur d'automatisation marketing interne (e-mails, contenus IA) et voix off IA : messages vocaux de bienvenue possibles. |
| **Règles** | Opt-in client obligatoire ; modèles de messages approuvés par Meta ; réponse IA limitée aux informations fournies par le client (pas d'invention de prix) ; bascule vers un humain si l'IA n'est pas sûre ; historique conservé 12 mois. |
| **Prix indicatif** | 15 000 à 50 000 / mois + coût des messages WhatsApp refacturé (tarifs Meta à vérifier). |
| **Effort** | Démonstrateur : 3 semaines (février–mars 2027) ; bêta : 8 semaines à 1 développeur. |

---

## Partie 4 — Architecture technique recommandée

### 4.1 Choix de stack (simple, peu coûteuse, recrutable à Abidjan)

| Couche | Choix recommandé | Pourquoi | Alternative écartée |
|---|---|---|---|
| Back-end / API | **Laravel 11 (PHP 8.3)** | Compétence très répandue à Abidjan (recrutement et stagiaires), écosystème complet (authentification, files d'attente, PDF, tests), hébergement bon marché | Node.js/NestJS (viable, mais vivier local plus restreint) |
| Base de données | **PostgreSQL 16** | Fiable, gratuite, sécurité au niveau des lignes (RLS) pour le cloisonnement des clients | MySQL (pas de RLS) |
| Front-end | **Vue 3 + Vite en PWA** (Progressive Web App) | Une seule application pour PC, tablette et smartphone ; installable ; fonctionne hors-ligne | Application native (2 bases de code) |
| Hors-ligne | **Service worker (Workbox) + IndexedDB (Dexie.js)** | Cache de l'application et file d'opérations à synchroniser | — |
| Files et tâches | **Redis + Laravel Horizon** | Envois SMS/WhatsApp, webhooks, génération de PDF en arrière-plan | — |
| PDF | **Gotenberg** (conteneur) ou Browsershot | Bulletins et factures fidèles au modèle HTML | — |
| Intégrations | Agrégateur Mobile Money (CinetPay, PayDunya — à comparer), API WhatsApp Cloud (Meta), fournisseur SMS local | Couche « connecteurs » isolée : changer d'agrégateur sans toucher au métier | Intégrer chaque opérateur en direct (lourd au démarrage) |
| Déploiement | **Docker Compose** + GitHub Actions | Reproductible, une seule commande | Kubernetes (surdimensionné) |
| Supervision | Uptime Kuma, Sentry (offre gratuite), journaux centralisés | Alertes WhatsApp à l'équipe | — |

> Pourquoi pas Firebase (déjà utilisé pour le site) ? Coûts difficiles à prévoir à l'échelle, données hébergées hors d'Afrique sans maîtrise fine, requêtes de reporting limitées. Firebase reste utile pour le site vitrine et les notifications push.

### 4.2 Schéma d'ensemble

```
 Parents / clients (WhatsApp, SMS, lien de paiement)        Écoles / PME (PWA sur PC, tablette, smartphone)
          │                                                         │  hors-ligne : IndexedDB + file de synchronisation
          ▼                                                         ▼
 ┌──────────────────────── Reverse proxy (Caddy, TLS automatique) ─────────────────────────┐
 │  API Laravel (REST/JSON, jetons Sanctum)   │  Pages publiques légères (paiement, vérif.)│
 └──────────────┬───────────────────────────────┬───────────────────────────────────────────┘
                │                               │
        PostgreSQL 16 (RLS par client)    Redis + workers (Horizon) ──► Agrégateur Mobile Money
                │                               │                    ──► WhatsApp Cloud API / SMS
        Sauvegardes chiffrées (pgBackRest)      └──► Gotenberg (PDF) ──► Stockage objet (PDF, logos)
                │
        Copie hors site (autre région) + copie mensuelle hors ligne
```

### 4.3 Multi-établissements (multi-tenant)
- **Une base, un schéma, une colonne `tenant_id`** sur chaque table métier ; **Row Level Security PostgreSQL** activée : même un bug applicatif ne peut pas afficher les données d'une autre école.
- Hiérarchie : `organisation` (groupe scolaire / entreprise) → `établissement` (site / boutique) → données.
- Sous-domaine ou code par client (`lesbatisseurs.forlife.ci`) ; personnalisation : logo, couleurs, modèles de documents.
- Facturation FORLIFE par organisation selon le nombre d'élèves ou d'utilisateurs.

### 4.4 Mode hors-ligne et faible connexion
- Application mise en cache : s'ouvre sans réseau.
- **Opérations hors-ligne autorisées** : saisie de notes, ventes au comptoir, encaissements espèces, consultation des listes déjà chargées. **Interdites hors-ligne** : paiements Mobile Money, modification de tarifs, validation de période.
- Chaque opération locale porte un identifiant unique (UUID) généré sur l'appareil → rejouable sans doublon.
- Conflits : le serveur fait foi ; pour une note modifiée sur deux appareils, la plus récente l'emporte et l'autre est conservée dans l'historique avec alerte.
- Données compressées (gzip/brotli), pagination, images compressées (logos < 50 Ko), pas de police web lourde sur les pages publiques.
- Indicateur visible : « 12 opérations en attente de synchronisation ».

### 4.5 Sécurité
- HTTPS partout (TLS 1.2+), en-têtes de sécurité, protection CSRF, limitation de débit sur connexion et webhooks.
- Mots de passe hachés (Argon2id) ; **double authentification** (code SMS ou application) obligatoire pour directeur, économe, gérant ; sessions expirant après 30 min d'inactivité sur PC partagé.
- Rôles et permissions fins ; principe du moindre privilège ; comptes nominatifs (pas de compte « caisse » partagé).
- **Journal d'audit** inaltérable pour l'argent, les notes et les droits.
- Webhooks de paiement : vérification de signature + contre-vérification par l'API de l'agrégateur ; secrets dans des variables d'environnement, jamais dans GitHub.
- Dépendances surveillées (Dependabot), revue de code obligatoire, référentiel **OWASP ASVS niveau 1** pour la v1.0, test d'intrusion externe avant le premier contrat public.

### 4.6 Sauvegardes et continuité
| Élément | Règle |
|---|---|
| Base de données | Archivage continu des journaux (point de reprise ≤ 15 min) + sauvegarde complète chaque nuit |
| Rétention | 7 sauvegardes quotidiennes, 4 hebdomadaires, 12 mensuelles |
| Emplacements | Serveur principal + stockage objet dans une **autre région** + copie mensuelle chiffrée conservée hors ligne |
| Chiffrement | AES-256, clés détenues par FORLIFE (2 personnes) |
| Test de restauration | **Chaque mois**, sur un serveur vierge, chronométré (objectif de remise en service ≤ 4 h) |
| Fichiers (PDF, logos) | Stockage objet avec versionnage |

### 4.7 Hébergement et conformité ARTCI
- La loi n° 2013-450 relative à la protection des données à caractère personnel impose de **déclarer** les traitements à l'ARTCI (voire de demander une **autorisation** pour certains traitements et pour les **transferts hors de Côte d'Ivoire**) — procédures, délais et frais à vérifier auprès de l'ARTCI.
- **Phase 1 (pilotes, 2027)** : serveur cloud dans un centre de données reconnu (offre d'un hébergeur présent en Côte d'Ivoire si le prix est comparable ; sinon cloud européen ou africain avec **demande d'autorisation de transfert** à l'ARTCI), contrat incluant confidentialité et localisation des données.
- **Phase 2 (offre secteur public)** : hébergement **en Côte d'Ivoire** (centres de données d'opérateurs ou d'acteurs locaux — offres et tarifs à consulter) — souvent exigé dans les marchés publics ; architecture Docker = migration en quelques jours.
- Documents à tenir : registre des traitements, politique de confidentialité, contrat de traitement (DPA) avec chaque client, procédure de notification de violation de données.

### 4.8 Coûts mensuels indicatifs (phase pilote, à vérifier)
| Poste | FCFA / mois |
|---|---:|
| Serveur production (4 vCPU, 8 Go) + préproduction | 35 000 – 60 000 |
| Stockage objet et sauvegardes | 5 000 – 10 000 |
| Domaines, messagerie, GitHub, Sentry | 15 000 – 25 000 |
| SMS (≈ 15 à 25 FCFA l'unité, refacturé aux écoles) | variable |
| Messages WhatsApp (tarif Meta par message, refacturé) | variable |
| Frais d'agrégateur Mobile Money | % des montants, payés par l'école ou le parent |

### 4.9 Estimation en semaines

Équipe : 2 développeurs full-stack + 2 stagiaires + designer à mi-temps. Sprints de 2 semaines.

| Bloc | Contenu | Charge (semaines-développeur) | Calendrier |
|---|---|---:|---|
| Socle commun | Dépôt, CI/CD, authentification, 2FA, rôles, multi-tenant RLS, audit, notifications, connecteur paiement | 6 | 18 janv. → 5 févr. 2027 |
| FORLIFE École — sprint 1 | Paramétrage, classes, élèves, import Excel, frais et échéanciers | 4 | 8 → 19 févr. |
| FORLIFE École — sprint 2 | Caisse, reçus, paiement Mobile Money, relances SMS/WhatsApp, impayés | 4 | 22 févr. → 5 mars |
| FORLIFE École — sprint 3 | Matières, notes hors-ligne, moyennes, bulletins PDF | 4 | 8 → 19 mars (v0.9 pilotes) |
| FORLIFE École — stabilisation | Corrections pilotes, tableaux de bord, annulations, v1.0 | 4 | 22 mars → 30 avr. |
| FORLIFE Gestion — sprint 1 | Entreprise, produits, clients, devis, factures | 3 | 1 → 12 mars |
| FORLIFE Gestion — sprints 2 et 3 | Caisse hors-ligne, stock, paiements, tableau de bord, relances | 6 | 22 mars → 16 avr. (bêta) |
| FORLIFE Gestion — v1.0 | Inventaire, dépenses, export comptable | 3 | avril 2027 |
| FORLIFE Connect | Démonstrateur puis bêta | 3 + 8 | févr.–mars puis mai–juin 2027 |
| **Total jusqu'aux v1.0** | | **≈ 34 semaines-dév.** (hors Connect) | **≈ 15 semaines calendaires** |

**Marge :** ajouter 20 % pour imprévus (intégrations Mobile Money et validation Meta). Si un seul développeur est disponible, FORLIFE Gestion glisse de 6 à 8 semaines.

---

## Partie 5 — Questions ouvertes

| # | Question | Qui répond | Bloquant ? |
|---|---|---|---|
| Q1 | La facture normalisée électronique DGI est-elle obligatoire pour nos cibles PME, et selon quelle API ? | Fondateur + comptable + DGI | Oui pour Gestion v1.0 |
| Q2 | Quel agrégateur (frais, délai de reversement, sous-comptes marchands par école, qualité de l'API) ? | Fondateur + dev n° 1 | Oui pour le sprint 2 École |
| Q3 | ARTCI : simple déclaration ou autorisation (mineurs, transferts) ? Délais ? | Fondateur + juriste | Oui avant production |
| Q4 | Barèmes et modèles de bulletins exacts des 3 écoles pilotes (primaire, collège) | Écoles pilotes | Oui pour le sprint 3 |
| Q5 | Les écoles acceptent-elles d'afficher les frais d'agrégateur aux parents ? | Écoles pilotes | Non |
| Q6 | Hébergeur local : offres et prix comparables ? | Dev n° 1 | Non (phase 2) |
| Q7 | Nom d'expéditeur SMS : au nom de l'école ou de FORLIFE ? | Fournisseur SMS | Non |
