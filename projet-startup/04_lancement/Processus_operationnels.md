# FORLIFE COM' — Processus opérationnels

**Version 0.1 — décembre 2026.** À relire avec l'équipe à son arrivée (janvier 2027) puis tous les 6 mois.
Rôles : **KKE** fondateur · **LEAD** développeur n° 1 · **DEV** développeurs · **DES** designer · **SUP** support & implantation · **CPT** comptable externe.

---

## 1. Cycle de développement

### 1.1 Rythme : sprints de 2 semaines
| Jour | Rituel | Durée | Participants | Sortie |
|---|---|---|---|---|
| Lundi S1, 9 h | **Planification** : choix des tâches dans le backlog priorisé (MoSCoW) | 1 h | KKE, LEAD, DEV, DES | Objectif du sprint en une phrase + tâches estimées |
| Chaque jour, 9 h | **Point quotidien** debout | 15 min | Équipe produit | Blocages identifiés |
| Mercredi S2 | **Gel des fonctionnalités** : plus de nouvelle tâche, tests et corrections | — | DEV | Version candidate en préproduction |
| Vendredi S2, 15 h | **Démo** (ouverte à une école ou PME pilote une fois sur deux) | 45 min | Tous | Retours notés en tickets |
| Vendredi S2, 16 h | **Rétrospective** : ce qui marche, ce qu'on change | 30 min | Équipe | 1 à 2 actions d'amélioration |

**Outils :** GitHub Projects (tableau À faire / En cours / En revue / En test / Terminé), une **issue** par tâche avec critères d'acceptation, liens vers `Specs_MVP.md`.
**Définition de « terminé » :** code relu et fusionné · tests automatisés passants · testé en préproduction sur smartphone Android d'entrée de gamme · documentation utilisateur mise à jour si l'écran change · démontré.

### 1.2 Gestion du code
- Branche principale `main` **protégée** : aucune poussée directe ; fusion uniquement par *pull request*.
- Une branche par tâche : `feat/ecole-relances`, `fix/recu-numerotation`.
- Messages de commit clairs, en français ou anglais, au présent.
- Secrets (clés API, mots de passe) **jamais** dans le dépôt : variables d'environnement et coffre de mots de passe.

### 1.3 Revue de code
- **Obligatoire** pour toute *pull request*, par une autre personne que l'auteur (le fondateur ou un évaluateur externe peut relire les PR du lead en cas d'absence d'autre développeur).
- PR courtes (< 400 lignes modifiées) ; description : quoi, pourquoi, comment tester, captures d'écran.
- Liste de contrôle du relecteur : la fonctionnalité correspond-elle aux critères ? cloisonnement entre clients respecté (`tenant_id`, RLS) ? entrées validées ? argent : idempotence et journal d'audit ? tests présents ? performance en 3G (taille des réponses) ?
- Délai de revue : **dans la journée** ouvrée.

### 1.4 Tests
| Type | Outil | Quand | Seuil |
|---|---|---|---|
| Unitaires et fonctionnels back-end | Pest / PHPUnit | À chaque PR (intégration continue GitHub Actions) | 100 % des règles d'argent et de notes couvertes ; build rouge = fusion bloquée |
| Front-end | Vitest | À chaque PR | Composants critiques (paiement, saisie de notes) |
| Bout en bout | Playwright | Avant chaque mise en production | Parcours : inscription, paiement, reçu, bulletin, vente au comptoir |
| Terrain | Manuel | Chaque sprint | Android 2 Go de RAM, réseau 3G bridé, mode avion |
| Sécurité | Analyse des dépendances (Dependabot), contrôle OWASP | Continu + avant v1.0 | Aucune faille critique ouverte |

### 1.5 Mise en production
1. Fusion dans `main` → déploiement automatique en **préproduction** (données fictives).
2. Test de recette rapide (15 min, liste de contrôle) par SUP ou DES.
3. **Mise en production** le **mardi ou mercredi entre 13 h et 15 h** (jamais le vendredi, jamais la veille d'une échéance de scolarité ou en période de bulletins sans accord de KKE).
4. Sauvegarde de la base juste avant ; migration de base testée en préproduction ; procédure de retour arrière prête (version précédente du conteneur).
5. Vérification après mise en production : supervision, erreurs Sentry, un paiement test de 100 FCFA.
6. Note de version courte envoyée aux clients concernés (WhatsApp / e-mail) si l'interface change.

**Correctif urgent :** branche `hotfix/...`, revue accélérée (1 relecteur), mise en production immédiate, rétrospective sous 48 h.

---

## 2. Support client

### 2.1 Canaux
- **WhatsApp Business** (numéro support unique, étiquettes par client), téléphone, e-mail, formulaire dans l'application.
- Horaires : **lundi–vendredi 7 h 30 – 18 h 30, samedi 8 h – 13 h**. Astreinte téléphonique pour les incidents critiques : 7 j/7, 7 h – 21 h (fondateur et LEAD en alternance).
- En période de rentrée (septembre) et d'échéances : renfort, horaires étendus.

### 2.2 Niveaux de support
| Niveau | Qui | Traite | Exemple |
|---|---|---|---|
| **N1** | SUP (puis stagiaire formé) | Questions d'usage, paramétrage, mots de passe, formation | « Comment ajouter un élève ? » |
| **N2** | DEV de garde | Anomalies, données à corriger, problèmes d'intégration | « Le reçu n'est pas parti sur WhatsApp » |
| **N3** | LEAD + fournisseur (agrégateur, Meta, hébergeur) | Panne, faille, problème chez un fournisseur | « Aucun paiement Mobile Money ne passe » |

### 2.3 Priorités et délais
| Priorité | Définition | Première réponse | Contournement / résolution |
|---|---|---|---|
| **P1 — Critique** | Service inaccessible, paiements bloqués, fuite de données suspectée | **30 min** | Contournement en 4 h ; résolution en 24 h |
| **P2 — Majeure** | Fonction importante dégradée pour un client (bulletins, caisse) | 2 h ouvrées | 1 jour ouvré |
| **P3 — Mineure** | Gêne avec solution de contournement, erreur d'affichage | 4 h ouvrées | Prochain sprint |
| **P4 — Demande** | Question, formation, idée d'amélioration | 1 jour ouvré | Selon le backlog |

### 2.4 Déroulé d'un ticket
1. Réception → création du ticket (client, utilisateur, priorité, description, capture).
2. Accusé de réception au client avec le numéro de ticket et le délai.
3. Diagnostic N1 ; si non résolu en 30 min → N2 avec ticket complet.
4. Information du client à chaque étape (au minimum une fois par jour pour P2).
5. Clôture **après confirmation du client** ; question de satisfaction (1 à 5).
6. Revue hebdomadaire : 3 problèmes les plus fréquents → article de la base de connaissances ou correction produit.

**Cas particulier — paiement Mobile Money contesté :** demander numéro payeur, montant, date/heure, référence de transaction ; vérifier dans le tableau de bord de l'agrégateur ; si payé mais non affecté → affectation manuelle tracée (N2) ; si non payé → l'expliquer au client avec la preuve ; jamais de promesse de remboursement par FORLIFE (les fonds ne transitent pas par nous).

### 2.5 Incident majeur
Déclaration par LEAD → message à tous les clients touchés dans l'heure (« Nous avons identifié un problème… prochaine information à … ») → résolution → rapport d'incident sous 72 h (cause, impact, actions). En cas de violation de données personnelles : notification à l'ARTCI et aux clients selon la procédure et les délais légaux (à vérifier).

---

## 3. Onboarding d'une école ou d'une PME

**Objectif :** client opérationnel en **5 jours ouvrés** après signature.

| Jour | Étape | Responsable | Livrable |
|---|---|---|---|
| J0 | Signature (contrat ou convention pilote), paiement des frais de mise en service le cas échéant, désignation d'un **référent** chez le client | KKE | Contrat + fiche client |
| J0 | Envoi de la liste des pièces : Excel des élèves/produits/clients, grille des frais ou tarifs, logo, cachet et signature scannés, modèle de bulletin ou de facture actuel | SUP | Message WhatsApp type |
| J1 | Création du compte, paramétrage (année, classes, frais / entreprise, TVA), ouverture ou rattachement du **compte marchand Mobile Money** du client | SUP + DEV | Compte paramétré |
| J2 | Import et nettoyage des données ; rapport d'anomalies au référent | SUP | Données validées par le référent |
| J3 | **Formation 1** sur place (2 h) : administration, encaissement, reçus — utilisateurs clés | SUP | Feuille de présence + comptes nominatifs créés |
| J4 | Premier usage réel accompagné : premier encaissement, premier envoi de message (école) / première facture (PME) | SUP | Premier reçu réel |
| J5 | **Formation 2** : notes et bulletins (école) ou stock et clôture de caisse (PME) ; remise du guide | SUP | Guide remis |
| J10 | Appel de suivi ; réglage des relances automatiques | SUP | Compte rendu |
| J30 | Bilan : usage, indicateurs (part Mobile Money, factures), satisfaction | SUP + KKE | Fiche bilan ; décision de passage au payant (pilotes) |

**Pour les parents (écoles) :** affiche A3 et message WhatsApp type expliquant le paiement Mobile Money ; stand d'aide lors d'une réunion de parents si l'école le souhaite.

---

## 4. Projets sur mesure (sites web, applications, automatisation, IA)

### 4.1 Étapes
| Étape | Contenu | Délai | Sortie |
|---|---|---|---|
| 1. Qualification | Besoin, budget, décideur, délai ; projet cohérent avec nos compétences ? | 1 rendez-vous | Go / no-go |
| 2. Cadrage | Atelier (1 à 2 h), liste des fonctionnalités, contenus fournis par le client | 3 jours | Cahier des charges court (2 à 5 pages) |
| 3. **Devis** | Lots, prix, planning, hypothèses, exclusions, conditions de maintenance ; validité 30 jours | 48 h après cadrage | Devis signé |
| 4. **Acompte** | **40 %** à la commande (50 % si < 500 000), 40 % à la livraison en recette, 20 % à la mise en ligne ; aucun travail avant acompte | — | Facture d'acompte payée |
| 5. Conception | Maquettes validées par écrit (2 allers-retours inclus) | 1 à 2 semaines | Maquettes validées |
| 6. Réalisation | Sprints courts, démo hebdomadaire au client | Selon devis | Version de recette |
| 7. **Recette** | Le client teste avec une liste de contrôle ; 10 jours pour remonter les anomalies ; corrections incluses ; au-delà = évolutions facturées | 10 jours | **PV de recette signé** |
| 8. Mise en ligne | Domaine, hébergement, formation, remise des accès et de la documentation | 1 à 3 jours | PV de livraison |
| 9. **Maintenance** | Contrat mensuel ou annuel (voir 4.2) ; garantie de 3 mois sur les anomalies | — | Contrat de maintenance |

### 4.2 Offres de maintenance (à valider)
| Formule | Contenu | Prix indicatif |
|---|---|---:|
| Essentielle | Hébergement, sauvegardes, mises à jour de sécurité, supervision | 15 000 – 30 000 / mois |
| Standard | + 2 h d'interventions / mois, support P2 en 1 jour | 40 000 – 75 000 / mois |
| Premium | + 6 h / mois, rapport mensuel, délais P1 garantis | 100 000 – 200 000 / mois |

### 4.3 Règles
- Toute demande hors devis = **avenant** chiffré et signé avant réalisation.
- Propriété : code livré au client après paiement intégral ; FORLIFE conserve ses briques réutilisables (licence d'usage).
- Prix de référence : site vitrine 350 000 – 800 000 ; application sur mesure dès 2 500 000 ; taux journalier interne de référence à fixer (ex. 60 000 – 90 000 / jour-homme, à valider).
- Revue de rentabilité à la clôture : temps passé vs temps vendu.

---

## 5. Sécurité et sauvegardes

### 5.1 Règles internes
- Comptes **nominatifs**, double authentification sur GitHub, messagerie, cloud, agrégateur, Meta.
- Gestionnaire de mots de passe d'équipe ; aucun mot de passe partagé par WhatsApp.
- Ordinateurs : disque chiffré, verrouillage automatique (5 min), antivirus, mises à jour ; onduleurs.
- Principe du moindre privilège : accès à la production limité au LEAD et à un DEV désigné ; accès journalisés.
- Départ d'un collaborateur : révocation de tous les accès **le jour même** (liste de contrôle).
- Données réelles de clients **jamais** utilisées en préproduction ni dans les démos (données fictives).
- Sensibilisation de l'équipe (hameçonnage, fraude au faux dirigeant) à l'arrivée puis chaque trimestre.

### 5.2 Sauvegardes (rappel de `Specs_MVP.md` § 4.6)
| Élément | Fréquence | Rétention | Contrôle |
|---|---|---|---|
| Base de données | Continue (journaux) + quotidienne complète | 7 j / 4 sem. / 12 mois | Alerte si une sauvegarde manque |
| Fichiers (PDF, logos) | Versionnage continu | 90 jours | — |
| Copie hors site | Quotidienne (autre région) | 30 jours | — |
| Copie hors ligne chiffrée | Mensuelle | 12 mois | — |
| **Test de restauration** | **Mensuel** (1er mardi) | — | Procès-verbal : durée, données vérifiées |

### 5.3 Conformité données personnelles
- Registre des traitements à jour ; déclarations / autorisations ARTCI (lot A7).
- Contrat de traitement (DPA) signé avec chaque client ; politique de confidentialité publiée.
- Demandes d'accès, de rectification ou de suppression traitées sous 30 jours (délai légal à vérifier).
- Revue annuelle de sécurité ; test d'intrusion externe avant la première offre publique importante.

---

## 6. Réponse aux appels d'offres publics

### 6.1 Veille
- Sources : portail des marchés publics (DGMP / SIGMAP — à vérifier), quotidiens nationaux, sites des collectivités, bailleurs (Banque mondiale, BAD, AFD : avis publiés sur leurs portails), ANSUT et ministère de la Transition numérique (à vérifier).
- Mots-clés : logiciel, application, plateforme, digitalisation, dématérialisation, site web, formation informatique, état civil, recouvrement.
- Réunion de veille **chaque lundi** (10 min dans le comité hebdomadaire) ; tableau de suivi des opportunités.

### 6.2 Dossier administratif permanent (à tenir à jour en continu)
RCCM, DFE, attestation de régularité fiscale, attestation CNPS, attestation de non-faillite / casier judiciaire du dirigeant (selon les exigences), statuts, RIB, références et attestations de bonne exécution, CV de l'équipe, plaquette, label start-up (si obtenu). **Vérifier les dates de validité chaque mois.**

### 6.3 Processus de décision et de réponse
| Étape | Délai (pour un AO de 21 jours) | Responsable | Sortie |
|---|---|---|---|
| 1. Retrait du dossier d'appel d'offres (DAO) | J0 | KKE | DAO + date limite dans l'agenda |
| 2. **Go / no-go** (grille ci-dessous) | J+2 | KKE + LEAD | Décision écrite |
| 3. Questions écrites à l'autorité contractante | Avant la date limite des questions | KKE | Courrier |
| 4. Recherche de partenaires si consortium / sous-traitance nécessaire | J+5 | KKE | Accord de groupement signé |
| 5. Rédaction de l'offre technique (compréhension, méthodologie, planning, équipe, références) | J+5 → J+14 | KKE + LEAD + DES | Offre technique |
| 6. Offre financière (bordereau des prix, détail estimatif, taxes, garanties) | J+12 → J+16 | KKE + CPT | Offre financière |
| 7. Garantie de soumission (si exigée, auprès de la banque) | Lancer dès J+3 | KKE | Caution bancaire |
| 8. Relecture croisée, conformité à la liste des pièces, signatures, paraphes, copies | J+17 → J+18 | KKE + 1 relecteur | Dossier complet |
| 9. Dépôt (physique ou électronique) **au plus tard J-1** | J+19 | KKE | Récépissé de dépôt |
| 10. Ouverture des plis, suivi des résultats, recours éventuels (ARMP) | — | KKE | Résultat, retour d'expérience |

**Grille go / no-go (oui = 1 point ; go si ≥ 5/7) :** cœur de compétence · délai de réponse suffisant · références exigées que nous possédons (ou via un partenaire) · garanties et trésorerie supportables (avances, délais de paiement de l'État) · budget estimé rentable · relation existante avec l'acheteur · capacité de l'équipe disponible au moment de l'exécution.

### 6.4 Règles d'éthique
- Aucun paiement, cadeau ou avantage à un agent public ; tout sollicitation est refusée et signalée au fondateur.
- Pas de contact informel avec la commission d'évaluation pendant la procédure.
- Prix réalistes : pas d'offre anormalement basse qui mettrait la trésorerie en danger (prévoir 60 à 120 jours de délai de paiement public — à vérifier).
