# OPS-098 — Contrôler la structure et les liens de la documentation

- Demande : DEM-026
- Brouillon dans le dépôt principal : `tmp/demande-consolidation-documentation.md`
- Demande définitive à référencer après reconstitution : `dev-book/demand/`
- Session de création : `01a217b7-1feb-7220-9163-1c0926b26aa6`
- Couche : devops
- Branche : `layers/devops`
- Worktree : `worktree/devops`
- État : validée humainement
- Chemins autorisés : `codebase-integrity/domaines/fiabilite-verifications/scripts/check_docs.py`, `codebase-integrity/domaines/fiabilite-verifications/tests/test_docs.py`, `docs/README.md` pour la portée du contrôle, le patch d’activation, les neuf destinations de liens historiques autorisées et cette carte
- Dépendances : commit local OPS-097, `fe8adbedc74480ecf91fc4020c2c3906df1e6a15`

## Résultat et critères

Étendre le contrôle bloquant `make conventions-tests-docs`. À la racine de `docs/`, seuls `README.md` et `index.md` sont admis. Chaque thématique est accessible depuis le sommaire principal et chaque page de sujet depuis le sommaire de sa thématique. Vérifier les cibles et ancres des liens locaux de `docs/`.

Tester une arborescence conforme, un fichier inattendu à la racine, une thématique absente du sommaire, une page omise et des cibles ou ancres invalides. Vérifier que les métadonnées, ressources, README et index de thématique sont dispensés d’entrée en tant que pages. Maintenir les exclusions Git existantes. Les préfixes actuels, les introductions, les liens externes et le jugement éditorial restent hors de ce nouveau contrôle.

## Réalisation et preuves

Depuis le worktree DevOps, le cas ciblé `DocumentsTest.test_documentation_tree_checks_navigation_and_local_links` de `test_docs.py` réussit. Il couvre le cas conforme et cinq diagnostics. Appliquer le [patch d’activation](https://github.com/johan-Rm/webapp-immobilier-showcase/blob/a0fa3726c7b48c5333f3e93dd849f990e78ee7c5/dev-book/reports/ops-098-activation-controle-documentaire.patch) après celui d’OPS-097 à la reconstitution.

Dans une projection temporaire avec les deux patchs appliqués, le contrôle de l’arborescence publiée retourne zéro erreur et zéro notice. Après autorisation, le patch actualise les destinations des neuf liens dans cinq demandes et quatre cartes historiques en préservant le texte et les preuves. La cible `make conventions-tests-docs` réussit dans la projection temporaire, avec quatre étapes sur quatre et le code 0. Aucun service ni accès réseau.

## Verdict humain

Verdict initial « ok validé » sur `ed0e2e787ee91c583bc36ef30c87d96bbe8ed50f`, tracé par `e89ba40fae049f51318f5a16082ea95ab710b9a5`. Verdict « oui » sur le correctif présenté.

```verdict-json
{
  "decision": "validé",
  "portee": "DEM-026, carte OPS-098, correctif de la fixture Dashboard présenté le 26 novembre 2026.",
  "contenu": {
    "type": "git",
    "valeur": "d66ba4b6d7437abcf1cc7e298e45c3aac4e58bf5"
  }
}
```

## Commits

- Implémentation : `ed0e2e787ee91c583bc36ef30c87d96bbe8ed50f`.
- Correctif : `d66ba4b6d7437abcf1cc7e298e45c3aac4e58bf5`. Échec reproduit avant correction, puis deux tests ciblés réussis sur une projection avec le contrôle activé.
