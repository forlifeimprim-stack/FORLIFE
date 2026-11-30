# Revue de sécurité clinique et de protection des données de santé

Projet : « Carnet Vital CI » (nom provisoire). Revue rédigée le 30 novembre 2026 selon la méthode de l'agent « healthcare-reviewer » du plugin ECC (Everything Claude Code, v2.2.3) et de ses trois compétences : « healthcare-cdss-patterns » (aide à la décision clinique), « healthcare-emr-patterns » (dossier médical) et « healthcare-phi-compliance » (données de santé).

## Cadre de la revue

**Ce qui est relu.** Le projet n'a pas de code. La revue porte sur la conception, à partir de cinq documents :

| Abréviation | Document |
|---|---|
| FU | `.equipe/design/fiche-urgence.md` (Aya, T04) |
| PA | `.equipe/design/parcours.md` (Aya, T04) |
| AR | `.equipe/architecture.md` (Zana, T02) |
| DS | `.equipe/securite/dispositif.md` (Caporal, T03) |
| CH | `.projet/charte.md` (Aundjuè, T01) |
| MQ | `.equipe/design/maquette-mobile-urgence.html` et `maquette-web-dossier.html` |

**Comment la grille est transposée.** Chaque case de la grille de l'agent devient une exigence de conception. Quatre statuts :

- **Couvert** : la conception prévoit la mesure de façon explicite.
- **Partiel** : la mesure est amorcée, mais il manque une règle, un cas ou un arbitrage.
- **Absent** : aucun document ne la traite.
- **Non applicable** : la fonction n'existe pas dans le périmètre.

**Comment le droit est adapté.** La grille ECC renvoie à HIPAA (droit américain). Ici, elle est rapportée aux seuls textes cités par le dossier, avec la réserve « à vérifier » qu'il leur attache déjà :

- la loi n° 2013-450 sur les données personnelles et le rôle de l'ARTCI (CH § 7, E8 à E10 ; DS § 3) ;
- la loi n° 2013-451 sur la cybercriminalité (DS § 3) ;
- la loi n° 2024-240 sur l'exercice de la médecine et le code de déontologie, pour le secret médical (DS § 3, CH E14) ;
- la loi n° 2014-430 sur le VIH (DS § 3) ;
- le décret de juillet 2024 sur l'identifiant de santé CMU (CH E1).

Aucun numéro d'article n'est ajouté. Le terme « PHI » de la grille est traduit par « donnée de santé à caractère personnel » : toute donnée qui identifie un patient et se rapporte à sa santé. Le numéro CMU et le NNI en font partie dès qu'ils sont liés à une donnée de santé.

**Limite.** Une revue de conception ne prouve rien sur le comportement réel. Chaque statut « Couvert » devra être revérifié sur le code et par des tests au moment du développement.

---

## 1. Grille de contrôle transposée

### 1.1 Moteur d'aide à la décision clinique (CDSS)

| Case de la grille ECC | Statut | Référence et constat |
|---|---|---|
| Chaque paire d'interactions médicamenteuses produit la bonne alerte, dans les deux sens | **Absent** | Le contrôle des interactions n'est qu'un souhait (CH S4). Parcours 4 le mentionne (PA § « Parcours 4 », étape 2), mais aucun document ne choisit de base d'interactions, ne décrit le modèle de paire ni ne prévoit la symétrie. AR § 4.6 ne prévoit que l'ATC et une « liste nationale des spécialités à obtenir ». |
| Les règles de dose se déclenchent hors des plages | **Absent** | PA, Parcours 4, cite « dose à adapter à une insuffisance rénale », mais aucune règle n'existe. Le poids, la clairance rénale et l'âge corrigé ne sont pas des données du modèle (AR § 4.3). |
| Les scores cliniques suivent la norme publiée (NEWS2, qSOFA) | **Non applicable** à ce stade | Aucun score n'est prévu. La note d'intervention contient des constantes (PA, arborescence mobile, point 6). Si un score est ajouté plus tard pour le SAMU, il devra reproduire exactement la norme publiée. |
| Aucun faux négatif (une interaction manquée est un événement de sécurité) | **Absent** | Rien n'est prévu pour mesurer ou tester les faux négatifs. Le seul critère de réussite est global : « aucun incident de sécurité clinique imputé » (CH § 10). |
| Une entrée mal formée produit une erreur, jamais un passage silencieux | **Partiel** | Pour les données entrantes des partenaires, la conception prévoit un schéma strict et une quarantaine (DS § 12). Rien n'est prévu pour le calcul des alertes de la fiche d'urgence : si la projection échoue (AR § 4.3, « recalculée à chaque événement »), la fiche peut afficher « Aucune alerte enregistrée » (FU § « Les alertes vitales »), ce qui serait un passage silencieux. |

### 1.2 Protection des données de santé

| Case de la grille ECC | Statut | Référence et constat |
|---|---|---|
| Aucune donnée patient dans les journaux applicatifs ni dans les messages d'erreur | **Partiel** | Côté téléphone, c'est couvert : rien dans les journaux du téléphone ni dans les notifications (DS § 11). Côté serveur, aucune règle ne cadre le contenu des messages d'erreur renvoyés aux clients, ni celui des journaux de la passerelle, de Keycloak ou des traces envoyées à Wazuh et OpenSearch (AR § 7). |
| Aucune donnée de santé dans l'URL ni dans les paramètres de requête | **Absent, contredit par la conception** | AR § 2, étape 3 : `GET /urgence/fiche?identifiant=...`. Le numéro CMU ou le NNI passe dans l'URL. Il se retrouve donc dans les journaux de la passerelle APISIX et du pare-feu applicatif, puis dans OpenSearch (AR § 7, source « journaux passerelle et pare-feu »). |
| Aucune donnée de santé dans le stockage du navigateur | **Partiel** | Pour le mobile, c'est couvert : la mémoire locale est chiffrée par le Keystore, avec un effacement après 24 à 72 heures (DS § 11). Pour l'application web, rien n'est dit (localStorage, sessionStorage, cache du navigateur sur un poste partagé). |
| Aucune clé à privilège (équivalent de `service_role`) dans le client | **Couvert** | Contrôle d'accès côté serveur, objet par objet (DS § 5). Jetons courts liés au client (DS § 4). Les partenaires utilisent des comptes de service dédiés, avec des secrets gardés en coffre (DS § 12). |
| Contrôle d'accès au niveau de la ligne sur toutes les tables de patients (équivalent RLS) | **Partiel** | Le modèle d'autorisation est complet au niveau applicatif (DS § 5). Les bases sont séparées et chaque service a son propre compte (AR § 4.1). En revanche, aucun contrôle n'existe dans la base elle-même : une faille du service dossier ouvre toute la base clinique. Le pseudonyme atténue ce risque sans le supprimer. |
| Cloisonnement entre établissements vérifié | **Partiel** | Le principe est posé : la compromission d'un établissement ne doit pas ouvrir les autres (DS § 12). Mais le modèle donne au médecin l'accès « en contexte de soin ou relation thérapeutique » (DS § 5) sans préciser qui ouvre ce contexte, ni comment on vérifie qu'un établissement ne s'en crée pas un à volonté. Aucun test de refus n'est prévu en conception : il n'apparaît qu'à la phase de développement (DS § 18). |

### 1.3 Déroulement clinique

| Case de la grille ECC | Statut | Référence et constat |
|---|---|---|
| Une rencontre signée est verrouillée (seul un addendum reste possible) | **Absent** | Aucun document ne prévoit de signature suivie d'un verrouillage. La note d'intervention garde une « heure de l'acte modifiable » après coup (PA, Parcours 1, étape 8), sans verrouillage ni addendum. Une correction faite dans le DPI « est corrigée dans la plateforme par le même flux » (DS § 12), ce qui revient à écraser la donnée. Seule la rectification à la demande du patient conserve l'ancienne valeur (DS § 7). |
| Trace d'audit à chaque création, lecture, modification et suppression | **Couvert** | Chaque lecture et chaque écriture est tracée (DS § 10). Le journal est en ajout seul et chaîné. L'accès est journalisé avant l'envoi de la fiche (AR § 2, étape 6). Hors ligne, un journal local remonte au retour du réseau (AR § 2). Le patient voit l'ancienne et la nouvelle valeur (DS § 7, CH E8). |
| Les alertes critiques ne peuvent pas être fermées (jamais de notification éphémère) | **Partiel** | Sur la fiche d'urgence, c'est couvert : bloc rouge fixe, lecture seule, mention transfusionnelle impossible à masquer (FU § « Le groupe sanguin »). Deux réserves cependant. D'abord, au-delà de cinq alertes, la suite est repliée sous « 2 autres alertes » (FU § « Les alertes vitales »), alors qu'aucune règle n'empêche une alerte critique d'être repliée. Ensuite, à la prescription, l'alerte est un simple « message sous la ligne » (PA, Parcours 4, étape 2), sans blocage. |
| Le motif est enregistré quand le clinicien passe outre une alerte critique | **Partiel** | Le médecin « peut passer outre en écrivant un motif court » (PA, Parcours 4). Rien n'indique que ce motif soit écrit dans le journal d'audit, ni qu'il soit relu. |
| Les signes d'alarme déclenchent une alerte visible | **Non applicable** | La plateforme ne prévoit pas de saisie structurée des symptômes : la consultation se fait dans le DPI (AR, principes directeurs). |

### 1.4 Intégrité des données

| Case de la grille ECC | Statut | Référence et constat |
|---|---|---|
| Aucune suppression en cascade sur les dossiers patients | **Partiel** | Les fusions sont réversibles et tracées (AR § 4.7). La conservation est longue (AR § 4.10) et l'effacement limité (DS § 7). Il manque une règle explicite qui interdise la suppression physique et la suppression en cascade sur les bases identité, clinique et urgence. |
| Détection des modifications concurrentes | **Absent** | Plusieurs sources écrivent sur le même patient (DPI, laboratoires, pharmacies, CNTS, patient en déclaratif, secouriste). Elles passent par Kafka, avec rejeu et lots de rattrapage (AR § 5). Aucune règle ne fixe l'ordre des événements, ni la résolution d'un conflit (par exemple une allergie supprimée dans le DPI mais déclarée par le patient), ni l'idempotence du recalcul de la projection. |
| Aucun enregistrement orphelin entre les tables cliniques | **Partiel** | Le pseudonyme relie les données (AR § 4.2). Les fusions et défusions recalculent la fiche (AR § 4.7). Rien n'est prévu pour les données rattachées à une identité provisoire qui n'est jamais rapprochée. |
| Horodatages dans un fuseau cohérent | **Couvert** | Fuseau Africa/Abidjan, horloges synchronisées par NTP (AR § 8, CH § 11). Recommandation : stocker en UTC, ce qui ne change rien en pratique (Abidjan est à UTC+0), et afficher en heure locale. |

### 1.5 Contrôles propres aux compétences (EMR, CDSS, données de santé)

| Recommandation des compétences | Statut | Référence et constat |
|---|---|---|
| Bandeau patient toujours visible avec allergies et traitements | **Couvert** | Les allergies et les traitements restent visibles pendant la prescription (PA, Parcours 4, étape 1). La maquette web a un bandeau d'alertes. |
| Prescription : contrôle des allergies, des traitements en cours et des produits de la même rencontre, plus contrôle de dose | **Partiel** | Allergies et anticoagulants sont cités (PA, Parcours 4). Les allergies croisées (par exemple pénicillines et céphalosporines) ne sont pas traitées. Les produits administrés par les secouristes (note d'intervention) ne sont pas comptés dans le contrôle. Le contrôle de dose est absent. |
| Gravité des alertes en trois niveaux (critique, majeure, mineure) avec un comportement d'interface pour chacun | **Absent** | PA, Parcours 4, frictions : « seules les alertes de gravité élevée sont bloquantes, les autres en information ». Il y a donc deux niveaux, sans définition ni attribution, et le niveau intermédiaire (acquittement obligatoire) n'existe pas. |
| Une interaction critique bloque la prescription par défaut | **Absent** | Le médecin passe outre avec un motif court, sans blocage préalable décrit. |
| Accessibilité : contraste 4,5:1, cibles de 44 px, jamais la couleur seule | **Couvert** | PA, principes de conception. FU, règles communes (17 px, 20 px gras, 7:1 visé pour les alertes). AR § 8 (WCAG 2.1 AA). Écart mineur : PA vise WCAG 2.2, AR WCAG 2.1. |
| Pas d'onglets qui fragmentent le dossier pendant la prise en charge | **Partiel** | La maquette web répartit le dossier entre des onglets (« Prescriptions et médicaments », etc.). C'est acceptable pour un dossier en consultation. Il faudra éviter ce découpage dans l'écran de prescription. |
| Valeurs anormales signalées visuellement, résultats critiques avec une alerte qui ne se ferme pas | **Absent** | Les analyses sont stockées (AR § 4.3, LOINC), mais aucune règle d'affichage des plages de référence ni des valeurs critiques n'est prévue. |
| Classement des données au niveau du schéma (balises de données de santé et de données personnelles) | **Partiel** | Le chiffrement par champ est prévu par catégorie (DS § 9, AR § 4.8). Aucun étiquetage systématique des colonnes n'est prévu. |
| Délai d'expiration des sessions | **Couvert** | Verrouillage après 5 minutes sur un poste partagé, durée maximale d'une garde, suspension après 90 jours (DS § 4). |
| Authentification sur toutes les interfaces qui servent des données de santé | **Partiel** | L'authentification forte couvre les professionnels (DS § 4). Le code d'ordonnance remis au patient (PA, Parcours 4, étape 3) ouvre au pharmacien les allergies et les traitements : c'est un jeton au porteur dont la durée, l'usage unique et le lien à la pharmacie ne sont pas définis. La méthode de connexion du patient reste « à définir » (PA, Parcours 6). |

---

## 2. Rapport de l'agent

```
## Healthcare Review: Carnet Vital CI, revue de conception (fiche d'urgence, prescription, groupe sanguin, bris de glace)

### Patient Safety Impact: CRITICAL

### Clinical Accuracy
- CDSS : absent. Aucun moteur d'interactions, aucun contrôle de dose, gravité des alertes non définie.
  Alertes de la fiche d'urgence produites par des « règles cliniques validées » qui ne sont pas encore écrites.
- Drug DB : non choisie. ATC et liste nationale « à obtenir » (AR § 4.6). Pas de base d'interactions,
  pas de classes d'allergies croisées.
- Scoring : non applicable (aucun score prévu).
- Groupe sanguin : bien conçu (statut, source, discordance bloquante, mention de contrôle impossible à masquer).

### PHI Compliance
- Exposure vectors checked : URL et paramètres de requête, journaux serveur et SIEM, messages d'erreur,
  stockage du navigateur et du mobile, SMS et USSD, QR hors ligne, notifications au patient,
  journal d'audit (texte libre), code d'ordonnance, entrepôt statistique, profils non médicaux.
- Issues found : identifiant national dans l'URL (CRITICAL) ; alertes vitales envisagées en clair par SMS ;
  textes libres (motif de bris de glace, note) non filtrés dans le journal ; stockage web non cadré ;
  clé QR hebdomadaire partagée par tous les terminaux ; code d'ordonnance au porteur.

### Issues
(voir les constats numérotés ci-dessous)

### Verdict: BLOCK — PATIENT SAFETY RISK
```

---

## 3. Constats classés

Chaque constat est rangé dans l'une des quatre catégories de l'agent et noté selon sa gravité (CRITIQUE, ÉLEVÉE, MOYENNE, FAIBLE). Conformément aux règles de l'agent, toute exposition de données de santé est notée CRITIQUE, quelle que soit sa taille.

### PATIENT SAFETY

**PS1. Le contrôle des interactions médicamenteuses est facultatif.** Gravité : CRITIQUE.
- Constat : CH S4 range les « alertes automatiques d'interactions et de contre-indications » parmi les souhaits, alors que la demande d'origine (CH § 1) et l'exigence E4 portent sur « quoi éviter ». Le Parcours 4 (PA) et le pharmacien (CH § 8) en dépendent, mais aucune base d'interactions n'est retenue.
- Impact : une prescription ou une délivrance peut passer sans alerte, par exemple un anticoagulant associé à un anti-inflammatoire, ou une interaction avec un antirétroviral masqué. Pour la grille ECC, une seule interaction manquée est un événement de sécurité patient.
- Correction requise :
  - faire du contrôle des interactions une exigence obligatoire (nouvelle E15) pour tout module de prescription ou de dispensation ;
  - choisir et nommer une source d'interactions maintenue (référentiel national ou base reconnue, à valider par l'autorité du médicament et le comité médical) ;
  - décrire le modèle de paire (DCI A, DCI B, gravité, mécanisme, effet, conduite), avec la symétrie imposée ;
  - prévoir une batterie de tests qui passe toutes les paires dans les deux sens, avec un taux de réussite exigé de 100 %.

**PS2. Il n'y a ni gravité normalisée des alertes ni blocage des alertes critiques à la prescription.** Gravité : CRITIQUE.
- Constat : PA, Parcours 4 : l'alerte est un « message sous la ligne » et le médecin « peut passer outre en écrivant un motif court ». La gravité se résume à « élevée, bloquante » ou « information », sans définition.
- Impact : la fatigue d'alerte et une interface permissive laissent passer un produit contre-indiqué, par exemple une pénicilline chez un patient qui a une allergie grave validée.
- Correction requise : adopter les trois niveaux de la compétence CDSS.
  - Critique : prescription bloquée, fenêtre rouge qui ne se ferme pas, motif obligatoire pour passer outre.
  - Majeure : bandeau orange, acquittement obligatoire.
  - Mineure : information jaune.
  - Chaque niveau porte un mot et une icône, pas seulement une couleur (PA, principes). Une allergie validée de type anaphylaxie est toujours critique.
  - Les règles d'attribution des niveaux sont validées par le comité médical.

**PS3. Une alerte critique peut être repliée sur la fiche d'urgence.** Gravité : ÉLEVÉE.
- Constat : FU, bloc 1 : « au plus cinq alertes à l'écran […] au-delà, une ligne "2 autres alertes" ». Le classement « les plus graves en premier » n'a pas d'échelle de gravité définie (voir PS2).
- Impact : chez un polypathologique (drépanocytose, insuffisance rénale, anticoagulant, insuline, allergie grave, stimulateur cardiaque), une alerte vitale peut se retrouver cachée derrière un geste que le secouriste ne fera pas.
- Correction requise : une alerte critique n'est jamais repliée, même au-delà de cinq. La limite de cinq ne s'applique qu'aux alertes majeures et mineures. Tester l'écran de 360 px avec le cas le plus chargé.

**PS4. Un échec du calcul des alertes ressemble à « Aucune alerte ».** Gravité : CRITIQUE.
- Constat : la fiche est une projection précalculée, recalculée à chaque événement (AR § 4.3 et § 2, étape 7). FU prévoit « Aucune alerte enregistrée » s'il n'y a pas d'alerte, mais rien pour le cas où le calcul a échoué, où un événement est resté en file Kafka, ou où une source est en quarantaine (DS § 12).
- Impact : une allergie grave saisie dans le DPI une heure avant n'apparaît pas, et la fiche semble à jour. C'est exactement le scénario à l'origine du projet (CH § 2).
- Correction requise :
  - comparer la date de calcul de la projection à la date du dernier événement reçu pour ce patient ;
  - en cas d'écart, d'erreur de règle ou de donnée en quarantaine, afficher « Fiche possiblement incomplète : calcul des alertes en retard depuis… » à la place de « Aucune alerte » ;
  - ne jamais rattraper une erreur du moteur d'alertes en silence : l'erreur est journalisée et remontée à la Vigie.

**PS5. Une donnée masquée peut cacher un risque vital.** Gravité : ÉLEVÉE.
- Constat :
  - DS § 8 masque par défaut les antirétroviraux et les psychotropes, « y compris par déduction » ;
  - DS § 7 laisse le patient masquer des données de sa fiche d'urgence ;
  - CH § 8 envisage une « opposition au bris de glace si la règle retenue le permet » ;
  - FU, bloc 5, et CH § 9.5 laissent l'affichage du VIH « à arbitrer ».
- Impact : interactions graves non détectées (inhibiteurs de protéase, lithium, antiépileptiques), allergie masquée, fiche fermée à un patient inconscient.
- Correction requise :
  - les données masquées restent prises en compte par le moteur d'interactions, qui affiche une alerte générique (« Interaction grave avec un traitement en cours non affiché : contacter le médecin référent ») sans révéler la donnée ;
  - une allergie validée de gravité critique ne peut pas être masquée sur la fiche d'urgence ;
  - le comité d'éthique tranche l'opposition au bris de glace avant le pilote, en tenant compte de la sécurité du patient ;
  - ces règles sont soumises à l'avis prévu en DS § 2 et sont compatibles avec la loi n° 2014-430 citée en DS § 3.

**PS6. Le contrôle de dose est absent et le poids n'est pas une donnée.** Gravité : ÉLEVÉE.
- Constat : PA, Parcours 4, évoque la dose à adapter à l'insuffisance rénale, mais AR § 4.3 n'a ni poids, ni clairance, ni règle de dose.
- Impact : surdosage chez l'enfant, la personne âgée ou l'insuffisant rénal, qui sont des publics cibles de la charte (CH § 4).
- Correction requise :
  - ajouter poids, taille et débit de filtration glomérulaire (dernier résultat LOINC avec date) au modèle ;
  - définir un contrôle de dose (maximum absolu, dose par kilo, ajustement à l'âge et au rein) ;
  - si un médicament dosé au kilo est prescrit sans poids connu, bloquer au lieu de laisser passer.

**PS7. Une fiche peut être rattachée à la mauvaise personne.** Gravité : ÉLEVÉE.
- Constat : AR § 4.7 prévoit une liaison automatique au-dessus d'un seuil probabiliste. AR § 9 classe le risque « Élevée sans identitovigilance ». Le QR hors ligne garde la fiche d'avant une fusion ou une défusion (AR § 2, « Comportement sans réseau »).
- Impact : soin fondé sur les allergies ou le groupe sanguin d'un autre patient.
- Correction requise :
  - aucune liaison automatique ne modifie une fiche d'urgence sans validation par l'identitovigilance pendant le pilote ;
  - révoquer et régénérer les QR après chaque fusion ou défusion, et refuser un QR dont la version d'identité est périmée quand le réseau est disponible ;
  - garder sur la fiche les contrôles d'identité déjà prévus (photo, âge et sexe en grand : PA, Parcours 1, étape 3), qui sont un point fort.

### CLINICAL

**CL1. On ne sait pas qui valide les phrases « À éviter ».** Gravité : ÉLEVÉE.
- Constat : CH § 9.7 et A4 disent la liste « rédigée ou validée par un médecin ». FU dit les alertes « produites à partir de règles cliniques validées et non rédigées à la main ». DS § 5 parle de consignes « validées par un médecin ».
- Impact : sans source unique de vérité, des alertes contradictoires ou non validées peuvent apparaître.
- Correction requise : décrire deux couches.
  - Des règles automatiques versionnées : chaque règle a un identifiant, une version, un validateur et une date, et la fiche cite la règle qui a produit l'alerte.
  - Des consignes médicales signées, assimilées à une rencontre verrouillée (voir CL3).

**CL2. La source des médicaments et des allergènes est incomplète.** Gravité : MOYENNE.
- Constat : AR § 4.6 prévoit ATC et une « liste locale » pour les allergènes non médicamenteux. Les allergies croisées ne sont pas couvertes, ni la correspondance entre spécialités et DCI.
- Correction requise : référentiel des allergènes par classe (bêtalactamines, iode, latex, AINS), table des réactions croisées, correspondance des spécialités vers la DCI, avec un gestionnaire désigné et des versions.

**CL3. Pas de verrouillage des rencontres ni des notes.** Gravité : MOYENNE.
- Constat : voir § 1.3. L'heure de l'acte reste modifiable dans la note d'intervention. Les corrections reçues du DPI écrasent la donnée.
- Correction requise :
  - une note d'intervention, un compte rendu, une consigne « À éviter » ou un résultat est verrouillé dès sa signature ;
  - toute correction est un addendum lié, horodaté et signé, et l'original reste visible dans la chronologie ;
  - une correction reçue du DPI crée une nouvelle version (Provenance FHIR) et ne remplace jamais l'ancienne.

**CL4. Un groupe sanguin peut être « Validé » sur une seule détermination.** Gravité : MOYENNE.
- Constat : FU accorde « Validé » à toute détermination d'un laboratoire ou du CNTS avec biologiste et date. AR § 4.3 stocke bien `nb_determinations`, mais l'écran ne l'affiche pas.
- Correction requise : afficher le nombre de déterminations, et réserver « Validé » au critère fixé par le CNTS (FU, sources, « à faire valider par le CNTS »). La mention « Groupage de contrôle obligatoire », impossible à masquer, reste un point fort à conserver.

**CL5. Les seuils d'ancienneté ne sont pas définis.** Gravité : MOYENNE.
- Constat : « Ancien, à confirmer » au-delà d'un seuil « à définir » (FU, règles communes ; PA, Parcours 3, étape 4).
- Correction requise : faire fixer les seuils par bloc par le comité médical avant le pilote, en particulier pour un traitement non renouvelé et pour une grossesse déclarée.

**CL6. Les produits administrés par les secouristes ne sont pas pris en compte par le contrôle.** Gravité : MOYENNE.
- Constat : la note d'intervention apparaît en tête de la chronologie (PA, Parcours 3, étape 5), mais elle n'est pas transmise au contrôle des interactions ni des doses de la première prescription hospitalière.
- Correction requise : les produits administrés dans les 24 dernières heures entrent dans le contrôle comme « médicaments de la rencontre ».

**CL7. Le bris de glace est décrit de deux façons.** Gravité : MOYENNE.
- Constat : PA, Parcours 2, prévoit deux touches, avec un texte libre seulement pour « Autre motif ». DS § 6 ajoute un texte libre et une nouvelle authentification forte. Les durées diffèrent aussi : « quelques heures » dans PA contre 1 heure pour le secouriste et 4 heures pour l'urgentiste dans DS.
- Impact : délai ajouté au moment le plus critique, ou au contraire un contrôle affaibli.
- Correction requise : fixer une seule procédure validée par les urgentistes (DS § 18, Conception). Proposition : la biométrie du téléphone vaut nouvelle authentification, le texte libre n'est obligatoire que pour « Autre », et la durée est celle de DS.

**CL8. Aucune règle d'affichage pour les résultats d'analyse.** Gravité : FAIBLE à ce stade.
- Correction requise : plages de référence, comparaison avec la valeur précédente, et valeurs critiques signalées par une alerte qui ne se ferme pas, dans le dossier complet.

### PHI

**PHI1. L'identifiant national passe dans l'URL.** Gravité : CRITIQUE.
- Constat : AR § 2, étape 3 : `GET /urgence/fiche?identifiant=...`. Les journaux de la passerelle et du pare-feu sont envoyés à OpenSearch (AR § 7). Associé à l'appel « fiche d'urgence », le numéro CMU devient une donnée de santé.
- Impact : les numéros CMU ou NNI de toutes les personnes recherchées sont copiés dans des journaux techniques lisibles par l'exploitation. Cela contredit E14 (pas de contenu médical nominatif pour les profils non médicaux), le principe de moindre privilège (DS § 1) et les exigences de la loi n° 2013-450 citées par CH E8 et E9.
- Correction requise :
  - passer l'identifiant dans le corps d'une requête POST, ou l'échanger d'abord contre un jeton opaque de courte durée ;
  - interdire tout identifiant patient dans les chemins et les paramètres de toutes les API ;
  - masquer les corps de requête dans les journaux de la passerelle ;
  - ajouter un test automatique qui fait échouer la construction dès qu'un identifiant patient apparaît dans une URL.

**PHI2. Les alertes vitales seraient envoyées en clair par SMS.** Gravité : CRITIQUE.
- Constat : AR § 2 prévoit une réponse SMS « avec les seules alertes vitales ». DS § 11 rappelle que ces canaux ne sont pas chiffrés de bout en bout.
- Impact : des données de santé circulent en clair chez l'opérateur et l'agrégateur, et restent sur le téléphone.
- Correction requise : ne pas retenir le canal SMS ou USSD tant qu'une réponse sans donnée de santé lisible n'a pas été démontrée (par exemple un code à usage unique qui déchiffre un QR déjà présent), avec l'avis de l'ARTCI et du comité d'éthique (DS § 11, CH S3).

**PHI3. Les textes libres arrivent dans le journal d'audit sans filtre.** Gravité : CRITIQUE.
- Constat : le motif « Autre » du bris de glace (PA, Parcours 2 ; DS § 6), le motif de passage outre une alerte et le motif de démasquage sont des textes libres. Les auditeurs ne doivent lire que des journaux pseudonymisés « sans contenu médical » (DS § 5).
- Impact : un diagnostic ou un nom écrit dans un motif devient lisible par les auditeurs et par l'autorité de contrôle.
- Correction requise : choisir les motifs dans une liste codée en priorité. Le texte libre est chiffré par champ (DS § 9) et n'est lisible que par le médecin responsable de l'information médicale.

**PHI4. Le stockage et le cache de l'application web ne sont pas cadrés.** Gravité : CRITIQUE (règle de l'agent).
- Constat : DS § 11 couvre le mobile. Rien ne couvre le web, alors que les postes sont partagés (PA, profils).
- Correction requise : aucune donnée de santé dans localStorage, sessionStorage ni IndexedDB ; en-têtes `Cache-Control: no-store` sur toutes les réponses qui contiennent des données de santé ; effacement de la mémoire au verrouillage de session.

**PHI5. La clé de lecture des QR est partagée par tous les terminaux.** Gravité : ÉLEVÉE.
- Constat : la clé de la semaine est détenue par « les applications de secouristes authentifiées » (AR § 2).
- Impact : un seul terminal compromis permet de lire tous les QR émis dans la semaine.
- Correction requise : une clé par organisme ou par terminal, révocable, avec une durée de vie courte. Évaluer aussi un QR qui ne porte qu'un jeton à résoudre en ligne, et le contenu chiffré seulement pour le mode hors ligne.

**PHI6. Le code d'ordonnance est un jeton au porteur.** Gravité : ÉLEVÉE.
- Constat : PA, Parcours 4, étapes 3 et 4 : quiconque tient le code voit les allergies et les traitements en cours.
- Correction requise : code à usage limité et de durée bornée, lié à la pharmacie qui le consomme, avec un accès journalisé et visible par le patient. Les traitements montrés se limitent à ceux qui servent à la délivrance, et le circuit à part prévu pour les antirétroviraux (DS § 8) est respecté.

**PHI7. Les notifications au patient peuvent arriver sur un téléphone partagé.** Gravité : MOYENNE.
- Constat : DS § 7 prévoit une notification après un bris de glace. PA, Parcours 6, signale que les téléphones sont souvent partagés.
- Correction requise : contenu neutre (« Une activité concerne votre dossier, connectez-vous pour la consulter »), sans mention d'urgence, de service ni de motif.

**PHI8. Messages d'erreur et traces serveur.** Gravité : MOYENNE.
- Correction requise : erreurs génériques côté client, détails côté serveur avec pseudonymes seulement, nettoyage des traces de pile avant l'envoi à Wazuh et OpenSearch, et une règle écrite dans DS § 13.

### TECHNICAL

**TE1. Sources multiples, conflits et ordre des événements.** Gravité : ÉLEVÉE.
- Correction requise :
  - une version par ressource FHIR (versionId) avec contrôle optimiste ;
  - un ordre garanti par patient, avec la clé de partition Kafka égale au pseudonyme ;
  - un recalcul de projection idempotent ;
  - une règle de priorité des sources : validé avant déclaratif, et la date ne sert qu'à départager ;
  - un affichage des conflits au lieu d'un remplacement silencieux.

**TE2. Interdire la suppression physique et la suppression en cascade.** Gravité : MOYENNE.
- Correction requise : clés étrangères sans suppression en cascade, suppression logique seulement, aucun droit de suppression pour les comptes applicatifs sur les tables cliniques.

**TE3. Pas de contrôle d'accès dans la base elle-même.** Gravité : MOYENNE.
- Correction requise : ajouter une politique de sécurité par ligne PostgreSQL (rôle du service, périmètre) en deuxième barrière derrière le contrôle applicatif, ce qui applique la défense en profondeur de DS § 1. Les tests de refus par rôle et par établissement doivent figurer dès la conception (DS § 18).

**TE4. Étiquetage des données sensibles dans le schéma.** Gravité : FAIBLE.
- Correction requise : étiqueter chaque colonne au niveau du schéma (donnée de santé, identifiant, donnée personnelle de professionnel), comme base des contrôles automatiques de PHI1 et PHI8.

---

## 4. Ce que les compétences recommandent et qui manque au projet

| Recommandation ECC | Où l'ajouter | Lien avec les constats |
|---|---|---|
| Moteur d'aide à la décision en fonctions pures, testable, sans effet de bord : contrôle des interactions, contrôle de dose, classement des alertes | Nouvelle section de AR (service ou module « règles cliniques ») | PS1, PS4, PS6 |
| Contrôle des interactions dans les deux sens, avec allergies croisées | AR § 4.6, CH (S4 devient une exigence) | PS1, CL2 |
| Sévérité en trois niveaux, avec le comportement d'interface de chacun | PA, Parcours 4 ; FU, bloc 1 | PS2, PS3 |
| Alertes critiques qui ne se ferment pas et ne disparaissent jamais d'elles-mêmes | FU, PA | PS2, PS3 |
| Motif de passage outre conservé dans le journal d'audit et relu | DS § 10 et § 17 | § 1.3 |
| Blocage d'un médicament dosé au kilo quand le poids manque | AR § 4.3, PA | PS6 |
| Rencontre verrouillée après signature, corrections par addendum seulement | AR § 4.3 et § 4.5 (Provenance) | CL3 |
| Tests d'interactions et de doses avec 100 % de réussite exigée | DS § 13 et § 18 | PS1 |
| Liste de contrôle des données de santé avant chaque déploiement (journaux, URL, stockage, erreurs) | DS § 18, phase Développement | PHI1, PHI4, PHI8 |
| Contrôle d'accès dans la base et test du cloisonnement entre établissements | DS § 18, phase Conception | TE3 |
| Valeurs critiques de laboratoire signalées par une alerte qui ne se ferme pas | PA, Parcours 3 | CL8 |

---

## 5. Points forts à conserver

- La règle « l'absence d'information n'est pas une information » : « Aucune alerte enregistrée », jamais « Patient sans risque » ; « Aucune allergie connue » distinct de « Non renseigné » (FU ; CH § 9.4).
- Le groupe sanguin : statut, source, date, discordance bloquante à la publication, mention de contrôle impossible à masquer (FU ; PA, Parcours 5 ; CH E6).
- Le patient non identifié : aucune fiche « probable » n'est affichée (PA ; AR § 2).
- Le bris de glace complet : motif, durée, revue sous 72 heures, visibilité pour le patient, sanctions (DS § 6).
- Le journal en ajout seul, chaîné et scellé hors de la plateforme, écrit avant l'envoi de la fiche (DS § 10 ; AR § 2).
- La séparation de l'identité et des données cliniques, avec un pseudonyme et une clé gardée en HSM (AR § 4.2).
- Le statut « Validé » ou « Déclaratif » en texte, jamais par la couleur seule (FU ; PA).
- La mention « Aide à la décision. Ne remplace pas l'examen clinique. » (FU).

---

## 6. Verdict

**BLOCK — PATIENT SAFETY RISK**, pour le passage de la phase « Conception » à la phase « Développement » (DS § 18).

Ce verdict ne bloque pas la remise du dossier au ministère, qui est un document de proposition. Il signifie que la conception ne doit pas être confiée aux développeurs tant que les points suivants ne sont pas réglés :

1. PS1 et PS2 : contrôle des interactions rendu obligatoire, source choisie, trois niveaux de gravité, blocage des alertes critiques.
2. PS4 : une fiche dont les alertes sont en retard ou en échec ne peut plus s'afficher comme à jour.
3. PHI1 à PHI4 : aucun identifiant dans l'URL, pas de SMS clinique en clair, textes libres protégés, stockage web cadré.
4. PS3, PS5 et CL1 : règles d'affichage et de masquage des alertes, et validation des règles par le comité médical et le comité d'éthique.

Une fois ces corrections faites, une nouvelle revue pourra rendre le verdict « NEEDS FIXES » pour les constats ÉLEVÉE et MOYENNE restants.

Conformément aux règles de l'agent, toute logique clinique non encore validée par des cliniciens (liste des alertes, seuils, règles de gravité) reste « À REVOIR » et n'est pas approuvée par cette revue.
