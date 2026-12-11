# OPS-142 — Redistribuer les conventions et retirer les deux README

- Demande : [DEM-040](../demand/DEM-040-organisation-controles.md)
- Type : consolidation
- Session de création : `e5a81b16-c7e2-4968-86fd-103cbebaed8d`
- Couche : devops
- Branche : `demands/DEM-040-organisation-controles`
- Worktree : `/home/johan/www/graines-digitales/modern-web-apps/showcase-immobilier.worktrees/DEM-040-organisation-controles`
- État : changement validé par l’humain
- Dépendances : Aucune.

## Chemins autorisés

- `AGENTS.md`
- `README.md`
- `.codex/config.toml`
- `codebase-integrity/README.md`
- `codebase-integrity/conventions.json`
- `docs/10.conventions-techniques/index.md`
- `docs/10.conventions-techniques/base/README.md`
- `docs/10.conventions-techniques/components/README.md`
- `docs/10.conventions-techniques/docs/README.md`
- `docs/10.conventions-techniques/infra/README.md`
- `docs/10.conventions-techniques/webapp/README.md`
- `webapp/README.md`
- `docs/10.conventions-techniques/codebase-integrity/README.md`
- `docs/1.getting-started/ai-workflow.md`
- `docs/1.getting-started/index.md`
- `docs/3.application/ci-conventions-validation.md`
- `docs/3.application/sonarqube-cloud.md`
- `dev-book/demand/DEM-040-organisation-controles.md`
- `dev-book/tasks/OPS-142-redistribuer-conventions-controles.md`
- `dev-book/tasks/OPS-143-rendre-catalogue-controles.md`
- `dev-book/tasks/OPS-144-exposer-controles-par-make.md`

## Résultat et critères

- Rattacher chaque règle utile à une source unique selon la cartographie de DEM-040 ; compléter les sources existantes uniquement lorsque la règle manque. Préserver notamment les seuils et sévérités, les exceptions, l’isolation des demandes et les garanties d’exécution. La qualité transversale couvre aussi le BFF, les services et le code partagé.
- Mettre à jour les cinq références du registre vers des ancres distinctes dans « Conventions techniques » sans modifier leurs identifiants, domaines ou contrôles. Adapter le sommaire, les références actives du dépôt et le rappel documentaire des agents.
- Retirer le lien README et le document auquel il renvoie, dans le même changement que la migration. Ne pas déplacer les exigences obsolètes des worktrees par couche. Ne modifier ni les vérificateurs, ni le workflow actuel des demandes, ni les traces historiques. Ne pas importer la consigne locale non suivie `.github/instructions/tests.instructions.md` depuis le dépôt principal.

## Réalisation et preuves

Le lien `codebase-integrity/README.md` et le document qu’il désignait sont retirés. Les règles utiles ont été réparties entre les sources de conventions propriétaires et les guides qui décrivent leur exécution. La réservation historique des worktrees par couche et le prérequis de base associé ne sont pas repris.

À la suite de la relecture, les conventions de qualité sont rattachées au dossier réel `webapp` : son [README](../../webapp/README.md) pointe vers leur source unique, plutôt que vers un dossier de conventions dédié à la seule qualité applicative.

Le guide IA redondant est supprimé à la demande de l’humain, ainsi que ses renvois dans le sommaire de démarrage et le rappel documentaire. Les consignes restent dans les instructions du projet, les profils d’agents et les skills. Le vérificateur de messages conserve les règles sur le format et la plage de commits. La règle de ne pas contourner un contrôle en échec reste dans les conventions d’exécution. Aucune mention historique n’est réécrite.

| Source du registre | Section de destination |
| --- | --- |
| `aide-environments` | [Worktrees et environnements de demande](../../docs/10.conventions-techniques/infra/README.md#worktrees-et-environnements-de-demande) |
| `agent-document-references` | [Rappel documentaire des agents](../../docs/10.conventions-techniques/docs/README.md#rappel-documentaire-des-agents) |
| `registry-integrity` | [Registre des conventions](../../docs/10.conventions-techniques/docs/README.md#registre-des-conventions) |
| `application-quality-target` | [Qualité applicative par cible](../../docs/10.conventions-techniques/webapp/README.md#qualité-applicative-par-cible) |
| `runtime-public-names` | [Exécution des contrôles du projet](../../docs/10.conventions-techniques/infra/README.md#exécution-des-contrôles-du-projet) |

- `make conventions-tests-docs` avec un index temporaire, hors des chemins supprimés : **4/4 réussis** (registre, documentation, références des agents, noms runtime). L’index réel n’a pas été modifié. Deux références globales absentes (`agents-md.md` et `tests-lourds.md`) sont signalées sans bloquer.
- Comparaison du registre à `HEAD` : seules les cinq valeurs `source` ont changé. Aucun renvoi actif recensé ne pointe vers l’un des README retirés dans ce worktree. Les mentions historiques sont préservées. La consigne locale non suivie du dépôt principal n’a pas été importée ni modifiée.
- `git diff --check HEAD` : aucun écart de format dans le diff des fichiers suivis. Aucun vérificateur ni test applicatif n’a été modifié ou exécuté. La vérification documentaire ne prouve pas à elle seule l’équivalence sémantique des règles migrées.

## Verdict humain

Verdict explicite du 11 décembre 2026 : « parfait validé ». Il autorise le commit local du lot présenté, avec le rattachement des conventions à `webapp` et le retrait du guide IA redondant.

```verdict-json
{
  "decision": "validé",
  "portee": "OPS-142 : autorisation de committer le lot présenté, sans verdict pour OPS-143 ni OPS-144.",
  "contenu": {
    "type": "sha256",
    "objet": "lot présenté, statuts, chemins et empreintes de contenu triés, avant inscription du verdict",
    "valeur": "69c0161058f2b1f78734c5220c63660e0c0dd9441aa87f8f6919516948cdfa73"
  }
}
```

### Verdict final de consolidation

Validé sans réserve par l’humain le 11 décembre 2026 pour le commit `7e05c70854264ac0581945f158002a4bd71e98d6`. La [demande DEM-040](../demand/DEM-040-organisation-controles.md#verdict-final) consigne la recette exécutée par l’humain sur `d95f9798bc0d752938d16f4f5370b2f7f1044735` et le périmètre du verdict global.

## Commits

Le commit initial de la carte est identifié par le scope `OPS-142` et la référence `Demande : DEM-040` dans son message.
