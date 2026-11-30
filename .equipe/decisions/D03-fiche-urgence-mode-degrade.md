# D03 : fiche d'urgence précalculée et QR signé pour le mode dégradé

Auteur : Zana. Date : 30 novembre 2026. Statut : proposée, volet USSD et SMS à évaluer.

## Contexte

Le secouriste a besoin en quelques secondes des alertes vitales (allergies graves, anticoagulants, drépanocytose, diabète, insuffisance rénale, groupe sanguin et sa source). Calculer cette synthèse à chaque demande à partir de toutes les ressources FHIR serait lent et ferait dépendre l'urgence du dossier partagé. Sur le terrain, le réseau est irrégulier et les téléphones sont modestes.

## Décision

Un service urgence séparé tient une projection précalculée de la fiche (quelques kilooctets par patient), recalculée à chaque événement clinique reçu par le bus. Hors réseau, le patient peut porter un QR code contenant la fiche minimale, signé par la plateforme et chiffré avec une clé hebdomadaire détenue par les seules applications de secouristes authentifiées. Un repli par USSD ou SMS, limité aux alertes vitales, est étudié avec Caporal, l'ARTCI et les opérateurs avant toute décision.

## Alternatives écartées

- Calcul à la demande depuis le serveur FHIR : temps de réponse et dépendance trop forts.
- Copie de toutes les fiches sur chaque téléphone : volume et risque de fuite inacceptables.
- QR non chiffré : lisible par n'importe qui.

## Conséquences

Deux vues des mêmes données à garder cohérentes (la source reste le dossier partagé, alimenté par le DPI). Gestion de clés et révocation des appareils à concevoir. Le QR peut être ancien, d'où l'affichage obligatoire de sa date. La décision sur l'USSD et le SMS change selon l'avis de sécurité et la faisabilité avec les opérateurs.
