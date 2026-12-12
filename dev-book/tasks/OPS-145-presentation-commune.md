# OPS-145 — Harmoniser la présentation commune

- Demande : [DEM-041](../demand/DEM-041-consolidation-sorties-tests.md)
- Type : consolidation
- Session de création : `825ad2d2-95f0-4bc0-99da-231b9ab5534e`
- Couche : devops
- Branche : `demands/DEM-041-consolidation-sorties-tests`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-041-consolidation-sorties-tests`
- État : validée
- Dépendances : Aucune

## Chemins autorisés

- `codebase-integrity/commun/check_presentation.py`
- `codebase-integrity/commun/check_catalog.py`
- `Makefile`
- `infra/make/Makefile.ai-development-engineering`
- `dev-book/demand/DEM-041-consolidation-sorties-tests.md`
- `dev-book/tasks/OPS-145-presentation-commune.md`

## Résultat et critères

- En `VERBOSE=1`, annoncer les totaux explicitement fournis en olive et décrire les groupes en français courant. Émettre le contexte une fois par groupe, puis les détails gris sur des lignes distinctes.
- Clore par un récapitulatif orange des seuls avertissements informatifs. Ne pas compter les exemptions ni inférer de totaux. Préserver les sorties natives des outils tiers, du runtime et de la CI directe.
- Préserver la lisibilité sans couleur, les journaux sans ANSI, les rapports et codes de sortie, ainsi que le comportement du mode concis.

## Réalisation et preuves

- Présentateur commun : en mode verbeux, les conventions internes et les tests AIDE/vérificateurs émettent un en-tête par groupe, des détails gris et, si fourni, un total olive. Les producteurs peuvent annoncer `Groupe de tests : …` et `Total : N tests` ; le compteur Python `Ran N tests in …` est également reconnu.
- Le récapitulatif orange reprend uniquement les comptages d’avertissements à relire explicitement annoncés et non nuls, sans agréger ni compter les exemptions. Sorties natives hors périmètre, mode concis, journal et statut préservés.
- Contrôles automatisés : 17 tests existants de présentation réussis ; captures synthétiques réussies (total fourni ou absent, couleur active ou inactive, exemption seule, journal sans ANSI, résultat JSON et codes 0/7) ; `git diff --check` réussi.
- Limites : producteurs non adaptés dans cette carte ; aucune recette réelle lancée. Les tests de régression durables relèvent d’OPS-148.

## Verdict humain

Diff OPS-145 explicitement validé par l’humain le 11 décembre 2026 ; accord recueilli avant le commit local.

Verdict d’ensemble du 12 décembre 2026 : « validé ». OPS-145 est couverte par la validation de DEM-041 sur `cc8012c201c053981ce12213a79ac297b90ab2ea`, au commit de réalisation `b433e6d5a175ec4e3da1f193fd4831944471b53a`. Les preuves par version figurent dans la demande.

## Commits

Commit initial : celui qui introduit cette carte et le présentateur validé (`refactor(OPS-145)`).
