# Parcours utilisateurs de « Carnet Vital CI »

Rédigé par Aya (UI/UX) le 30 novembre 2026, tâche T04. Document de travail pour illustrer le dossier de projet présenté au ministère de la Santé. Les profils ci-dessous sont des hypothèses de conception : aucun entretien avec des utilisateurs réels n'a encore eu lieu. Ils devront être confrontés au terrain pendant la phase d'étude (observation au SAMU, dans une compagnie du GSPM, dans un service d'urgences de CHU, dans une pharmacie et à l'accueil d'un hôpital).

## Principes de conception retenus

Ces règles s'appliquent à tous les écrans et servent de grille de relecture.

- Sur mobile, l'action principale est visible sans défiler.
- Zones tactiles d'au moins 44 × 44 px (le niveau AA de WCAG 2.2 exige 24 px, on vise le niveau renforcé à cause des gants et du stress).
- Libellés toujours visibles, jamais remplacés par une icône seule ni par un texte d'exemple dans le champ.
- Boutons formulés par ce qui va se passer : « Ouvrir la fiche d'urgence », « Envoyer l'ordonnance à la pharmacie », pas « Valider » ni « OK ».
- Contrastes AA au minimum (4,5:1 pour le texte courant), et texte de 17 px au moins sur mobile pour la lecture en plein soleil.
- Le rouge est réservé aux alertes vitales. Une information n'est jamais portée par la couleur seule : chaque alerte a aussi un mot (« ALERTE », « Validé », « Déclaratif ») et une icône textuelle.
- Chaque donnée clinique porte sa source et sa date. Une donnée déclarée par le patient est marquée « Déclaratif » (hypothèse H5 du contexte).
- La plateforme aide à décider et ne remplace ni le jugement clinique ni les examens (hypothèse H4).

## Arborescence proposée

Application mobile des intervenants de terrain (secouristes, urgentistes en intervention) :

1. Connexion de l'agent (identifiant professionnel puis code ou biométrie du téléphone, à définir par l'équipe sécurité).
2. Rechercher un patient : numéro CMU, NNI, scan de la carte CMU, patient sans papiers. Empreinte et photo en option « à l'étude ».
3. Écran de bris de glace (motif obligatoire).
4. Fiche d'urgence (lecture seule).
5. Envoyer la fiche à l'hôpital d'accueil, appeler un contact d'urgence.
6. Ajouter une note d'intervention (produits administrés, heure, constantes).

Application web des établissements (hôpital, centre de santé, pharmacie, laboratoire, CNTS) :

1. Accueil et identification du patient (recherche, contrôle d'identité, ticket et prise en charge CMU).
2. Dossier patient : bandeau d'alertes, synthèse, chronologie des soins, prescriptions et médicaments, analyses, documents, « qui a consulté ».
3. Prescrire (ordonnance électronique avec contrôle d'allergies et d'interactions).
4. Dispenser (pharmacie : lecture de l'ordonnance, délivrance, substitution).
5. Saisir ou valider un résultat (laboratoire, CNTS).
6. Espace d'administration et de contrôle des accès (hors périmètre de ce document).

Espace patient (mobile, web léger, et à étudier : USSD ou SMS pour les téléphones simples) :

1. Ma fiche d'urgence (ce que voit un secouriste).
2. Mes contacts d'urgence et mes informations déclaratives.
3. Qui a ouvert mon dossier.
4. Signaler un accès que je ne reconnais pas.

## Profils (hypothèses)

Chaque profil indique le contexte supposé, ce dont la personne a besoin et ce qui peut la freiner. Ces éléments sont à vérifier sur le terrain.

| Profil | Contexte supposé | Besoin principal | Contraintes |
|---|---|---|---|
| Secouriste ou sapeur-pompier (GSPM, protection civile, Croix-Rouge) | Bord de route, de jour comme de nuit, patient souvent inconscient | Savoir en moins de 10 secondes ce qu'il ne faut pas faire et ce qui est risqué | Gants, soleil, stress, réseau faible, téléphone Android d'entrée de gamme, une seule main libre |
| Urgentiste (SAMU, service d'urgences) | Régulation, ambulance ou salle de déchocage | Fiche d'urgence complète, traitements en cours, antécédents | Plusieurs patients en même temps, interruptions constantes |
| Médecin traitant ou médecin hospitalier | Consultation ou hospitalisation | Dossier complet et chronologique, prescrire sans erreur | Temps de consultation court, poste partagé, connexion variable |
| Pharmacien (officine ou pharmacie hospitalière) | Comptoir, file d'attente | Lire l'ordonnance, vérifier allergies et interactions, tracer la délivrance | Ne doit voir que ce qui sert à la dispensation |
| Biologiste de laboratoire ou agent du CNTS | Laboratoire, poste de saisie | Publier un résultat validé, en particulier le groupe sanguin | La donnée publiée engage sa responsabilité, risque d'erreur d'identité du patient |
| Agent d'accueil | Guichet d'entrée de l'hôpital | Identifier le patient, vérifier la CMU et les tickets payés, ouvrir la venue | Ne doit pas voir les données médicales |
| Patient (et aidant) | Domicile, téléphone personnel parfois partagé | Savoir ce qui est écrit sur lui et qui l'a lu, tenir ses contacts à jour | Niveau de lecture variable, langue, téléphone simple, crainte sur la confidentialité |

## Parcours 1 : urgence sur la route

Situation : un accident de la circulation, un homme inconscient, deux sapeurs-pompiers sur place. L'objectif est d'afficher la fiche d'urgence avant la pose de la perfusion, c'est-à-dire le cas exact qui est à l'origine du projet.

| Étape | Ce que fait l'intervenant | Friction attendue | Réponse prévue |
|---|---|---|---|
| 1 | Ouvre l'application, déjà connectée en début de garde | Reconnexion longue, mot de passe oublié avec des gants | Session de garde ouverte au début du service, déverrouillage par code court ou biométrie du téléphone (à valider par la sécurité) |
| 2 | Cherche une pièce sur le patient | Portefeuille introuvable, carte abîmée | L'écran de recherche propose cinq entrées de même taille, dans l'ordre de fréquence supposée (voir ci-dessous) |
| 3 | Identifie le patient | Erreur de saisie, homonyme | Confirmation par photo d'identité si elle existe, âge et sexe affichés en grand avant d'ouvrir la fiche |
| 4 | Passe l'écran de bris de glace | Écran vécu comme une perte de temps | Un seul choix de motif en un geste, motif « patient inconscient » proposé en premier, puis bouton « Ouvrir la fiche d'urgence (accès tracé) » |
| 5 | Lit la fiche d'urgence | Trop d'informations, texte petit, reflets | Alertes vitales en tête sur fond rouge, phrases courtes, police de 17 px minimum, aucune donnée secondaire avant les alertes |
| 6 | Agit (choix du soluté, des produits) | Doute sur la fiabilité d'une donnée | Chaque ligne porte « Validé » ou « Déclaratif », la source et la date |
| 7 | Prévient l'hôpital d'accueil et la famille | Numéro à recopier | Bouton « Envoyer la fiche à l'hôpital d'accueil » et bouton d'appel direct du contact d'urgence |
| 8 | Note ce qui a été administré | Pas le temps pendant l'intervention | Note rapide possible après coup, avec heure de l'acte modifiable, transmise au dossier |

### Les modes de recherche, du plus rapide au plus fragile

Numéro CMU. Champ numérique, clavier chiffres, chiffres regroupés pour la relecture, bouton « Rechercher ce numéro CMU ». Depuis un décret de juillet 2024, le numéro d'immatriculation CMU sert d'identifiant de santé dans les établissements publics et privés, ce qui en fait l'entrée par défaut. Le format exact du numéro (longueur, clé de contrôle) est à vérifier auprès de la CNAM : la maquette utilise un numéro manifestement fictif.

Scan de la carte CMU. La carte porte un code datamatrix. Le scan évite la saisie et les erreurs de frappe. Friction : caméra lente sur un téléphone d'entrée de gamme, lumière forte, carte rayée. Réponse : lampe du téléphone activable depuis l'écran de scan, cadre de visée large, retour automatique vers la saisie manuelle après quelques secondes d'échec. Ce que contient exactement le datamatrix et la possibilité de le lire hors de l'outil de la CNAM sont à vérifier.

NNI. Même écran que la CMU, onglet distinct, pour une personne qui a sa CNI mais pas sa carte CMU. Le rapprochement entre NNI et numéro CMU dépend des échanges avec l'ONECI et la CNAM (à vérifier, voir l'architecture).

Empreinte digitale, à étudier. Utile pour un patient inconscient sans papiers, si les bases d'enrôlement le permettent. Frictions : lecteur d'empreinte à fournir aux équipes, mains blessées ou souillées, cadre légal de l'usage de la biométrie par un secouriste (ARTCI). Le bouton figure dans l'arborescence avec la mention « À l'étude » et n'apparaît pas dans la maquette de démonstration.

Photo du visage, à étudier avec prudence. La reconnaissance faciale sur un blessé est peu fiable et pose des questions de libertés publiques. Proposition : ne pas l'utiliser pour retrouver un patient, seulement pour confirmer une identité déjà trouvée (afficher la photo d'identité enregistrée à côté du nom).

Patient sans papiers et non identifiable. Bouton « Patient non identifié ». Il crée un dossier provisoire d'urgence avec un identifiant temporaire, l'heure, le lieu, le sexe et l'âge apparents, et un signe distinctif facultatif. Les soins et produits administrés y sont notés. À l'hôpital, l'agent d'accueil ou la cellule d'identitovigilance rapproche ce dossier provisoire du vrai dossier dès que l'identité est connue. Aucune fiche d'urgence ne peut être affichée tant que l'identité n'est pas établie : l'écran le dit clairement (« Aucun antécédent connu pour ce patient non identifié. Appliquer les protocoles standards. »), pour éviter de soigner sur la base du dossier de quelqu'un d'autre.

### Réseau absent

Hypothèse H7 du contexte : réseau irrégulier. Si la recherche échoue faute de réseau, l'écran affiche « Pas de réseau. Nouvelle tentative automatique. » et propose les solutions de repli à l'étude (QR code de la fiche d'urgence porté par le patient, USSD ou SMS sécurisé). Le choix de ces solutions relève de l'architecture et de la sécurité.

## Parcours 2 : bris de glace

Le bris de glace permet d'ouvrir la fiche d'urgence sans le consentement immédiat d'un patient qui ne peut pas le donner (hypothèse H6).

1. L'intervenant a trouvé le patient. L'écran affiche le nom, l'âge, le sexe et la photo s'il y en a une, puis : « Ce patient n'a pas donné son accord. Vous pouvez ouvrir sa fiche d'urgence si son état l'exige. Cet accès est enregistré et contrôlé. »
2. Choix du motif, en gros boutons : « Patient inconscient », « Détresse vitale », « Patient incapable de répondre », « Autre motif (à préciser) ». Le champ texte n'est obligatoire que pour « Autre motif ».
3. Bouton principal : « Ouvrir la fiche d'urgence (accès tracé) ». Bouton secondaire : « Annuler ».
4. La fiche d'urgence s'ouvre avec un bandeau orange permanent « Accès d'urgence tracé, motif : patient inconscient, 14 h 32 ».
5. Le périmètre est limité à la fiche d'urgence. Le dossier complet demande un accès normal (prise en charge dans un établissement). Hypothèse à valider : durée d'accès limitée à quelques heures.
6. Après coup, le patient voit l'accès dans « Qui a ouvert mon dossier », avec le nom de l'intervenant, son service et le motif. Un contrôle a posteriori est fait par un responsable désigné (organisation à définir par la sécurité et le ministère).

Frictions et réponses. L'écran ajoute un geste au moment le plus tendu : on le limite à deux touches. Un intervenant peut être tenté de choisir un motif au hasard : le contrôle a posteriori et l'information du patient servent de garde-fou, et la phrase de l'étape 1 le rappelle sans culpabiliser.

## Parcours 3 : consultation hospitalière

Situation : le patient du parcours 1 arrive aux urgences d'un CHU, puis il est hospitalisé.

| Étape | Acteur | Ce qui se passe | Friction | Réponse prévue |
|---|---|---|---|---|
| 1 | Agent d'accueil | Recherche par CMU ou rapprochement du dossier provisoire, vérification de la prise en charge et des tickets payés | Patient arrivé sans papiers, famille absente | Liste des arrivées « SAMU / GSPM » avec la fiche transmise par les secouristes, rapprochement guidé |
| 2 | Agent d'accueil | Ouvre la venue (urgences, consultation, hospitalisation) | L'agent pourrait voir des données médicales | Son écran ne montre que l'identité, la couverture et les tickets, jamais le contenu médical |
| 3 | Médecin | Ouvre le dossier, lit le bandeau d'alertes puis la synthèse | Bandeau trop chargé qui finit par être ignoré | Trois à cinq alertes au plus, classées, les autres dans la synthèse |
| 4 | Médecin | Consulte la chronologie, les analyses, les documents | Données en double ou anciennes | Filtres par type et par période, date et source sur chaque ligne, mention « ancien » au-delà d'un seuil à définir par les médecins |
| 5 | Médecin | Lit la note d'intervention des secouristes (produits administrés) | Information perdue entre la route et l'hôpital | La note apparaît en tête de la chronologie avec l'heure |
| 6 | Médecin | Rédige son compte rendu et ses prescriptions | Double saisie avec le logiciel hospitalier | Interopérabilité prévue (hypothèse H9), hors périmètre de ce document |

## Parcours 4 : prescription et dispensation

1. Le médecin ouvre « Prescrire ». Les allergies et traitements en cours restent visibles à droite pendant toute la saisie.
2. Il cherche un médicament par sa DCI. Si le produit déclenche une alerte (allergie connue, interaction avec un anticoagulant, dose à adapter à une insuffisance rénale), un message s'affiche sous la ligne, avec la raison et la source : « Allergie aux pénicillines, validée par Dr Démo, 12 mars 2025 ». Le médecin peut passer outre en écrivant un motif court.
3. Bouton « Signer et envoyer l'ordonnance ». Le patient reçoit un code d'ordonnance (SMS ou papier) pour la pharmacie de son choix.
4. Le pharmacien saisit ou scanne le code, voit l'ordonnance, les allergies et les traitements en cours, rien d'autre du dossier.
5. Il délivre ligne par ligne. En cas de rupture ou de substitution, il le note. Bouton « Enregistrer la délivrance ».
6. Les traitements délivrés alimentent la liste « Traitements en cours » de la fiche d'urgence, avec la date de délivrance.

Frictions. Les alertes trop fréquentes finissent ignorées : on n'affiche que les alertes de gravité élevée de façon bloquante, les autres en information. Les traitements achetés sans ordonnance ou hors plateforme n'apparaissent pas : le patient ou le médecin peut les ajouter en « Déclaratif ». Le pharmacien sans connexion : à étudier avec l'architecture (code d'ordonnance vérifiable plus tard).

## Parcours 5 : mise à jour du groupe sanguin par un laboratoire ou le CNTS

1. Le biologiste ou l'agent du CNTS identifie le patient par CMU ou NNI et vérifie l'identité sur le prélèvement (nom, date de naissance, numéro).
2. Il saisit ou importe le résultat : groupe ABO, Rhésus, et si disponibles phénotype et recherche d'agglutinines irrégulières (RAI) avec sa date.
3. Le résultat n'est publié que s'il est validé par un biologiste habilité. Bouton « Valider et publier le groupe sanguin ».
4. Si un groupe différent existait déjà, la publication est bloquée et l'écran affiche « Discordance avec un groupe déjà enregistré (A Rh+, laboratoire X, 2023). Vérifier l'identité et le prélèvement avant de publier. » La discordance est signalée aux deux structures.
5. Sur la fiche d'urgence, le groupe s'affiche avec sa source, sa date, et toujours la mention « Groupage de contrôle obligatoire avant transfusion ».

Frictions. Le risque principal est l'erreur d'identité au prélèvement. La double détermination et le contrôle au lit du malade restent la règle (hypothèse H4). Un groupe déclaré par le patient (ancienne carte de donneur, souvenir) peut être noté mais reste « Déclaratif » et n'est jamais présenté comme un groupe validé.

## Parcours 6 : le patient consulte qui a ouvert son dossier

1. Le patient se connecte à son espace (méthode à définir par la sécurité, avec une variante pour les téléphones simples).
2. Il ouvre « Qui a ouvert mon dossier ». La liste montre, du plus récent au plus ancien : date et heure, nom et fonction de la personne, structure, ce qui a été lu (fiche d'urgence ou dossier complet), et le motif pour un accès d'urgence.
3. Les accès d'urgence sont repérés par l'étiquette « Accès d'urgence » et une phrase d'explication (« Un secouriste a ouvert votre fiche d'urgence parce que vous étiez inconscient »).
4. Bouton « Je ne reconnais pas cet accès ». Il crée un signalement traité par le responsable désigné, avec un accusé de réception.

Frictions. Le vocabulaire administratif ou technique (« bris de glace », « habilitation ») inquiète ou n'est pas compris : l'espace patient emploie des phrases simples. Un téléphone partagé dans la famille expose l'historique : prévoir un code propre à l'espace patient. Les langues nationales et la lecture vocale sont à étudier avec les associations de patients.

## Questions ouvertes

- Format exact du numéro CMU et contenu lisible du datamatrix de la carte (CNAM).
- Accès au NNI et à la biométrie d'enrôlement, et cadre légal de leur usage par des secouristes (ONECI, ARTCI).
- Durée d'un accès d'urgence et organisation du contrôle a posteriori.
- Liste et ordre des alertes vitales, à valider par un comité de médecins urgentistes.
- Solutions hors réseau (QR code, USSD, SMS) à arbitrer avec l'architecture et la sécurité.

## Sources

- Décret faisant du numéro CMU l'identifiant de santé (juillet 2024) : https://www.koaci.com/index.php/article/2024/07/10/cote-divoire/sante/cote-divoire-le-numero-dimmatriculation-de-la-cmu-desormais-utilise-comme-identifiant-de-sante-dans-les-etablissements-publics-et-prives_179335.html et https://news.abidjan.net/articles/732760/cote-divoire-le-numero-dimmatriculation-de-la-cmu-comme-identifiant-de-sante-unique-dans-tous-les-etablissements-sanitaires-du-pays
- Démarches CMU (portail de l'administration ivoirienne) : https://servicepublic.gouv.ci/accueil/detaildemarcheparticulier/1/191/14
- Carte CMU et code datamatrix : https://peopleid.zetes.com/sites/default/files/references/pdf/cs_cnam_fr_0.pdf
- Taille des cibles tactiles, WCAG 2.2 (2.5.8 niveau AA, 24 px ; 2.5.5 niveau AAA, 44 px) : https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum et https://www.w3.org/WAI/WCAG22/Understanding/target-size-enhanced
