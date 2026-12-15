# DEM-045 — Afficher le verdict SonarQube en local et dans GitHub Actions

- Type : consolidation.
- État : validée par l’humain ; livraison en attente.
- Session de création : `01a27866-ab0d-7d00-8a4f-3c0a3e563d35` (session hôte : `938d2093-cf2d-4695-b947-d69bbdc1660b`).
- Source : entretien du 15 décembre 2026 à partir de l’analyse de `develop` sur Showcase Immobilier.

- Session intervenante : `01a27869-df93-7e03-a1bd-5b9544d64e90` (agent de consolidation).
- Branche : `demands/DEM-045-verdict-sonarqube`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-045-verdict-sonarqube`

## Constat

La [commande locale](../../docs/3.application/sonarqube-cloud.md) et le [workflow existant](../../.github/workflows/sonarqube.yml) signalent la soumission du rapport sans restituer le verdict distant. Pour la tâche `AaJ2IDw-uUgN3DGFU0Ax`, une interrogation séparée a confirmé le traitement réussi et le Quality Gate OK malgré des avertissements du scanner. Cette demande complète [DEM-017](./DEM-017-cadrer-analyse-sonarqube.md) sans remettre en cause le caractère informatif du résultat.

## Proposition confirmée et critères observables

- Après soumission, attendre pendant une durée limitée le traitement de la tâche correspondante. Restituer le résultat dans le terminal de `make third-party-tests-sonar` et dans le résumé GitHub Actions du workflow existant.
- Distinguer la soumission, le traitement distant et le verdict du Quality Gate. Afficher les notes de fiabilité, sécurité et maintenabilité du nouveau code, le pourcentage de points sensibles de sécurité examinés, les avertissements et le lien vers le tableau de bord.
- Signaler explicitement une analyse non réalisée, un traitement en échec, un délai dépassé ou une donnée indisponible. Ne jamais présenter un résultat inconnu comme une réussite ni reprendre celui d’une autre analyse.
- Garder le Quality Gate informatif et non bloquant. Préserver le confinement, la confidentialité des secrets et journaux privés, les déclencheurs et les restrictions existantes pour les PR externes et Dependabot.

## Exclusions et questions initiales

Aucun changement des protections GitHub, des seuils SonarQube ou des règles de fusion. Préciser le délai et la fréquence de consultation, les permissions de lecture nécessaires, la disponibilité des indicateurs par contexte et la sélection des avertissements publiables sans divulgation.

## Analyse de consolidation — options examinées

Base locale : `develop` à `f0148b1d9f90cfb0814d73230061973f547bdd3b`. Branche `demands/DEM-045-verdict-sonarqube`, worktree voisin `showcase-immobilier.worktrees/DEM-045-verdict-sonarqube`. Cadrage initial conservé ; les décisions ci-dessous priment sur les alternatives examinées.

### Résultat de la recherche dans les fichiers suivis

Recherche par noms Sonar, commande Make et Quality Gate, hors traces historiques du dev-book et copies des worktrees. Lecture ciblée des points d’entrée, de la restitution et des contrôles associés, non un audit du service distant.

| Zone | Constat et écart | Correction proposée |
| --- | --- | --- |
| Local et CI | [Make](../../infra/make/Makefile.dev) et [lanceur local](../../webapp/scripts/quality/manual_sonar_cloud.sh) convergent vers [le même script](../../webapp/scripts/quality/sonar_run.py). Celui-ci valide le ceTaskId, ferme le relais après le scan puis annonce seulement la soumission. Son code de sortie dépend du préfixe du message. | Centraliser la lecture distante et séparer les états de leur rendu. Conserver le précontrôle sans requête et le comportement de sortie local en cas d’échec avant soumission. |
| GitHub Actions | [Workflow](../../.github/workflows/sonarqube.yml) informatif sur pushes develop/master et PR de confiance. Les cas sans analyse sont signalés dans les logs mais aucun résumé ne publie le verdict. | Produire un résumé Markdown sûr pour chaque issue, y compris les exclusions, sans publier le journal ni attribuer une analyse de branche à une PR. |
| Confinement | La [politique réseau](../../webapp/scripts/quality/sonar_egress_policy.py) et le relais encadrent le scanner ; la sélection et les métadonnées Git filtrées précèdent la restitution. | Ne pas élargir les destinations du scanner. Limiter la consultation authentifiée à SonarCloud UE, sans URL fournie par le rapport ni redirection externe. Ne pas modifier le périmètre, les secrets ou les permissions. |
| Références | [Guide Sonar](../../docs/3.application/sonarqube-cloud.md) à actualiser ; [description du catalogue](../../codebase-integrity/commun/check_presentation.py) limitée à la soumission. Le catalogue distingue déjà prévisualisation et analyse. | Aligner le guide, le catalogue et les commandes manuelles concernées ; garder la prévisualisation entièrement locale. |
| Contrôles | [Tests du lanceur](../../codebase-integrity/domaines/fiabilite-verifications/tests/test_sonar_run.py) : configuration, scanner simulé, rapport absent ou invalide, PR et masquage. Contrôles voisins : sélection, relais, politique, Git filtré, catalogue, enregistrement du workflow dans le plan CI. Aucun verdict distant corrélé ni résumé vérifié dans ces occurrences. | Ajouter des tests hors réseau du contrat commun et de la restitution GitHub ; ne pas créer un second scanner ni ajouter d’appel distant aux tests. |

Les index documentaires, exemples de configuration, déclarations du catalogue, outils de prévisualisation et traces historiques ne constituent pas d’autres producteurs du verdict. La CI locale générale exclut le service distant dans le script non suivi du checkout principal ; ne pas importer ce travail. Non vérifiés : droits effectifs du jeton GitHub, réglages du projet, métriques disponibles selon branche ou PR, rendu GitHub réel. Le contrôle manuel initial sur develop ne prouve pas ces cas.

### Options et critères examinés

1. **Lecture commune recommandée** : interroger la tâche par son identifiant, puis le Quality Gate par l’identifiant d’analyse renvoyé après succès et vérification du projet. Attente totale proposée de 120 s, requêtes comprises, avec 5 s entre consultations. Coût : délai borné sur le terminal et le runner, appels API supplémentaires. Variante courte de 30 s : moins d’attente mais davantage de verdicts indisponibles. Une intégration GitHub seule ne couvre pas le terminal ; deux lecteurs parallèles multiplient les risques de divergence.
2. **Restitution prudente recommandée** : afficher les conditions effectivement reçues pour cette analyse, sans repli sur la dernière branche. Indiquer chaque valeur manquante ou non applicable. Résumer les avertissements par catégories prédéfinies et décompte des autres, sans texte brut, URL signée, secret ni chemin privé. Une simple mention générique coûte moins mais explique moins les limites du scan.
3. **Contrôles déterministes bloquants pour les régressions de l’outil**, distincts du verdict Sonar toujours informatif : simuler attente puis succès, Gate refusé, échec ou annulation du traitement, délai, refus d’accès, réponse invalide, projet discordant, métriques absentes, avertissement sensible, exception PR et prévisualisation. Vérifier la corrélation de deux tâches concurrentes, l’absence d’appel sans soumission valide et la cohérence terminal/résumé. Variante manuelle seule moins coûteuse mais non reproductible et insuffisante pour les erreurs rares.

Vérifications futures : depuis la racine dédiée, lancer `python3 -m unittest discover -s codebase-integrity/domaines/fiabilite-verifications/tests -p 'test_sonar*.py'` et `python3 -m unittest codebase-integrity/domaines/fiabilite-verifications/tests/test_check_catalog.py`. Vérification humaine séparée : comparer une soumission locale et une exécution GitHub autorisée chacune à sa propre tâche ; examiner le résumé sans secrets. Aucune exécution à cette étape.

## Décisions confirmées à l’analyse

L’humain confirme une lecture commune corrélée à l’analyse soumise, avec une attente maximale de 120 secondes, à intervalles de 5 secondes. Restituer les avertissements par catégories. Seuls les tests hors réseau révélant une régression de l’outil sont bloquants dans ce dispositif. Le verdict Sonar reste informatif, y compris si le service ne permet pas de le lire. Les exclusions et protections du cadrage sont maintenues.

## Critères et cartes

| Carte | Couche | Couverture et preuve attendue | Dépendance de réalisation |
| --- | --- | --- | --- |
| [OPS-157](../tasks/OPS-157-suivre-analyse-sonarqube.md) | devops | Corrélation et délai par simulations déterministes. | Aucune. |
| [OPS-158](../tasks/OPS-158-restituer-verdict-sonarqube.md) | devops | Parité des rendus, confidentialité et exceptions. | OPS-157 : contrat du résultat distant. |
| [OPS-159](../tasks/OPS-159-documenter-verdict-sonarqube.md) | devops | Guide, catalogue et recette à quatre familles ; analyse SonarQube active. | OPS-158 : restitution stabilisée. |

Les cartes se réalisent dans l’ordre indiqué. La comparaison humaine avec SonarCloud et GitHub est une vérification d’ensemble, pas une dépendance de réalisation. Les modules et tests nouveaux sont des chemins candidats ; ajuster la déclaration aux fichiers effectivement modifiés avant livraison.

## Ajustement confirmé après vérification — OPS-159

Conserver quatre familles dans la recette, avec deux sous-groupes pour les outils tiers : locaux et distants. L’analyse SonarQube fait partie du bloc exécuté ; son verdict reste informatif. L’aperçu ne remplace pas l’analyse. Une cinquième famille pour les services distants dupliquerait le classement Make et nécessiterait de modifier le catalogue sans changer le contrôle.

Écart limité à [la recette](../../TEST.md) : le catalogue classe déjà la gestion des demandes et la couverture parmi les tests internes. Aligner les commandes et les renvois du terminal 2 sur les préfixes existants. Les tests du catalogue distinguent aperçu et analyse mais ne contrôlent pas le bloc Markdown : vérifier sa syntaxe, les familles, les commandes actives et les doublons hors réseau. Aucun changement de CI, de seuil ou de règle d’accès. Les commits OPS-157 et OPS-158 restent applicables.

## Déclaration de contribution

```contribution-json
{
  "version": 1,
  "corrections": [
    {
      "chemins": [
        "webapp/scripts/quality/sonar_run.py",
        "webapp/scripts/quality/sonar_result.py",
        "codebase-integrity/domaines/fiabilite-verifications/tests/test_sonar_run.py",
        "codebase-integrity/domaines/fiabilite-verifications/tests/test_sonar_result.py"
      ],
      "convention": "docs/10.conventions-techniques/infra/README.md#exécution-des-contrôles-du-projet",
      "controles": [
        "codebase-integrity/domaines/fiabilite-verifications/tests/test_sonar_run.py",
        "codebase-integrity/domaines/fiabilite-verifications/tests/test_sonar_result.py"
      ]
    },
    {
      "chemins": [
        "webapp/scripts/quality/sonar_run.py",
        "webapp/scripts/quality/sonar_summary.py",
        ".github/workflows/sonarqube.yml",
        "codebase-integrity/domaines/fiabilite-verifications/tests/test_sonar_run.py",
        "codebase-integrity/domaines/fiabilite-verifications/tests/test_sonar_summary.py"
      ],
      "convention": "docs/10.conventions-techniques/infra/README.md#exécution-des-contrôles-du-projet",
      "controles": [
        "codebase-integrity/domaines/fiabilite-verifications/tests/test_sonar_run.py",
        "codebase-integrity/domaines/fiabilite-verifications/tests/test_sonar_summary.py"
      ]
    },
    {
      "chemins": [
        "codebase-integrity/commun/check_presentation.py",
        "codebase-integrity/domaines/fiabilite-verifications/tests/test_check_catalog.py"
      ],
      "convention": "docs/10.conventions-techniques/infra/README.md#exécution-des-contrôles-du-projet",
      "controles": [
        "codebase-integrity/domaines/fiabilite-verifications/tests/test_check_catalog.py"
      ]
    }
  ],
  "accompagnements": [
    {
      "chemins": [
        "docs/3.application/sonarqube-cloud.md",
        "TEST.md"
      ],
      "motif": "Aligner le guide et, si nécessaire, la recette manuelle sur les sorties et les vérifications."
    }
  ]
}
```

## Vérification et livraison

OPS-157 : 33 tests hors réseau réussis, dont 5 relancés avec Bubblewrap. Commit `b5213bc1` vérifié par le contrôleur de commits. OPS-158 : 37 tests hors réseau réussis, validation humaine explicite le 15 décembre 2026. Commit OPS-158 `085f821a` vérifié. OPS-159 : 5 tests du catalogue réussis, sortie Make vérifiée, validation humaine explicite le 15 décembre 2026. OPS-157 validée par l’humain le 15 décembre 2026. Aucune PR ni livraison.

### Verdict global du 15 décembre 2026

« validé, c'est good » pour OPS-157 (`b5213bc1`), OPS-158 (`085f821a`) et OPS-159 (`f98c0576`, correctif `b035767c`). Les 42 tests ciblés ont réussi. L’analyse réelle `AaJ53CBTqzp3cTJju-HT` a été traitée avec succès ; l’organisation refuse la lecture du Quality Gate sur cette branche (HTTP 403). L’indisponibilité est signalée sans bloquer la commande. Les contrôles GitHub restent à vérifier.

### Correspondance après rebase autorisé sur `d95f5ecc`

- OPS-157 : `b5213bc1` → `bf32309c`.
- OPS-158 : `085f821a` → `bfece711`.
- OPS-159 : `f98c0576` → `33f71346` ; `b035767c` → `893487f0`.
- Verdict : `9543ced3` → `2d487488`.

La résolution dans [TEST.md](../../TEST.md) conserve les précisions sur la sortie détaillée et sur l’aperçu SonarQube. La comparaison des séries confirme que les autres changements sont identiques.
