# Contrôle local des contributions

> Examiner la contribution et préparer la publication avec une cible explicite.

## Vérification de la contribution

L’agent examine le diff complet par rapport à la cible d’intégration vérifiée. Il identifie le rôle des changements, les conventions applicables et les contrôles associés, puis présente ses constats et limites à l’humain. Cette vérification ne contrôle pas les fichiers du dev-book et ne remplace pas le verdict humain.

## Publication et clôture d’un espace de demande

Après vérification de la cible distante, exécuter depuis la racine du dépôt
`make demand-publication-check DEMAND=DEM-NNN TARGET=<sha-cible> HEAD=<sha-candidat>`
pour vérifier l’identifiant, les commits fournis et l’existence d’un ancêtre commun. Cette commande ne valide pas la publication ; l’agent examine le diff et l’humain donne son verdict.

Après preuve du squash, la clôture reste distincte et nécessite une autorisation
explicite applicable. Vérifier l’inventaire et confirmer que l’espace a cessé
d’être utilisé. Une fois la clôture autorisée, depuis le dossier principal, exécuter
`make demand-release DEMAND=DEM-NNN TARGET=<sha-develop> SQUASH=<sha-intégré>`.
L’outil compare l’arbre attendu au commit intégré et refuse les espaces verrouillés, les changements ou fichiers locaux non identifiés et les ressources ambiguës. Il contrôle les ressources Docker de la demande même sans réservation enregistrée, archive sa tête, puis retire son worktree et sa branche. Docker inaccessible ou des ressources présentes sans réservation bloquent la clôture. Les ressources sans labels reconnus exigent un examen séparé. Le seul fichier ignoré autorisé est le `.env` de ce worktree ; ceux du principal et des autres worktrees sont préservés. Un volume ou un autre fichier local bloque la clôture. Vérifier au préalable que personne n’utilise cet espace : la propreté Git ne le démontre pas.
