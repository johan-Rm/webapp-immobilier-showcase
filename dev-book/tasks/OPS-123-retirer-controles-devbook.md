# OPS-123 — Retirer les contrôles du journal dev-book

- Demande : DEM-032
- Type : consolidation
- Couche : devops
- Session de création : `23326a0d-23f3-475d-8674-13605d097eeb`
- Branche : `demands/DEM-032-legacy-conventions`
- Worktree : `.`
- État : prête à implémenter ; vérification humaine en attente.
- Chemins autorisés : `codebase-integrity/`, `infra/`, `.github/`, `Makefile`, `TEST.md`, `docs/`, fichiers de suivi DEM-032 concernés.
- Dépendances : OPS-122 pour la nouvelle structure des conventions ; vérification humaine des commits en fin de demande.

## Résultat et critères

Supprimer les contrôles automatiques de présence et de contenu du dossier `dev-book/`, y compris les contrôles des cartes, demandes, contributions, commits et liens. Inventorier et adapter leurs appels, tests, registre, documentation et commandes ; conserver les autres vérifications et les fonctions de suivi et livraison utiles, sans imposer de contrôle du journal. Ne pas modifier ni effacer les traces historiques pour satisfaire un contrôle.

Transférer les explications actuelles de la rubrique « Conventions techniques » du dev-book dans une nouvelle page de documentation classique, indexée. Dans la convention du dev-book, conserver une seule règle formelle interdisant de tester ce dossier. Respecter la nouvelle structure README de OPS-122. Adapter les références sans tester le contenu ou la présence du journal.

Examiner la vérification de contribution et des commits chargée depuis la base : démontrer une méthode de vérification finale fidèle à la décision humaine et à la livraison unique, sans présenter un résultat inconnu comme réussi. Prévoir des tests ciblés sur les autres fonctions conservées sans tester le journal ni des cartes fictives. Mettre à jour `TEST.md` si les commandes changent ; les tests lourds restent à la charge de l'humain.

## Réalisation et preuves

Les contrôles de contenu et de présence du journal ont été retirés des vérificateurs documentaires, des commandes de contribution et des contrôles de publication. Les informations d'utilisation du journal ont été déplacées dans la documentation classique. Le workflow de PR vérifie les messages avec la règle de base sans lire le journal. La vérification des contributions est confiée à l'agent et à l'humain ; les trois skills globaux concernés ont été adaptés et leur structure validée.

Vérifications : 122 tests Python des vérificateurs et 14 tests de publication réussis ; `make conventions-tests-docs` réussit ses trois étapes. La commande de publication vérifie désormais uniquement l'identifiant, les commits et un ancêtre commun : elle n'atteste plus les collisions ou rattachements du journal. Les tests de suivi qui inspectaient ce journal ont été retirés et le suivi reste à examiner humainement. Aucun résultat CI/CD ni verdict humain n'est établi.

## Verdict humain

Aucun verdict humain.

## Commits

Aucun commit de tâche.
