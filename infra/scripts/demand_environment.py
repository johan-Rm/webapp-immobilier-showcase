#!/usr/bin/env python3
"""Réserver une identité locale stable pour les environnements d'une demande."""
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import socket
import tempfile

from demand_worktree import context, git
from environment import inside

PORT_FIRST = 22000
PORT_LAST = 39999
PORTS_PER_DEMAND = 5


def identity(cwd):
    root, records = context(cwd)
    tree = Path(git(cwd, 'rev-parse', '--show-toplevel')).resolve()
    branch = git(tree, 'branch', '--show-current')
    match = re.fullmatch(r'demands/(DEM-[0-9]{3,})-[a-z0-9]+(?:-[a-z0-9]+)*', branch)
    if not match or not any(Path(record['worktree']).resolve() == tree and
                            record.get('branch') == 'refs/heads/' + branch for record in records):
        raise ValueError('Worktree de demande descriptive requis')
    return root, tree, match[1]


def available(ports):
    sockets = []
    try:
        for port in ports:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sockets.append(sock)
            # Autoriser les connexions terminées (TIME_WAIT), jamais un autre écouteur.
            sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            sock.bind(('127.0.0.1', port))
            sock.listen()
        return True
    except OSError:
        return False
    finally:
        for sock in sockets:
            sock.close()


def legacy_prefix(root, demand):
    fingerprint = hashlib.sha256(str(root).encode()).hexdigest()[:8]
    return f'showcase-{fingerprint}-{demand.lower()}-'


def projects(root, demand):
    return [legacy_prefix(root, demand) + key for key in ('site', 'dashboard', 'test')] + [
        f'gd-{demand.lower()}-{target}' for target in ('showcase-immobilier', 'dashboard')]


def assert_runtime_absent(demand):
    from demand_delivery import docker
    pattern = f'name=^/gd-{demand.lower()}-.*-runtime-server$'
    if docker('ps', '-aq', '--filter', pattern):
        raise ValueError('Serveur de test présent : vérifier sa cible et utiliser demand-test-down')


def assert_rebind_safe(root, demand, old_path, tree):
    """Refuser les ressources ou identités qu'on ne peut attribuer sûrement."""
    from demand_delivery import docker
    _, records = context(tree)
    matches = [r for r in records if re.fullmatch(
        r'refs/heads/demands/' + re.escape(demand) + r'(?:-[a-z0-9]+(?:-[a-z0-9]+)*)?',
        r.get('branch', ''))]
    old = Path(old_path)
    allowed = (root / 'worktree', root.parent / (root.name + '.worktrees'))
    if (len(matches) != 1 or matches[0].get('worktree') != str(tree)
            or 'locked' in matches[0] or 'prunable' in matches[0]
            or tree.parent not in allowed or old.parent not in allowed
            or old.name != tree.name or old.parent.is_symlink() or old.is_symlink()
            or tree.parent.is_symlink() or tree.is_symlink()
            or old.exists() or any(r.get('worktree') == str(old) for r in records)):
        raise ValueError('Ancien ou nouveau worktree ambigu ; correction refusée')
    for project in projects(root, demand):
        filters = ['--filter', 'label=com.docker.compose.project=' + project]
        ids = docker('ps', '-aq', *filters).splitlines()
        if ids:
            for item in json.loads(docker('inspect', *ids)):
                labels = item.get('Config', {}).get('Labels') or {}
                if (labels.get('com.docker.compose.project') != project
                        or labels.get('com.docker.compose.project.working_dir') != str(tree)):
                    raise ValueError('Conteneur lié à un autre chemin ou ambigu ; correction refusée')
        if docker('network', 'ls', '-q', *filters):
            raise ValueError('Réseau de la demande présent ; correction refusée')

    assert_runtime_absent(demand)


def reserve(cwd, rebind=False):
    root, tree, demand = identity(cwd)
    registry = root / '.git' / 'aide-demand-environments.json'
    lockfile = root / '.git' / 'aide-demand-environments.lock'
    flags = os.O_CREAT | os.O_RDWR | os.O_NOFOLLOW
    with os.fdopen(os.open(lockfile, flags, 0o600), 'r+') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if registry.is_symlink():
            raise ValueError('Registre symbolique refusé')
        data = json.loads(registry.read_text()) if registry.exists() else {}
        if not isinstance(data, dict):
            raise ValueError('Registre invalide')
        for key, item in data.items():
            if (not re.fullmatch(r'DEM-[0-9]{3,}', key) or not isinstance(item, dict)
                    or not isinstance(item.get('ports'), list) or len(item['ports']) != PORTS_PER_DEMAND
                    or any(type(port) is not int or not PORT_FIRST <= port <= PORT_LAST
                           for port in item['ports']) or not isinstance(item.get('worktree'), str)
                    or item.get('host_suffix') != key.lower() + '.localhost'):
                raise ValueError('Registre invalide')
        allocated = [port for item in data.values() for port in item['ports']]
        if len(allocated) != len(set(allocated)):
            raise ValueError('Ports dupliqués dans le registre')
        if demand in data:
            if data[demand]['worktree'] == str(tree):
                return data[demand]
            if not rebind:
                raise ValueError('Identifiant déjà affecté à un autre worktree')
            old_path = data[demand]['worktree']
            assert_rebind_safe(root, demand, old_path, tree)
            data[demand]['worktree'] = str(tree)
            entry = data[demand]
        elif rebind:
            raise ValueError('Aucune réservation existante à corriger')
        else:
            entry = None
        if entry is not None:
            descriptor, name = tempfile.mkstemp(prefix='.aide-env-', dir=registry.parent)
            try:
                with os.fdopen(descriptor, 'w') as output:
                    json.dump(data, output, sort_keys=True, indent=2)
                    output.write('\n')
                    output.flush()
                    os.fsync(output.fileno())
                os.replace(name, registry)
            finally:
                if os.path.exists(name):
                    os.unlink(name)
            return entry
        occupied = set(allocated)
        for first in range(PORT_FIRST, PORT_LAST - PORTS_PER_DEMAND + 2, PORTS_PER_DEMAND):
            ports = list(range(first, first + PORTS_PER_DEMAND))
            if not occupied.intersection(ports) and available(ports):
                break
        else:
            raise ValueError('Aucun groupe de ports disponible')
        entry = {'worktree': str(tree), 'ports': ports,
                 'host_suffix': demand.lower() + '.localhost'}
        data[demand] = entry
        descriptor, name = tempfile.mkstemp(prefix='.aide-env-', dir=registry.parent)
        try:
            with os.fdopen(descriptor, 'w') as output:
                json.dump(data, output, sort_keys=True, indent=2)
                output.write('\n')
                output.flush()
                os.fsync(output.fileno())
            os.replace(name, registry)
        finally:
            if os.path.exists(name):
                os.unlink(name)
        return entry


def prepare(cwd):
    """Préparer un fichier privé sans recopier les secrets d'un autre environnement."""
    import secrets
    root, tree, demand = identity(cwd)
    entry = reserve(tree)
    env_path = inside(tree, 'webapp/.env')
    directories = [inside(tree, path) for path in ('webapp/.nuxt', 'webapp/.output',
                   'webapp/.tmp/dashboard-cache', 'webapp/.data/dashboard/saas-sessions',
                   'webapp/.data/dashboard/saas-publication')]
    if env_path.is_symlink():
        raise ValueError('Fichier environnement symbolique refusé')
    if env_path.exists():
        for directory in directories:
            directory.mkdir(parents=True, exist_ok=True)
        return env_path
    source = tree / 'webapp/.env.example'
    template = source.read_text()
    project = 'showcase-' + demand.lower()
    replacements = {
        'COMPOSE_PROJECT_NAME': project, 'APP_STACK_NETWORK_NAME': project.replace('-', '_'),
        'EDGE_ALIAS': project, 'DOCKER_UID': str(os.getuid()), 'DOCKER_GID': str(os.getgid()),
        'WEBAPP_DEV_PORT': str(entry['ports'][0]), 'PUBLIC_PORT': str(entry['ports'][1]),
        'PUBLIC_HOST': 'showcase-immobilier.' + entry['host_suffix'],
        'SITE_URL': 'http://showcase-immobilier.' + entry['host_suffix'] + ':' + str(entry['ports'][1]),
        'NUXT_SESSION_PASSWORD': secrets.token_hex(32),
        'SYMFONY_API_URL': '', 'SYMFONY_PROJECT_ID': '',
        'SYMFONY_SERVICE_EMAIL': '', 'SYMFONY_SERVICE_PASSWORD': '',
    }
    for key, value in replacements.items():
        pattern = re.compile(r'^' + key + r'=.*$', re.M)
        template, count = pattern.subn(lambda _: key + '=' + value, template)
        if count == 0:
            template += '\n' + key + '=' + value + '\n'
        elif count != 1:
            raise ValueError('Variable dupliquée dans le modèle : ' + key)
    with os.fdopen(os.open(env_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY | os.O_NOFOLLOW, 0o600), 'w') as output:
        output.write(template)
    for directory in directories:
        directory.mkdir(parents=True, exist_ok=True)
    return env_path


def project_present(tree, project):
    from demand_delivery import docker
    filters = ['--filter', 'label=com.docker.compose.project=' + project]
    ids = docker('ps', '-aq', *filters).splitlines()
    if ids:
        for item in json.loads(docker('inspect', *ids)):
            if item['Config']['Labels'].get('com.docker.compose.project.working_dir') != str(tree):
                raise ValueError('Projet Docker occupé par un autre worktree')
    networks = docker('network', 'ls', '-q', *filters).splitlines()
    if networks and project.startswith('gd-'):
        for network in json.loads(docker('network', 'inspect', *networks)):
            if network['Labels'].get('local.gd.worktree') != str(tree):
                raise ValueError('Réseau Docker étranger ou ambigu')
    return bool(ids or networks)


def compose_run(command, tree, variables):
    import subprocess
    return subprocess.run(command, cwd=tree, env=variables).returncode


def run(cwd, action, target, mode='client'):
    """Piloter uniquement le projet Compose de la demande et de la cible."""
    if target not in ('showcase-immobilier', 'dashboard'):
        raise ValueError('Cible attendue : showcase-immobilier ou dashboard')
    if action not in ('setup', 'up', 'down', 'logs'):
        raise ValueError('Action inconnue')
    if mode not in ('client', 'ssr') or (mode == 'ssr' and target != 'showcase-immobilier'):
        raise ValueError('Le mode SSR est réservé à Showcase Immobilier')
    root, tree, demand = identity(cwd)
    project = f'gd-{demand.lower()}-{target}'
    old = legacy_prefix(root, demand) + ('site' if target == 'showcase-immobilier' else target)
    if project_present(tree, old):
        if action not in ('down', 'logs'):
            raise ValueError('Ancienne prévisualisation : lancer demand-down avant migration')
        project = old
    else:
        project_present(tree, project)
    env_path = tree / 'webapp/.env'
    if action in ('down', 'logs') and not env_path.is_file():
        raise ValueError('Environnement absent ; aucune action effectuée')
    env_path = prepare(tree)
    entry = reserve(tree)
    ports = entry['ports']
    dashboard = target == 'dashboard'
    host = ('dashboard.' if dashboard else 'showcase-immobilier.') + entry['host_suffix']
    public_port = str(ports[3] if dashboard else ports[1])
    url = 'http://' + host + ':' + public_port
    variables = dict(os.environ, GD_TARGET='dashboard' if dashboard else 'showcase-immobilier',
                     WEBAPP_DEV_PORT=str(ports[2] if dashboard else ports[0]),
                     PUBLIC_PORT=public_port, DASHBOARD_HOST=host, DEMAND_SITE_URL=url,
                     COMPOSE_PROJECT_NAME=project, DEV_COMPOSE_ROOT=str(tree), DEMAND_ID=demand, DEMAND_MODE=mode)
    if not dashboard:
        variables['DEMAND_MEDIA_DIR'] = str(root / 'webapp/sites/showcase-immobilier/public/images')
    compose_file = ('infra/docker/docker-compose.dashboard-dev.yml' if dashboard
                    else 'infra/docker/docker-compose.demand-dev.yml')
    command = ['docker', 'compose', '--project-name', project,
               '--project-directory', str(tree), '--env-file', str(env_path), '-f', compose_file]
    if not dashboard:
        command += ['--profile', 'ssr']
        if action == 'up':
            service, previous = ('webapp-ssr', 'webapp-localhost') if mode == 'ssr' else (
                'webapp-localhost', 'webapp-ssr'
            )
            result = compose_run(command + ['up', '--build', '--wait', service], tree, variables)
            if result:
                return result
            result = compose_run(command + ['stop', previous], tree, variables)
            if result:
                return result
            # Reload the upstream address even when an app restarts in the same mode.
            result = compose_run(command + ['up', '-d', '--no-deps', '--force-recreate', 'nginx'], tree, variables)
            if not result:
                print(f'Prévisualisation {demand} · showcase-immobilier · {mode} : {url}', flush=True)
            return result
    actions = {'setup': ['run', '--rm', '--no-deps', 'webapp-localhost', 'bun', 'run', 'setup:local'],
               'up': ['up', '-d', 'webapp-localhost', 'nginx'], 'down': ['down'],
               'logs': ['logs', '-f', '--tail', '200']}
    print('Environnement : ' + url, flush=True)
    return compose_run(command + actions[action], tree, variables)


def main():
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['prepare', 'rebind', 'setup', 'up', 'down', 'logs'])
    parser.add_argument('--target', choices=['showcase-immobilier', 'dashboard'], default='showcase-immobilier')
    parser.add_argument('--mode', choices=['client', 'ssr'], default='client')
    args = parser.parse_args()
    try:
        if args.action == 'rebind':
            print('Registre corrigé : ' + str(reserve(Path.cwd(), rebind=True)['worktree']))
            return 0
        if args.action == 'prepare':
            print(prepare(Path.cwd()))
            return 0
        return run(Path.cwd(), args.action, args.target, args.mode)
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as error:
        print('Erreur : ' + str(error), file=__import__('sys').stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
