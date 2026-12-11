# OPS-143 — Rendre le catalogue des contrôles à partir de métadonnées uniques

- Demande : [DEM-040](../demand/DEM-040-organisation-controles.md)
- Type : consolidation
- Session de création : `e5a81b16-c7e2-4968-86fd-103cbebaed8d`
- Couche : devops
- Branche : `demands/DEM-040-organisation-controles`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-040-organisation-controles`
- État : validée par l’humain ; clôturée
- Dépendances : Aucune.

## Chemins autorisés

- `codebase-integrity/commun/check_presentation.py`
- `codebase-integrity/commun/check_catalog.py`
- `codebase-integrity/domaines/fiabilite-verifications/tests/test_check_presentation.py`
- `codebase-integrity/domaines/fiabilite-verifications/tests/test_check_catalog.py`
- `dev-book/demand/DEM-040-organisation-controles.md`
- `dev-book/tasks/OPS-143-rendre-catalogue-controles.md`

## Résultat et critères

- Produire une vue consultative alimentée par les métadonnées réutilisées par le bandeau. Afficher les familles, une courte description par commande, les cibles et prérequis applicables, et le statut du contrôle.
- Afficher une seule fois les 34 commandes canoniques et présenter `dev-playwright` distinctement. Identifier les diagnostics et préparations à part ; ne pas présenter les alias ou cibles privées comme des tests. Distinguer Sonar de sa prévisualisation, et signaler que la mutation étendue et la charge SaaS n’exécutent aucun test.
- Rendre le catalogue sans lancer de test ou de conteneur, sans réseau ni lecture d’environnement privé. Ne changer ni les recettes ni le comportement des contrôles existants. Un module de rendu séparé est possible sans dupliquer les métadonnées.
- Écrire les tests du catalogue et adapter ceux du bandeau si nécessaire : inventaire conforme, cible canonique manquante ou dupliquée, alias présenté à tort, distinction Sonar/prévisualisation et statut inactif. Les scénarios du catalogue ne doivent pas exécuter les suites qu’ils décrivent.

## Réalisation et preuves

- Le catalogue et le bandeau utilisent les mêmes métadonnées. `python3 -B codebase-integrity/commun/check_catalog.py` affiche 34 cibles canoniques et 11 commandes complémentaires, sans doublon : 6 outils tiers, 15 conventions, 9 tests internes et 4 contrôles runtime. Le rendu fonctionne avec un environnement vide. Sonar est distinct de sa prévisualisation ; la charge SaaS et la mutation étendue sont affichées comme inactives, sans prérequis.
- Tests Python ciblés via `python3 -B -m unittest discover -s codebase-integrity/domaines/fiabilite-verifications/tests -p 'test_check_catalog.py'` : **5/5**. Même commande pour `test_check_presentation.py` : **17/17**. Couverture : concordance, cibles manquantes ou dupliquées, alias, commentaires, recettes et macros, modes inactifs et séparation Sonar.
- `git diff --check HEAD` : aucun écart. L’inventaire examine les déclarations littérales du Makefile racine et de ses inclusions directes, sans interpréter les règles dynamiques ni lancer de recette. Aucun test applicatif n’a été exécuté. L’entrée publique Make reste à réaliser en OPS-144.

## Verdict humain

Verdict humain explicite du 11 décembre 2026 : OPS-143 est validée et peut être clôturée sans enchaîner.

```verdict-json
{
  "decision": "validé",
  "portee": "Lot présenté pour OPS-143 uniquement ; OPS-144 non démarrée.",
  "contenu": {
    "type": "sha256",
    "objet": "manifeste SHA-256 des six fichiers présentés, triés par chemin, avant inscription du verdict",
    "valeur": "9e5587173b8eaaa1c87a18d03699664ae3dc6767ce518cfa55eaab9ffff883d5"
  }
}
```

### Verdict final de consolidation

Validé sans réserve par l’humain le 11 décembre 2026 pour le commit `b4035f2499bdfc5bd968fcdf40b828f885a8fbce`. La [demande DEM-040](../demand/DEM-040-organisation-controles.md#verdict-final) consigne la recette exécutée par l’humain sur `d95f9798bc0d752938d16f4f5370b2f7f1044735` et le périmètre du verdict global.

## Commits

Le commit de la carte est identifié par le scope `OPS-143` et la référence `Demande : DEM-040` dans son message.
