# Partie 8. Revue indépendante par le plugin ECC

## Objet de cette revue

Une fois le dossier rédigé, le porteur a demandé une seconde lecture, faite avec le plugin ECC (Everything Claude Code, version 2.2.3). Ce plugin rassemble des méthodes de travail spécialisées : une commande de rédaction d'exigences produit (« /plan-prd »), et des agents de revue (architecture, sécurité clinique, sécurité informatique, planification). Chacun a relu le dossier avec sa propre grille, sans avoir participé à sa rédaction. Leur rôle est de trouver ce que l'équipe a manqué.

Cinq documents en sont issus. Ils sont reproduits ci-après, tels que les agents les ont écrits, avec leurs verdicts :

| Document | Méthode ECC | Verdict ou résultat principal |
|---|---|---|
| Exigences produit (PRD) | commande /plan-prd | Problème encore à l'état d'hypothèse faute de données nationales ; produit minimum recentré sur la fiche d'urgence ; 11 questions ouvertes |
| Revue d'architecture et décisions | agent architect, compétence architecture-decision-records | Accord sur l'essentiel ; 4 désaccords motivés et 6 décisions d'architecture proposées |
| Revue de sécurité clinique | agent healthcare-reviewer, compétences santé | « BLOCK » avant développement : 25 constats, dont 7 de sécurité des patients |
| Revue de sécurité informatique | agent security-reviewer | Conception solide mais à reprendre : 23 constats, dont 4 critiques ; 35 exigences vérifiables |
| Plan de réalisation du produit minimum | agent planner | 31 étapes en pistes parallèles, dans l'enveloppe de temps du planning |

## Ce que la revue confirme

Les agents ECC valident les choix de fond du dossier : se raccorder au dossier patient informatisé de la DISD plutôt que le concurrencer, le numéro CMU comme clé principale et le NNI comme clé secondaire, l'absence de fusion automatique d'identités, la fiche d'urgence précalculée, les standards HL7 FHIR, l'hébergement sur deux sites en Côte d'Ivoire avec une copie hors ligne éloignée, la procédure de bris de glace, le masquage par défaut des données très sensibles et le journal d'accès chaîné.

## Ce qu'il faut corriger en phase 1

Les constats les plus graves ne remettent pas le projet en cause. Ils portent sur des points de conception qu'il est peu coûteux de corriger maintenant et coûteux de corriger après le développement. La phase 1 (cadrage et conception détaillée) les intègre avant le feu vert de réalisation :

1. Le code QR hors ligne ne doit pas reposer sur une clé hebdomadaire partagée par tous les téléphones : signature asymétrique, clé identifiée et révocable, contenu limité aux alertes vitales.
2. La fiche d'urgence ne doit jamais afficher « aucune alerte » quand son calcul a échoué ; une erreur doit se voir.
3. Les mises à jour de la fiche doivent être signées et contrôlées, et une allergie ne peut être retirée qu'avec une double validation médicale, y compris quand la correction vient d'un système partenaire.
4. Les consignes validées par un médecin sont séparées des faits recalculés automatiquement, pour qu'un recalcul ne les écrase pas.
5. Le chemin d'urgence ne doit pas dépendre de la disponibilité du service d'audit : la trace d'accès est écrite localement, puis relayée.
6. Le contrôle des interactions médicamenteuses passe de souhait à exigence, avec une base de référence choisie, trois niveaux de gravité et des alertes critiques non masquables. Les traitements masqués (antirétroviraux par exemple) restent pris en compte dans ce contrôle.
7. Aucun identifiant de patient ne doit figurer dans une adresse web ni dans les journaux techniques.
8. Le repli par SMS ou USSD n'est pas retenu tant qu'il transporte des données de santé ou un code personnel en clair.
9. Une consultation enregistrée n'est plus modifiable : toute correction passe par un ajout daté et signé.
10. Le profil technique du pilote est allégé (moins de composants à exploiter), la cible nationale restant inchangée.

Le plan ECC propose aussi de construire en parallèle l'application mobile, le code QR et la fiche d'urgence dès les premiers sprints, et de ne pas faire dépendre le lancement du pilote de la connexion au NNI. Ces propositions seront arbitrées par le comité de pilotage en phase 1.

## Limites de cette revue

Les agents ECC ont relu des documents de conception : aucun logiciel n'existe encore, aucun test n'a été exécuté. Les références OWASP ont été citées de mémoire, le site n'étant pas joignable depuis l'environnement de travail. Ces revues ne remplacent ni l'avis d'un comité médical, ni un audit de sécurité indépendant, ni l'avis d'un juriste ivoirien, qui restent prévus dans le planning.
