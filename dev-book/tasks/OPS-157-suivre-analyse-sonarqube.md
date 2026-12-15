# OPS-157 — Suivre la tâche et lire le verdict de son analyse

- Demande : [DEM-045](../demand/DEM-045-verdict-sonarqube.md)
- Type : consolidation
- Session de création : `01a27869-df93-7e03-a1bd-5b9544d64e90`
- Couche : devops
- Branche : `demands/DEM-045-verdict-sonarqube`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-045-verdict-sonarqube`
- Session de réalisation : `01a27866-ab0d-7d00-8a4f-3c0a3e563d35`
- État : validée
- Dépendances : Aucune. Aucun SHA de réalisation à ce stade.

## Chemins autorisés

- `webapp/scripts/quality/sonar_run.py`
- `webapp/scripts/quality/sonar_result.py`
- `codebase-integrity/domaines/fiabilite-verifications/tests/test_sonar_run.py`
- `codebase-integrity/domaines/fiabilite-verifications/tests/test_sonar_result.py`

## Résultat et critères

Sur rapport valide, corréler tâche, projet et analyse puis lire les conditions du Gate par identifiant d’analyse, jamais par dernière branche. Attendre au plus 120 s, requêtes comprises, à intervalles de 5 s. Distinguer échec, annulation, absence de droits, réponse invalide, expiration et résultat partiel. Conserver le confinement et ne jamais envoyer le jeton vers une URL du rapport ou une autre origine. Ne pas lancer de lecture si la soumission est absente, invalide ou refusée.

Exclusions : pas de changement des seuils, des protections GitHub, des règles de fusion ni du périmètre analysé. Ne pas modifier les autres contrôles.

## Réalisation et preuves

Le lanceur refuse les rapports ambigus ou trop longs. Le lecteur HTTPS interroge uniquement sonarcloud.io, sans redirection, vérifie tâche REPORT et projet puis lit le Gate par analysisId. Budget global Linux de 120 s, pauses de 5 s maximum. Le résultat distingue les erreurs du traitement, du Gate et les mesures absentes. Le verdict ne change pas le code de sortie. Rendu complet réservé à OPS-158.

Vérification hors réseau : `python3 -m unittest discover -s codebase-integrity/domaines/fiabilite-verifications/tests -p 'test_sonar*.py'`. Les régressions de l’outil sont bloquantes, pas le verdict distant.

28 réussites et 5 scénarios Bubblewrap ignorés dans le bac à sable, puis ces 5 réussis hors bac à sable avec faux scanner (même découverte, filtre `-p test_sonar_run.py -k confined_fake -k no_report -k symlink_report -k uses_filtered -k failed_scanner`). 33 réussites au total. Diff suivi : `git diff --check` sans erreur.

API et horloge simulées : deux identifiants sur le même projet, attente, refus, données partielles, erreurs, délais et redirection. Aucun appel réel : latence, droits et données disponibles en CI restent à vérifier par l’humain. TEST.md consulté : pas de commande Sonar à corriger ici.

Consigner les changements, résultats et limites dans cette carte. Vérifier les commandes de [TEST.md](../../TEST.md) pour tout test modifié ; synchronisation du [guide Sonar](../../docs/3.application/sonarqube-cloud.md) et de la recette portée par OPS-159.

## Verdict humain

Validation humaine explicite : « validé » (15 décembre 2026).

## Commits

Commit local autorisé ; référence dans la demande.

Validation globale du 15 décembre 2026 : « validé, c'est good » pour `b5213bc1`. Voir le [bilan de vérification](../demand/DEM-045-verdict-sonarqube.md#vérification-et-livraison).
