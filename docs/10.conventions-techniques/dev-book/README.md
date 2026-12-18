# Dev-book

## Rôle et responsabilités

- Conserver les besoins, leur contexte et les décisions de cadrage dans `demand`.
- Consigner les tâches, leur affectation, leurs critères d’acceptation, leurs preuves de vérification et leurs verdicts humains dans `tasks`.
- Consigner les opérations exceptionnelles après livraison, leur état d’exécution et leurs preuves dans `runbooks`.
- Rassembler les ressources d’appui à la réalisation et à la vérification dans `resources`.

## Conventions techniques

### Structure de la racine

Le dev-book contient exactement quatre sous-dossiers : `demand`, `tasks`, `runbooks` et `resources`. Sa seule autre entrée est le lien symbolique `README.md` existant.

### Périmètre des runbooks

Chaque runbook est propre à une seule livraison. Aucune procédure générique n’est admise.

### Absence de contrôle

Les fichiers du dev-book ne font l'objet d'aucun contrôle de conformité documentaire. Leurs métadonnées peuvent toutefois être utilisées pour déterminer les autorisations associées à une demande.
