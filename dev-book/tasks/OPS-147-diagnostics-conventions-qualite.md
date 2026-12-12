# OPS-147 — Restituer les diagnostics des producteurs de qualité

- Demande : [DEM-041](../demand/DEM-041-consolidation-sorties-tests.md)
- Type : consolidation
- Session de création : `825ad2d2-95f0-4bc0-99da-231b9ab5534e`
- Couche : devops
- Branche : `demands/DEM-041-consolidation-sorties-tests`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-041-consolidation-sorties-tests`
- État : validée
- Dépendances : [OPS-145](OPS-145-presentation-commune.md)

## Chemins autorisés

- `infra/make/Makefile.dev` (propagation de `VERBOSE` aux cinq seules cibles de la carte)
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

- En mode verbeux, Frontend annonce les erreurs et avertissements détaillés ; SOLID affiche les deux groupes et garde les exemptions distinctes. Architecture distingue les violations des imports non résolus. Fonctions affiche le chemin, la ligne, la règle, la mesure si disponible et le statut des exceptions ; Duplication affiche les deux emplacements et le nombre de lignes.
- Les autres producteurs recensés restent inchangés : types, images, sections Vue, responsabilités, logique métier, gardes, services, qualité et Contrats. Aucun algorithme, seuil ni format de rapport n’a changé.
- Frontend et SOLID : cas mixtes jetables validés, mêmes rapports et code 1 dans les deux modes. Sur les sources locales, les deux commandes renvoient 0 dans les deux modes. Les 56 tests Vitest ciblés des vérificateurs passent.
- Architecture : un graphe injecté permet de vérifier les catégories distinctes, les rapports identiques et les codes 0 (import seul) et 1 (violation et import). Le contrôle réel local n’a pas abouti faute de dependency-cruiser.
- Fonctions et Duplication : exécutions locales dans les deux modes (code 0) ; rapports JSON identiques ; les 114 signalements Fonctions et les 161 doublons sont retrouvés dans la console verbeuse, emplacements et mesures inclus.
- `make -n` confirme le passage de `VERBOSE` aux cinq cibles ; `git diff --check` est sans anomalie. La voie Docker n'a pas été exécutée ; les suites Vitest webapp n'ont pas démarré faute de configuration Nuxt générée dans le worktree.

## Verdict humain

Diff OPS-147 explicitement validé par l’humain le 12 décembre 2026 ; accord recueilli avant le commit local.

Verdict d’ensemble du 12 décembre 2026 : « validé ». OPS-147 est couverte par la validation de DEM-041 sur `cc8012c201c053981ce12213a79ac297b90ab2ea`, au commit de réalisation `256c67a45d478b91046fc5cbaafc2ced9f6fea18`. Les preuves par version figurent dans la demande.

## Commits

Commit initial : celui qui introduit les diagnostics validés (`refactor(OPS-147)`).
