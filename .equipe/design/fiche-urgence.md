# Fiche d'urgence : contenu, ordre et règles d'affichage

Rédigé par Aya (UI/UX) le 30 novembre 2026, tâche T04. La fiche d'urgence est l'écran que voit un secouriste ou un urgentiste après avoir trouvé le patient. Elle doit se lire en moins de 10 secondes, en plein soleil, avec des gants. L'ordre ci-dessous est une proposition de conception : il doit être validé par un groupe de médecins urgentistes (SAMU, GSPM, services d'urgences) avant le pilote.

## Ordre d'affichage

L'ordre suit une question simple : qu'est-ce qui peut tuer le patient dans les prochaines minutes si on l'ignore ? Les blocs 0 à 3 doivent tenir sur le premier écran d'un téléphone de 360 px de large.

| Rang | Bloc | Contenu | Pourquoi à ce rang |
|---|---|---|---|
| 0 | Identité de contrôle | Nom, prénom, âge, sexe, photo d'identité si elle existe, numéro de recherche masqué en partie | Éviter de soigner sur la fiche d'un autre |
| 0 bis | Bandeau d'accès | « Accès d'urgence tracé », motif, heure (orange, permanent) | Rappeler que l'accès est enregistré |
| 1 | Alertes vitales | Trois à cinq phrases courtes « À éviter » ou « Attention », générées à partir des blocs suivants | C'est la réponse directe au constat d'origine du projet |
| 2 | Allergies | Substance ou classe, type de réaction (anaphylaxie, éruption), statut validé ou déclaratif, date | Première cause d'erreur évitable lors des premiers soins |
| 3 | Groupe sanguin | ABO et Rhésus, source (laboratoire ou CNTS), date, mention transfusionnelle fixe | Gagner du temps de préparation sans sauter le contrôle |
| 4 | Traitements en cours | Anticoagulants et antiagrégants d'abord, puis insuline et antidiabétiques, puis le reste ; DCI, dose si connue, date de dernière délivrance | Risques hémorragiques et hypoglycémiques |
| 5 | Maladies chroniques | Drépanocytose, diabète, insuffisance rénale, insuffisance cardiaque, épilepsie, asthme, VIH si le patient a accepté qu'il figure sur la fiche (à arbitrer), etc. | Adaptent le choix des solutés et des produits |
| 6 | Implants et dispositifs | Stimulateur cardiaque (pacemaker), défibrillateur implanté, valve mécanique, prothèse, dérivation | Conduite à tenir pour la défibrillation et l'imagerie |
| 7 | Grossesse | « Enceinte, environ X semaines, déclaré le… » ou « Non renseigné ». Bloc affiché pour les patientes en âge de procréer | Change les produits et la position de transport |
| 8 | Contacts d'urgence | Nom, lien, bouton d'appel direct | Prévenir et obtenir des informations |
| 9 | Structure et médecin référents | Établissement de suivi, médecin traitant, téléphone du service | Joindre quelqu'un qui connaît le patient |
| 10 | Dernière mise à jour | Date de la dernière modification de la fiche et date de la dernière consultation | Mesurer la fraîcheur de l'ensemble |

En bas d'écran, une barre fixe porte les deux actions de terrain : « Envoyer la fiche à l'hôpital d'accueil » (action principale) et « Appeler » le premier contact d'urgence.

## Les alertes vitales (bloc 1)

Les alertes sont des phrases d'action, pas des diagnostics. Elles sont produites à partir de règles cliniques validées et non rédigées à la main par chaque utilisateur.

Exemples de formulation retenus pour la maquette (à valider par les médecins) :

- « À éviter : pénicillines et dérivés (allergie grave validée). »
- « Attention : anticoagulant en cours, risque hémorragique. Demander l'INR à l'arrivée. »
- « Attention : diabète sous insuline. Contrôler la glycémie capillaire avant tout soluté. »
- « Attention : insuffisance rénale. Prudence sur le remplissage et les produits toxiques pour le rein. »
- « Porteur d'un stimulateur cardiaque. »

Règles : au plus cinq alertes à l'écran, les plus graves en premier ; au-delà, une ligne « 2 autres alertes » ouvre la liste complète. Le fond rouge est réservé à ce bloc. Chaque alerte reprend le statut de la donnée qui la produit (une alerte issue d'une donnée déclarative porte aussi la mention « Déclaratif »). La fiche rappelle en pied de bloc : « Aide à la décision. Ne remplace pas l'examen clinique. »

Si aucune alerte n'existe, le bloc affiche « Aucune alerte enregistrée » en gris, jamais un message rassurant du type « Patient sans risque » : l'absence d'information n'est pas une information.

## Le groupe sanguin (bloc 3)

Affichage :

```
Groupe sanguin   O Rh+ (positif)
Validé · CNTS, antenne de démonstration · 14 févr. 2024
⚠ Groupage de contrôle obligatoire avant transfusion.
```

Règles :

- La mention « Groupage de contrôle obligatoire avant transfusion » est toujours affichée, quel que soit le statut, dans un encadré orange foncé, et ne peut pas être masquée.
- Un groupe n'est marqué « Validé » que s'il vient d'un laboratoire ou du CNTS, avec un biologiste identifié et une date.
- Un groupe déclaré par le patient s'affiche « Déclaratif, non vérifié » en texte plus discret, sans gros caractères, pour qu'il ne soit pas lu comme un résultat.
- En cas de discordance entre deux groupes enregistrés, le bloc affiche « Groupe discordant, ne pas utiliser » à la place du groupe.
- En urgence vitale sans groupe validé, la fiche n'invente rien : les protocoles habituels s'appliquent (par exemple le sang O négatif selon les règles de l'établissement, hypothèse H4 du contexte).

## Règles d'affichage communes

Statut de la donnée. Chaque ligne clinique porte une étiquette texte, pas seulement une couleur :
- « Validé » (étiquette verte) : saisi ou confirmé par un professionnel identifié, ou issu d'un laboratoire ou du CNTS ;
- « Déclaratif » (étiquette orange claire, texte foncé) : indiqué par le patient ou un proche, non vérifié.

Source et date. Sous chaque ligne : la source (nom du professionnel ou de la structure) et la date au format jour mois année (« 12 mars 2025 »). Pas de date relative seule (« il y a 3 mois ») : elle n'est utile qu'en complément.

Ancienneté. Au-delà d'un seuil à définir par bloc (par exemple pour un traitement non renouvelé), la ligne porte « Ancien, à confirmer ». Hypothèse : les seuils sont fixés par le comité médical.

Lisibilité terrain. Texte courant de 17 px minimum, valeurs clés (allergène, groupe, nom du médicament) en 20 px gras, contraste d'au moins 4,5:1 et de 7:1 visé pour les alertes. Pas de texte gris clair. Pas de tableau à plusieurs colonnes sur mobile : une information par ligne.

Valeurs absentes. « Non renseigné » plutôt qu'un bloc vide ou masqué, pour que l'intervenant sache que la question n'a pas de réponse dans le dossier. Exception : le bloc grossesse est masqué pour les hommes et pour les âges où il n'a pas de sens.

Confidentialité. La fiche d'urgence est en lecture seule. Elle n'affiche que ce qui sert aux premiers soins. Les données sensibles (santé mentale, VIH, interruption de grossesse) n'y figurent que si elles changent la conduite à tenir et selon un choix à arbitrer avec le comité médical, l'ARTCI et les associations de patients.

Hors réseau. Si la fiche provient d'un cache ou d'un support de repli (QR code, à l'étude), elle affiche en haut la date de la copie : « Copie du 2 nov. 2026, peut être incomplète ».

## Ce qui ne figure pas sur la fiche d'urgence

Comptes rendus complets, résultats d'analyses détaillés, documents, historique des consultations, données de facturation et tickets. Ils sont dans le dossier complet, ouvert dans le cadre d'une prise en charge par un établissement.

## Sources

- Taille des cibles tactiles et contrastes, WCAG 2.2 : https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum et https://www.w3.org/WAI/WCAG22/Understanding/target-size-enhanced
- Règles transfusionnelles : reprises de l'hypothèse H4 de `.projet/contexte.md`, à faire valider par le CNTS (à vérifier).
