# OPS-138 — Guider l’écriture des tests applicatifs

- Demande : [DEM-038](../demand/DEM-038-cartographie-guide-tests.md)
- Session de création : `19045668-780e-4296-9c4d-15b1b9979e5c`
- Couche : devops
- Branche : `demands/DEM-038-cartographie-guide-tests`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-038-cartographie-guide-tests`
- État : guide validé pour commit
- Chemins autorisés : `docs/3.application/tester-application.md`, `docs/3.application/index.md`, `dev-book/demand/DEM-038-cartographie-guide-tests.md`, `dev-book/tasks/OPS-138-documenter-tests-application.md`.
- Dépendances : aucune.

## Résultat et critères

Écrire un guide court « Tester l’application » et l’ajouter au sommaire Application. Expliquer pour trois exemples existants le niveau choisi, l’emplacement, les données, le résultat observable et la limite de la preuve :

- Serveur : [projectLocales.vitest.ts](../../webapp/server/utils/projectLocales.vitest.ts), lecture des contenus locaux sans configuration Symfony.
- Formulaire : [AccessForm.nuxt.vitest.ts](../../webapp/dashboard/tests/AccessForm.nuxt.vitest.ts), saisie préservée et alerte après refus simulé ; préciser que ce modèle Dashboard est hors recette Showcase et ne valide pas l’API réelle.
- Navigateur : [home.smoke.spec.ts](../../webapp/tests/e2e/home.smoke.spec.ts), contrôle de rendu sur la page française et absence d’erreurs navigateur collectées ; ni couverture exhaustive des parcours ni comparaison visuelle.

Renvoyer à la [documentation des fixtures](../../docs/3.application/contenus-et-fixtures.md). Relire les exemples et vérifier sommaire et liens avec le contrôle documentaire existant. Ne pas recopier le workflow AIDE ou la recette et ne pas changer les tests ni les conventions.

## Réalisation et preuves

Guide rédigé, exemples relus et entrée ajoutée au sommaire. Liens locaux vérifiés ; `git diff --check` réussi. `make conventions-tests-docs` : 4/4, code 0 ; deux références globales absentes signalées à titre informatif. Aucun test applicatif relancé.

## Verdict humain

Verdict humain : « validé ».

```verdict-json
{
  "decision": "validé",
  "portee": "OPS-138 : guide, entrée au sommaire et traces de suivi présentés ; OPS-139 abandonnée",
  "contenu": {
    "type": "sha256",
    "fichier": "docs/3.application/tester-application.md",
    "valeur": "c8c81780492c910dfef91c52b20fb53513fe72c0b850b8942cb412ced0178d2b"
  }
}
```

### Vérification d’ensemble

Verdict humain : « c’est validé ». Le [résultat de la suite complète](../demand/DEM-038-cartographie-guide-tests.md#vérification-densemble) porte sur le SHA `664b2329f3ef65efd56ccd6c78ee50b0f8003996`.

```verdict-json
{
  "decision": "validé",
  "portee": "OPS-138, commit 664b2329f3ef65efd56ccd6c78ee50b0f8003996, vérification d’ensemble de DEM-038.",
  "contenu": {
    "type": "git",
    "valeur": "664b2329f3ef65efd56ccd6c78ee50b0f8003996"
  }
}
```

## Commits

- `664b2329f3ef65efd56ccd6c78ee50b0f8003996` : commit de tâche.
