# OPS-147 — Restituer les diagnostics des producteurs de qualité

- Demande : [DEM-041](../demand/DEM-041-consolidation-sorties-tests.md)
- Type : consolidation
- Session de création : `825ad2d2-95f0-4bc0-99da-231b9ab5534e`
- Couche : devops
- Branche : `demands/DEM-041-consolidation-sorties-tests`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-041-consolidation-sorties-tests`
- État : prête
- Dépendances : [OPS-145](OPS-145-presentation-commune.md)

## Chemins autorisés

- `codebase-integrity/domaines/qualite-code/scripts/verify-frontend-conventions.ts`
- `codebase-integrity/domaines/qualite-code/scripts/verify-solid.ts`
- `webapp/scripts/quality/architecture.ts`
- `webapp/scripts/quality/source-quality.ts`
- `dev-book/demand/DEM-041-consolidation-sorties-tests.md`
- `dev-book/tasks/OPS-147-diagnostics-conventions-qualite.md`

## Résultat et critères

- Afficher les avertissements Frontend et afficher ensemble erreurs et avertissements SOLID en mode verbeux, sans perdre les exemptions ni les détails disponibles.
- Afficher les violations et imports non résolus d’Architecture séparément. Pour Fonctions et Duplication, rendre les chemins, lignes, mesures ou deux emplacements déjà disponibles dans le rapport.
- Examiner la restitution des diagnostics des autres producteurs recensés et préserver leurs détails et sévérités. Ne modifier ni les algorithmes ni les seuils ; affiner la détection de duplication relève de DEM-042.

## Réalisation et preuves

À produire : Comparer console, rapports et codes sur des cas mixtes, dont un doublon à deux emplacements et un import non résolu distinct d’une violation.

## Verdict humain

Aucun verdict humain.

## Commits

Aucun commit.
