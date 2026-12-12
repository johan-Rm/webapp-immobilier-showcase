# DEM-041 — Harmoniser les sorties de tests

- Type : consolidation
- Session intervenante : `825ad2d2-95f0-4bc0-99da-231b9ab5534e` (analyse et préparation des cartes).
- État : validée
- Branche : `demands/DEM-041-consolidation-sorties-tests`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-041-consolidation-sorties-tests`
- Base : `f0148b1d9f90cfb0814d73230061973f547bdd3b` (`develop` local).
- Session de création : 722b457e-1371-4221-9fc3-38757341bfbd
- Source : interview humaine du 11 décembre 2026 ; prolonge la piste de DEM-011 sans modifier DEM-025.
- Demande liée : DEM-042, distincte du format de sortie.

## Constat et résultat attendu

Des commandes affichaient « vérifications » ou « contrôles » là où d’autres affichaient « tests ». Certains avertissements, par exemple sur SOLID, étaient décomptés sans que tous leurs détails soient visibles. Définir un modèle commun pour les commandes de tests en mode `VERBOSE=1` et mutualiser la présentation des vérificateurs de conventions internes.

## Critères observables

- Employer « test(s) » de façon cohérente, annoncer les totaux disponibles et décrire les tests ou groupes en langage courant.
- Présenter les comptages en olive, les détails en gris sur des lignes distinctes et le récapitulatif des avertissements non bloquants en orange à la fin.
- Afficher les diagnostics utiles sans répétition des préfixes ; garder les erreurs, les rapports et les codes de sortie. Ne modifier ni les règles métier ni leur sévérité.

## Essai et questions pour l’analyse

Pilote non commité dans le worktree frère `ok-tu-peux-aussi-modifier-les-tests-en` : format des tests de gestion des demandes et des conventions documentaires, détail des avertissements SOLID, Frontend et duplication. Les tests ciblés de présentation ne valent pas recette complète. Inventorier les diagnostics encore incomplets, notamment pour Architecture et Fonctions. Reprendre le pilote dans l’organisation de la PR #38. La recette réelle est lancée par l’humain.

## Analyse statique — base de référence de la PR #38

Les entrées Make, le catalogue de `codebase-integrity/commun/check_presentation.py` et les producteurs de diagnostics ont été examinés ; la base intégrée disponible localement est `f0148b1d` (`origin/develop`), distincte de `develop` local. Le worktree du pilote non commité est enregistré mais absent du disque : son équivalence exacte n'est pas vérifiable. Les constats ci-dessous reposent sur les sources, pas sur une exécution.

| Zone | Déjà présent | Écart ou limite |
| --- | --- | --- |
| Présentateur Make commun | Catalogue, bandeau, cible, durée, sortie directe en mode verbeux, journal intégral sans ANSI, code et résultat JSON. | Chaque ligne relayée reçoit le même préfixe ; le résumé des avertissements repose sur quelques motifs textuels et ne donne pas un décompte fiable. |
| Gestion des demandes / documentation / tests de vérificateurs | Familles et étapes décrites dans les profils ; commandes Python, Vitest et Bun. | Aucun contrat uniforme de vocabulaire, de totaux disponibles et de détails par groupe ; ne pas assimiler un script exécuté à un cas unitaire. |
| Types, images, sections Vue, responsabilités, logique métier, gardes, services et qualité | Diagnostics localisés issus des producteurs ; distinctions bloquant/informatif déjà définies. | Formats indépendants, synthèse orange non uniforme ; préserver les lignes et recommandations déjà émises. |
| Frontend / SOLID | Rapports JSON, compteurs, exemptions séparées. | Frontend affiche les détails des erreurs mais pas ceux des avertissements ; SOLID choisit erreurs ou avertissements et tronque les détails avec `diagnosticLimit`. La sortie directe ne peut pas retrouver ce que le producteur n'a pas émis. |
| Architecture / Contrats | Le lanceur qualité conserve les rapports structurés, notamment le graphe et les violations d'Architecture. | Architecture donne surtout des totaux et limite les imports non résolus à huit ; ne pas confondre imports non résolus et violations. Contrats garde son rapport et ses résultats natifs ; vérifier la cohérence du bandeau sans reconstruire la validation. |
| Fonctions / Duplication | `webapp/scripts/quality/source-quality.ts` écrit la totalité des résultats dans `summary.json` et expose les totaux. | Pas de détail console pour la règle, le chemin, la ligne, les mesures ou les deux emplacements d'un doublon. Afficher les résultats existants sans modifier l'algorithme (DEM-042). |
| Outils tiers, tests applicatifs internes, runtime et déploiement | Contrôles enveloppés par le présentateur ou consommés directement en CI ; rapports métier conservés. | Pas de total universel ni de correspondance fiable entre diagnostics et cas ; garder les formats natifs des outils, scores Lighthouse, métriques, sorties de déploiement et CI directe. La conformité d'affichage n'a pas été vérifiée sur chaque cible. |

## Matrice des cartes

| Carte | Couche | Résultat | Dépendances de réalisation |
| --- | --- | --- | --- |
| [OPS-145](../tasks/OPS-145-presentation-commune.md) | devops | Harmoniser la présentation commune | Aucune |
| [OPS-146](../tasks/OPS-146-sorties-tests-documentaires-aide.md) | devops | Rendre lisibles les sorties des tests documentaires et AIDE | [OPS-145](../tasks/OPS-145-presentation-commune.md) |
| [OPS-147](../tasks/OPS-147-diagnostics-conventions-qualite.md) | devops | Restituer les diagnostics des producteurs de qualité | [OPS-145](../tasks/OPS-145-presentation-commune.md) |
| [OPS-148](../tasks/OPS-148-contrat-regression-format.md) | devops | Documenter et verrouiller le contrat de restitution | [OPS-146](../tasks/OPS-146-sorties-tests-documentaires-aide.md), [OPS-147](../tasks/OPS-147-diagnostics-conventions-qualite.md) |

Les deux cartes de producteurs peuvent être réalisées après la présentation commune. La preuve d’ensemble dépend des deux cartes et ne remplace pas la recette humaine.

## Option et arbitrage

Recommandation : structurer les comptages et diagnostics des producteurs internes et les présenter via le présentateur existant ; garder une sortie native pour les outils tiers, et ne styliser leurs totaux que s'ils sont explicitement disponibles. Une simple réécriture des lignes (effort faible) ne restitue pas les diagnostics jamais émis et dépend des formulations ; un protocole uniforme imposé à chaque outil tiers (effort fort) fragilise la compatibilité des commandes. Des tests de régression déterministes doivent bloquer un écart de présentation interne, mais un avertissement métier doit toujours rester informatif. Le mode concis, les rapports/API et les sévérités restent inchangés.

**Décision humaine confirmée dans la conversation** : conserver les sorties natives des outils tiers, du runtime et de la CI directe, sans inventer de totaux. Les tests de régression du format interne sont bloquants, sans changement de sévérité des avertissements métier.

## Vérification et livraison

Les quatre cartes sont implémentées et leurs diffs ont été explicitement validés avant leur commit local. Les preuves automatisées détaillées figurent dans les cartes ; elles ne valent pas verdict d’ensemble.

| Carte | Commit local de réalisation | Verdict sur le diff |
| --- | --- | --- |
| OPS-145 | `b433e6d5a175ec4e3da1f193fd4831944471b53a` | Validé |
| OPS-146 | `459667d7108b51d39dc5a0b61205e43534afaba4` | Validé |
| OPS-147 | `256c67a45d478b91046fc5cbaafc2ced9f6fea18` | Validé |
| OPS-148 | `7b2656f0a2be4fe4ebf6557c37fdebb21f898237` | Validé |

**Verdict humain d’ensemble (12 décembre 2026) :** « validé » pour DEM-041 et les cartes OPS-145 à OPS-148 sur `cc8012c201c053981ce12213a79ac297b90ab2ea`.

- Recette humaine : 26 contrôles réussis sur `c37aec3acf81548cdb937d9cc3310608efaf172a` avant le correctif de mise en forme.
- Sur `cc8012c201c053981ce12213a79ac297b90ab2ea` : reconstruction des images et relance réussie des contrôles lint et format ; la recette complète n’a pas été relancée sur ce SHA. Le message d’OPS-148 a ensuite été complété avec `Demande : DEM-041` : nouveau SHA `7b2656f0a2be4fe4ebf6557c37fdebb21f898237`, arbre Git strictement identique.

Aucune PR créée.

## Déclaration de contribution

Périmètre prévisionnel du découpage ; rapprocher la déclaration des fichiers effectivement modifiés avant livraison.

```contribution-json
{
  "version": 1,
  "corrections": [
    {
      "chemins": [
        "codebase-integrity/commun/check_presentation.py"
      ],
      "convention": "docs/10.conventions-techniques/infra/README.md#exécution-des-contrôles-du-projet",
      "controles": [
        "codebase-integrity/domaines/fiabilite-verifications/tests/test_check_presentation.py"
      ]
    }
  ]
}
```
