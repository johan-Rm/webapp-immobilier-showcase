# OPS-144 — Exposer le manuel et les domaines via Make sans lancer de test

- Demande : [DEM-040](../demand/DEM-040-organisation-controles.md)
- Type : consolidation
- Session de création : `e5a81b16-c7e2-4968-86fd-103cbebaed8d`
- Couche : devops
- Branche : `demands/DEM-040-organisation-controles`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-040-organisation-controles`
- État : validée par l’humain ; clôturée
- Dépendances : [OPS-143](OPS-143-rendre-catalogue-controles.md) : catalogue disponible après le commit validé. [OPS-142](OPS-142-redistribuer-conventions-controles.md) : nécessaire à la vérification d’ensemble des domaines après migration des ancres.

## Chemins autorisés

- `Makefile`
- `infra/make/Makefile.ai-development-engineering`
- `codebase-integrity/domaines/fiabilite-verifications/scripts/check_runtime_names.py`
- `codebase-integrity/domaines/fiabilite-verifications/tests/test_runtime_names.py`
- `docs/3.application/ci-conventions-validation.md`
- `dev-book/demand/DEM-040-organisation-controles.md`
- `dev-book/tasks/OPS-144-exposer-controles-par-make.md`

## Résultat et critères

- Ajouter une cible `.PHONY` `codebase-integrity` : afficher le catalogue sans `VIEW` ; avec `VIEW=domains`, réutiliser l’inventaire existant et ses domaines sans convention. Conserver `make integrity-domains`. Signaler une valeur inconnue et sortir en échec.
- Faire renvoyer `make help` vers le manuel sans recopier la liste ni supprimer les aides d’exploitation distinctes. Les vues ne lancent ni suite, ni service, ni analyse Sonar et ne lisent pas les environnements privés.
- Adapter la garde runtime et écrire ou mettre à jour ses tests ciblés : un renvoi correct vers le catalogue passe ; un nom actif manquant ou un nom obsolète présent dans une référence active échoue. Maintenir les fichiers obligatoires et l’exclusion des historiques ; ne pas affaiblir la garde pour permettre le retrait de la liste imprimée.
- Conserver `TEST.md` comme recette avant livraison, sans en faire le manuel exhaustif.

## Réalisation et preuves

À produire : sorties et statuts de `make codebase-integrity`, `make codebase-integrity VIEW=domains`, `make codebase-integrity VIEW=inconnue`, `make integrity-domains` et `make help`. Vérifier la parité avec le registre et avec le catalogue, les tests ciblés de `test_runtime_names.py` et `make conventions-tests-docs`. Distinguer ces preuves de l’exécution des suites que le manuel recense.

- `make codebase-integrity` : code 0, 216 lignes identiques à la sortie directe du catalogue (45 commandes). `make codebase-integrity VIEW=domains` et `make integrity-domains` : code 0, 46 lignes identiques à la sortie directe du registre, y compris les domaines sans convention recensée. `make codebase-integrity VIEW=inconnue` : code Make 2, diagnostic sur stderr, sortie standard vide. `make help` : code 0, renvoi au manuel et aides d’exploitation conservées, sans liste des familles de contrôles.
- Les deux plans `make -n` ne contiennent que l’appel au catalogue ou au registre. Les vues ont aussi été exécutées avec seulement `PATH` et `LC_ALL` dans l’environnement de lancement ; aucun service, suite recensée ou analyse Sonar lancé.
- `python3 -B -m unittest discover -s codebase-integrity/domaines/fiabilite-verifications/tests -p test_runtime_names.py` : 7/7 ; garde directe : code 0. Le renvoi de l’aide, la continuité avec le catalogue, les noms manquants ou obsolètes, les fichiers obligatoires et l’exclusion des historiques sont couverts.
- `make conventions-tests-docs` : 4/4, code 0. Deux références globales absentes sont signalées à titre informatif. `TEST.md` et la commande de sa recette pour les tests des vérificateurs restent inchangés.

## Verdict humain

Verdict humain explicite du 11 décembre 2026 : « validé » pour le lot OPS-144 présenté.

```verdict-json
{
  "decision": "validé",
  "portee": "Lot présenté pour OPS-144 uniquement, incluant la documentation et les preuves ; ni livraison ni validation finale de DEM-040.",
  "contenu": {
    "type": "sha256",
    "objet": "manifeste SHA-256 des sept fichiers présentés, triés par chemin, avant inscription du verdict",
    "valeur": "dfb463db90fde197ba6e8d7e10c2d072599ffea26835f7cc3a7b097fc21bdaad"
  }
}
```

### Verdict final de consolidation

Validé sans réserve par l’humain le 11 décembre 2026 pour le commit `d95f9798bc0d752938d16f4f5370b2f7f1044735`. La [demande DEM-040](../demand/DEM-040-organisation-controles.md#verdict-final) consigne la recette exécutée par l’humain sur `d95f9798bc0d752938d16f4f5370b2f7f1044735` et le périmètre du verdict global.

## Commits

Le commit de la carte est identifié par le scope `OPS-144` et la référence `Demande : DEM-040` dans son message.
