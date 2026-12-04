# DEM-036 — Séparer les tests longs et examiner les doubles exécutions

- Type : consolidation.
- État : consolidation validée par l’humain ; livraison non engagée.
- Session de création : `01a24054-c1b4-73e3-8bdf-0df31de23bd1`.
- Session d’analyse déléguée : `01a2422b-dcf6-7393-9b77-2c672c29fc20`.
- Base du worktree : `79fbb75093e920446979bd0e93ddea0a836e5b50` ; branche `demands/DEM-036-tests-longs`.
- Identifiant réservé après examen local des références Git, brouillons, demandes et worktrees : maximum observé DEM-035, sans fetch.

## Constat

Dans le relevé transmis, quatre exécutions dépassent 60 s : intégration (160,5 s), couverture (89,2 s), Lighthouse desktop (92,4 s) et Lighthouse mobile (83,9 s). Elles figurent encore dans le bloc principal de [TEST.md](../../TEST.md), observé sur `develop` à `79fbb750`. L’ancienne cible `conventions-tests-devbook` n’y figure plus et est hors périmètre.

L’intégration et la couverture semblent rejouer les mêmes 258 cas. Ce décompte ne prouve ni l’identité des cas ou des options, ni un gain de temps potentiel.

## Décisions et critères

- Les commandes dépassant **strictement 60 s** sont regroupées dans un bloc distinct **Tests longs**, en fin de [TEST.md](../../TEST.md), sans répétition dans le bloc principal. Ce bloc reste nécessaire à la validation complète.
- Si une double exécution est confirmée, proposer une optimisation qui préserve les vérifications, les rapports et l’usage autonome des commandes. Ne retenir aucune solution d’implémentation à ce stade.

## Questions pour l’analyse

- Quels cas, options, environnements et rapports recouvrent réellement l’intégration et la couverture ? Comparer les preuves d’exécution, pas seulement les totaux.
- Comment mesurer les durées des commandes dans des conditions comparables et expliquer l’écart observé entre l’intégration et la couverture ?
- Si le recouvrement est confirmé, quel passage peut être mutualisé dans le parcours complet, avec quel gain mesuré et sans perte de garanties ?

## Limites de l’interview

Aucun test relancé. Ni procédure de test, ni convention, ni contrôle modifié. Aucune carte ni branche créée.

## Analyse — base develop 79fbb750

- **Double exécution établie au niveau du plan** : les cibles Make appellent le même lanceur avec les familles distinctes. [run.ts](../../webapp/scripts/quality/run.ts#L123) construit la sélection Vitest Node et prépare Nuxt. [coverage.ts](../../webapp/scripts/quality/coverage.ts#L95) réutilise le plan pour les familles unité et intégration, relance les commandes Node, ajoute la couverture V8 au lancement Vitest et fixe les racines Git. Elle ne relance pas les tests unitaires Bun ni les composants Nuxt ou les tests navigateur.
- **Preuve historique locale** : les journaux ignorés sous `webapp/.tmp/quality/console/` des exécutions `internal-tests-integration-53z5l5t7` et `internal-tests-coverage-n2qm4n_p` montrent 24 fichiers et 257 tests d’intégration réussis dans chaque passage ; les 24 noms de fichiers du premier apparaissent dans le second, où 14 fichiers unitaires supplémentaires figurent. Cela corrobore la double exécution, mais pas les 258 cas du relevé transmis ni l’identité historique de chaque cas. L’écart 160,5 s / 89,2 s n’est pas expliqué et aucun gain n’a été mesuré.
- **Points d’entrée et limites** : [TEST.md](../../TEST.md) contient les quatre exécutions longues dans le bloc principal. [Le workflow interne](../../.github/workflows/internal-tests.yml) déclenche aussi unité, intégration et couverture séparément pour trois cibles : ce doublon potentiel CI est repéré, mais sa correction n’est pas incluse dans l’option recommandée. Les rapports de couverture et les bilans console ont des rôles différents ; l’exécution bloquante et les chiffres informatifs doivent rester distincts.
- **Contrôle existant** : [check_docs.py](../../codebase-integrity/domaines/fiabilite-verifications/scripts/check_docs.py#L198) valide les cibles Make, le démarrage des fixtures et l’origine des audits runtime ; il ne valide ni durée ni position. Recommandation : contrôle documentaire déterministe ponctuel sur la liste observée (chacune des quatre exécutions exactement une fois en dernière section ; une commande à 60 s n’est pas classée longue), sans seuil temporel bloquant en CI. Ne pas modifier le contrôleur pour faire passer la documentation.

### Options examinées

- **Recommandée : mutualiser dans le parcours manuel uniquement.** Prototyper un point d’entrée combiné qui exécute une fois les suites Node sous V8 et conserve séparément les unitaires Bun, les statuts et rapports attendus. Conserver les commandes autonomes et le workflow CI. Coût : adaptation DevOps du lanceur/rapporteur, preuve de parité par famille et mesure sur base/cible/fixtures identiques ; aucun gain présumé.
- **Alternative : laisser les commandes inchangées.** Réorganiser uniquement le guide et documenter la double exécution. Risque technique faible, mais aucun gain sur la suite complète ; l’optimisation serait une proposition distincte.

### Découpage proposé, non matérialisé avant arbitrage

1. **DevOps — optimiser le parcours manuel** si l’option est retenue : mêmes cas Node, conservation du passage Bun et des statuts/rapports, commandes autonomes intactes, comparaison chronométrée. Sinon, conserver seulement la proposition documentée.
2. **DevOps — séparer les tests longs dans le guide** : bloc final requis après le parcours principal, fixtures actives jusqu’à son terme, sans doublons de commandes. Si un point d’entrée combiné est retenu, dépendre de la première carte et documenter la commande réellement validée.

Tests lourds non relancés : la référence AIDE visée par le skill est absente dans cet environnement et les preuves utilisées sont statiques ou historiques. Aucune modification du code, des contrôles ou de la CI.

## Arbitrage humain

L’humain confirme le découpage recommandé en deux cartes DevOps : mutualiser le parcours manuel en conservant la CI et les garanties existantes, puis organiser le guide. La seconde carte dépend de la première. La vérification documentaire reste statique et aucun seuil temporel bloquant n’est ajouté en CI.

## Matrice des cartes

| Carte | Couche | Résultat | Dépendance de réalisation |
| --- | --- | --- | --- |
| [OPS-134](../tasks/OPS-134-mutualiser-tests-manuels.md) | devops | Mutualiser le parcours manuel et prouver la parité | Aucune |
| [OPS-135](../tasks/OPS-135-separer-tests-longs.md) | devops | Isoler les tests longs dans le guide | OPS-134 : `9d58b8f877495095d39f283ff274a0e31e349bed` |

Les workflows CI restent inchangés. OPS-134 et OPS-135 ont reçu des validations explicites avant commit. Le gain et la parité exhaustive avec le parcours ancien restent à distinguer du succès de la recette du parcours corrigé.

## Arbitrage révisé — OPS-135

L’humain remplace la décision de bloc séparé : les tests longs sont les dernières commandes du même bloc Terminal 2, sans section ni explication supplémentaire. Il approuve la correction et demande l’amendement du commit local OPS-135. Cette correction remplace la décision initiale de bloc séparé ; la recette ci-dessous porte sur le guide corrigé.


## Vérification et verdict global

L’humain valide explicitement DEM-036 (« validé ») après la recette du parcours corrigé sur le HEAD `9cf150c401e2450995aec0b964f2360f042a2ef9`. Le verdict couvre OPS-134 (`9d58b8f877495095d39f283ff274a0e31e349bed`) et OPS-135 (`9cf150c401e2450995aec0b964f2360f042a2ef9`).

- Préparation de l’environnement signalée réussie. Le relevé humain fournit 27 bilans réussis, tous de code 0 ; lint : 19,5 s.
- La commande mutualisée réussit en 74,1 s : 146 tests Vitest unitaires, 7 tests Bun et 259 tests Vitest d’intégration réussis. Les deux profils Lighthouse réussissent en 78,0 s (desktop) et 74,8 s (mobile).
- Ces trois commandes dépassent 60 s sur ce relevé et terminent le bloc Terminal 2, sans section séparée. Le gain avant/après et la parité exhaustive des cas avec l’ancien parcours ne sont pas établis par cette recette.
- Empreinte SHA-256 du relevé transmis : `826932f7ad0d1163120a60f7b9f754839b4c01b8d351a87a473c9a3091895c8e`.

```verdict-json
{
  "decision": "validé",
  "portee": "DEM-036 : OPS-134 (9d58b8f877495095d39f283ff274a0e31e349bed) et OPS-135 (9cf150c401e2450995aec0b964f2360f042a2ef9), recette manuelle Showcase Immobilier ; gain comparatif et parité exhaustive avec le parcours antérieur non établis.",
  "contenu": {
    "type": "git",
    "valeur": "9cf150c401e2450995aec0b964f2360f042a2ef9"
  }
}
```
