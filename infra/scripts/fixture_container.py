"""Préserver les autres ressources lors de la préparation des fixtures."""
import json
import subprocess


def prepare_test_container(tree, name):
    """Réparer uniquement une précédente exécution jetable de cette couche."""
    fields = '{{json .State}}|{{json .HostConfig.AutoRemove}}|{{json .Config.Labels}}'
    result = subprocess.run(['docker', 'inspect', '--format', fields, name],
                            capture_output=True, text=True)
    if result.returncode:
        diagnostic = result.stderr.strip()
        if 'no such object' in diagnostic.casefold() or 'no such container' in diagnostic.casefold():
            return False
        raise ValueError('État Docker inaccessible ; aucun conteneur modifié : ' + diagnostic[:500])
    state, automatic, labels = map(json.loads, result.stdout.strip().split('|', 2))
    if (not automatic or labels.get('com.docker.compose.service') not in ('app-test', 'verify')
            or labels.get('com.docker.compose.oneoff', '').lower() != 'true'
            or labels.get('com.docker.compose.project.working_dir') != str(tree)):
        raise ValueError('Nom occupé par un conteneur étranger ; conservé')
    if state['Status'] == 'running':
        print('INFO — Serveur de test déjà actif ; conservé. '
              'Consulter les journaux du conteneur pour son état de préparation.', flush=True)
        return True
    if state['Status'] not in ('created', 'exited', 'dead'):
        raise ValueError('Conteneur de test en transition ou suspendu ; conservé')
    # Sans force ni suppression de volume : un démarrage concurrent fait refuser rm.
    removed = subprocess.run(['docker', 'rm', name], capture_output=True, text=True)
    if removed.returncode:
        raise ValueError('Conteneur non supprimé ; état à revérifier, aucune suppression forcée')
    print('INFO — Ancien conteneur de test incomplet ou arrêté supprimé ; relance.', flush=True)
    return False
