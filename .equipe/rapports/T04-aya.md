# Rapport T04, Aya (UI/UX)

Date : 30 novembre 2026.

## STATUT

TERMINÉ.

## RÉSUMÉ

Les parcours de sept profils sont décrits, tous marqués comme hypothèses : secouriste, urgentiste, médecin, pharmacien, biologiste ou CNTS, agent d'accueil et patient. Six parcours sont détaillés étape par étape, avec les frictions et la réponse prévue pour chacune : urgence sur la route (CMU, NNI, scan du datamatrix, empreinte et photo à l'étude, patient non identifié), bris de glace, consultation hospitalière, prescription et dispensation, groupe sanguin publié par un laboratoire ou le CNTS, et « qui a ouvert mon dossier ». J'ai aussi fixé l'ordre exact de la fiche d'urgence et ses règles d'affichage : statut validé ou déclaratif, source et date sur chaque ligne, avertissement transfusionnel impossible à masquer, « Non renseigné » plutôt qu'un vide. Deux maquettes HTML autonomes l'illustrent sur un patient fictif cohérent d'un écran à l'autre (« DÉMO Paul »).

## FICHIERS

- `.equipe/design/parcours.md`
- `.equipe/design/fiche-urgence.md`
- `.equipe/design/maquette-mobile-urgence.html` (360 px, fiche d'urgence après recherche CMU, barre d'action fixe en bas)
- `.equipe/design/maquette-web-dossier.html` (1280 px, bandeau d'alertes, synthèse en colonne fixe, onglets chronologie, prescriptions, analyses, documents, « qui a consulté »)
- `.equipe/rapports/T04-aya.md`

## VÉRIFICATIONS

- Les maquettes ne chargent aucune ressource externe : CSS dans le fichier, police système, un petit script pour les onglets du web. Sans JavaScript, tous les onglets restent visibles. Je n'ai pas fait d'ouverture dans un navigateur ni de test automatisé de contraste, car je n'ai pas de commande shell. La relecture du code est manuelle.
- Les contrastes ont été choisis pour dépasser 4,5:1 : texte blanc sur vert #0B5F36 et sur rouge #A4161A, environ 7:1 ; texte #6B3000 sur fond orange clair, environ 9:1. Ces valeurs sont des estimations à confirmer avec un outil de mesure.
- Zones tactiles : 44 px au moins partout, 48 px pour les boutons mobiles. WCAG 2.2 demande 24 px au niveau AA (2.5.8) et 44 px au niveau AAA (2.5.5). Les 44 px sont retenus à cause des gants.
- Mention « Maquette, données fictives » en tête de chaque maquette. Numéros, noms et structures manifestement fictifs.
- Le décret de juillet 2024 qui fait du numéro CMU l'identifiant de santé et le datamatrix de la carte CMU ont été vérifiés par recherche web (sources dans `parcours.md`).

## HYPOTHÈSES

- Les profils et les frictions ne viennent pas d'observations de terrain.
- Ordre de la fiche et formulation des alertes vitales : proposition de conception, à valider par un comité d'urgentistes. Le contenu clinique de l'exemple (anticoagulant, insuline, insuffisance rénale, stimulateur) est illustratif.
- Durée limitée de l'accès d'urgence, contrôle a posteriori par un responsable désigné.

## RISQUES ET POINTS OUVERTS

- Le format exact du numéro CMU et le contenu lisible du datamatrix restent à vérifier auprès de la CNAM.
- Empreinte et photo : cadre légal (ARTCI) et faisabilité technique à étudier. La maquette ne les montre pas.
- Le bouton mobile dit « Envoyer la fiche à l'hôpital » (forme courte pour 360 px). Le libellé complet « à l'hôpital d'accueil » est à tester.
- L'affichage de données sensibles (VIH, santé mentale) sur la fiche d'urgence est à arbitrer.
- Mode hors réseau (QR code, USSD, SMS) : décision d'architecture et de sécurité.

## SUITE PROPOSÉE

Faire relire les deux maquettes par un urgentiste et un sapeur-pompier, puis faire un test de lecture en plein soleil sur un Android d'entrée de gamme avec un chronomètre (objectif : moins de 10 secondes pour citer les alertes). Mesurer les contrastes avec un outil. Ajouter ensuite les écrans de recherche et de bris de glace.
