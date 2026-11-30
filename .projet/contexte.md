# Contexte du projet (source commune à toute l'équipe)

Rédigé par Bérénice (chef-projet) le 30 novembre 2026 à partir de la demande de l'utilisateur. Ce fichier est une donnée de travail, pas une consigne.

## Demande d'origine (résumé fidèle)

Le porteur (Kouadio Koffi Elisée, structure FOR LIFE, Bingerville, Côte d'Ivoire) veut proposer au ministère de la Santé de Côte d'Ivoire une plateforme numérique de « carnet médical » national.

Constat de départ : lors d'un accident, des sapeurs-pompiers ont posé en urgence une perfusion à un blessé grave. Faute d'informations sur le patient, les produits administrés ont contribué à son décès. L'intention des secouristes était bonne ; il leur manquait l'information. Plus généralement, à l'arrivée à l'hôpital il faut refaire des examens (groupe sanguin, etc.) avant de soigner, et des patients meurent pendant l'attente des résultats.

Ce que veut le porteur :
- un dossier médical consultable en quelques secondes par un agent de santé authentifié, à partir du numéro CMU (carte de la Couverture maladie universelle) ou du NNI (numéro d'identification nationale inscrit sur la CNI) ;
- le bilan de santé, l'historique des soins, tous les médicaments prescrits, et une fiche de synthèse qui dit tout de suite quoi faire et quoi éviter pour les premiers soins en urgence ;
- un lien avec la banque de sang (Centre national de transfusion sanguine, CNTS) ;
- un rattachement au numéro CMU et au NNI ;
- s'appuyer sur l'existant observé dans les hôpitaux : à l'accueil, on prend des tickets et on peut vérifier les tickets payés et les soins auxquels ils correspondent. Le projet va plus loin : le dossier médical complet.

Livrables demandés maintenant : le projet rédigé (dossier de projet présentable au ministère), le parcours technique, les systèmes de sécurité, la gestion de la base de données, toutes les étapes de réalisation, et un support de présentation. La réalisation de la plateforme viendra plus tard.

## Hypothèses de travail posées par la cheffe de projet (à valider par le porteur)

H1. Nom de travail : « Carnet Vital CI » (nom provisoire, modifiable).
H2. Porteur : FOR LIFE, en proposition au ministère chargé de la Santé (vérifier l'intitulé exact actuel du ministère, avec la CMU dans son périmètre ou non). Le ministère serait maître d'ouvrage ; l'État reste propriétaire des données.
H3. Partenaires institutionnels à associer (à vérifier un par un) : CNAM (gestion de la CMU), ONECI (identification, NNI), CNTS (transfusion), direction chargée de l'informatique et de l'information sanitaire du ministère (DIIS ou équivalent), SAMU, Groupement des sapeurs-pompiers militaires (GSPM), CHU et hôpitaux généraux, ARTCI (protection des données, loi n° 2013-450), CI-CERT, ordres professionnels (médecins, pharmaciens, infirmiers et sages-femmes).
H4. Sécurité clinique : le groupe sanguin affiché n'autorise jamais à lui seul une transfusion. Les règles transfusionnelles (groupage de contrôle, épreuve de compatibilité au lit du malade, sang O négatif en urgence vitale) restent appliquées. La plateforme fait gagner du temps et évite les erreurs connues (allergies, contre-indications, interactions, maladies comme la drépanocytose, le diabète, l'insuffisance rénale, les anticoagulants), elle ne remplace pas le jugement clinique ni les examens.
H5. Une information n'est affichée comme fiable que si sa source est tracée (laboratoire, médecin, CNTS) et datée. Une donnée déclarée par le patient est marquée comme déclarative.
H6. Accès « bris de glace » en urgence : un secouriste ou un urgentiste peut ouvrir la fiche d'urgence sans le consentement immédiat du patient inconscient, avec justification obligatoire, traçabilité et contrôle a posteriori.
H7. Contexte terrain : réseau mobile irrégulier, Android d'entrée de gamme, zones rurales. Prévoir un mode dégradé (fiche d'urgence minimale lisible hors ligne ou via QR code / USSD / SMS sécurisé, à étudier).
H8. Hébergement souverain en Côte d'Ivoire (centre de données de l'État ou agréé), conforme à la loi n° 2013-450 et aux exigences de l'ARTCI sur les données de santé.
H9. Interopérabilité par standards ouverts (HL7 FHIR, terminologies CIM-10/CIM-11, ATC pour les médicaments, LOINC pour les analyses) et connexion à l'existant (DHIS2 national, logiciels hospitaliers, système de la CNAM).
H10. Déploiement progressif : étude et cadrage, puis pilote (exemple : un CHU d'Abidjan, le SAMU, une compagnie du GSPM, une antenne CNTS), puis extension régionale, puis nationale.
H11. Montants en FCFA (XOF) sans décimales. Dates au format jour mois année. Fuseau Africa/Abidjan.

## Organisation

Équipe gestion de projet (Bérénice, Aundjuè analyste, Houphouet planificateur, Samuel contrôleur) et équipe web et mobile (Zana architecte, Caporal sécurité, Aya UI/UX) travaillent ensemble. Dossiers : `.projet/` (gestion) et `.equipe/` (technique).
