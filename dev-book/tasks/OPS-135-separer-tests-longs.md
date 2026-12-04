# OPS-135 — Séparer les tests longs dans le guide

- Demande : [DEM-036](../demand/DEM-036-tests-longs.md)
- Session de création : `01a24054-c1b4-73e3-8bdf-0df31de23bd1`
- Couche : devops
- Branche : `demands/DEM-036-tests-longs`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-036-tests-longs`
- État : validée dans la recette globale après correction du guide.
- Chemins autorisés : `TEST.md`, `dev-book/demand/DEM-036-tests-longs.md`, `dev-book/tasks/OPS-135-separer-tests-longs.md`.
- Dépendances : [OPS-134](./OPS-134-mutualiser-tests-manuels.md) : `9d58b8f877495095d39f283ff274a0e31e349bed`.

## Résultat et critères

Réorganiser [TEST.md](../../TEST.md) : un bloc **Tests longs**, dernière section du fichier, regroupe les commandes qui dépassent strictement 60 s. Une commande à 60 s n’est pas classée longue. Les deux profils Lighthouse restent distincts.

- Partir du relevé confirmé : intégration, couverture, Lighthouse desktop et Lighthouse mobile. Documenter le point d’entrée mutualisé vérifié par OPS-134 à la place des passages redondants ; retenir les mesures comparables du nouveau parcours pour classer les commandes.
- Chaque invocation nécessaire est présente une seule fois dans le parcours complet. Indiquer que le bloc long est requis pour la validation complète et que les fixtures restent actives jusqu’à son terme.
- Vérifier statiquement la dernière section, les invocations, les prérequis et les liens ; exécuter le contrôle documentaire existant `make conventions-tests-docs` lorsque disponible. Ne modifier ni les contrôles, ni la CI, ni les scripts d’exécution dans cette carte.

## Réalisation et preuves

Le guide conserve les deux terminaux et le démarrage des fixtures. Le bloc final obligatoire regroupe la cible mutualisée et les deux profils Lighthouse séparés ; les trois commandes autonomes disparaissent du parcours complet sans être supprimées du projet.

- Vérification statique par comparaison au parent : section finale unique, profils desktop et mobile conservés, aucune invocation répétée, ordre des autres commandes inchangé, consigne de garder les fixtures actives. Les chemins relatifs de la demande et des cartes résolvent.
- `make conventions-tests-docs` : 4/4, code 0 (0,6 s). `git diff --check` : réussi.
- Les durées Lighthouse proviennent du relevé initial. Aucune durée réelle de la cible mutualisée n’est disponible ; elle remplace notamment deux contrôles auparavant mesurés au-delà de 60 s et reste classée provisoirement dans le bloc long. Les suites lourdes n’ont pas été relancées.

## Verdict humain

Verdict explicite : « validé ». Empreinte SHA-256 du diff présenté avant traçage : `183e7b2f74785fbef4fb5d15278cee557548627252d7119f2339a5a30a98dc09`. Le verdict ne vaut ni mesure de durée ni validation finale de DEM-036.

```verdict-json
{
  "decision": "validé",
  "portee": "OPS-135 : autorisation explicite de committer le guide et les traces présentés ; classement de la commande mutualisée provisoire, sans mesure de durée ni verdict global.",
  "contenu": {
    "type": "sha256",
    "fichier": "TEST.md",
    "valeur": "f6e0274be0aa6e60ef7f43e7ec91c96e6cad42f01c6529142aac2b7e1f717a52"
  }
}
```

## Commits

- `9cf150c401e2450995aec0b964f2360f042a2ef9` (commit local retenu).

## Correction validée

L’humain approuve les trois commandes longues à la fin du même bloc Terminal 2, sans section ni explication supplémentaire, et demande d’amender le commit local. Ce verdict remplace le verdict précédent pour le guide (SHA-256 : `f996181010679e56fed2439e1ef0e5cdc90b776d80a1edb2cf5c95a34902f8ed`). Contrôle statique de la structure et de l’ordre réussi ; `make conventions-tests-docs` : 4/4. Durée non mesurée.


## Verdict global de la demande

Validation humaine explicite sur le HEAD testé `9cf150c401e2450995aec0b964f2360f042a2ef9`. Les trois dernières commandes du même bloc Terminal 2 réussissent en 74,1 s, 78,0 s et 74,8 s ; ce relevé confirme qu’elles dépassent strictement 60 s. Voir la [recette et le verdict structuré](../demand/DEM-036-tests-longs.md#vérification-et-verdict-global).
