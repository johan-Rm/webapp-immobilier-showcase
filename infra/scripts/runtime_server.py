"""Partager les fixtures manuelles ou borner leur durée à un seul contrôle."""
import fcntl
import http.client
import json
import os
from pathlib import Path
import re
import secrets
import signal
import subprocess
import sys
import time

from demand_delivery import docker
from demand_environment import available, identity, legacy_prefix, reserve
from demand_worktree import git

TREE = Path.cwd()
OWNER = 'local.gd.runtime.owner'


def inspect_server(name, target):
    ids = docker('ps', '-aq', '--filter', f'name=^/{re.escape(name)}$')
    if not ids:
        return None
    item, = json.loads(docker('inspect', ids))
    config = item['Config']
    labels = config.get('Labels') or {}
    if (item['Name'] != '/' + name or not item['HostConfig']['AutoRemove']
            or labels.get('com.docker.compose.project.working_dir') != str(TREE)
            or labels.get('com.docker.compose.service') != 'app-test'
            or labels.get('com.docker.compose.oneoff', '').lower() != 'true'
            or 'GD_TARGET=' + target not in (config.get('Env') or [])):
        raise ValueError(f'{name} : conteneur étranger ou ambigu, conservé')
    return item


def ready(item, port, target):
    if not item['State']['Running'] or f'WEBAPP_TEST_PORT={port}' not in item['Config']['Env']:
        return False
    if f'Environnement de test prêt : http://127.0.0.1:{port}' not in docker('logs', item['Id']):
        return False
    connection = http.client.HTTPConnection('127.0.0.1', port, timeout=2)
    try:
        connection.request('GET', {'dashboard': '/connexion', 'showcase-immobilier': '/fr'}.get(target, '/'))
        return connection.getresponse().status == 200
    except (OSError, http.client.HTTPException):
        return False
    finally:
        connection.close()


def control(action, url):
    return subprocess.call([sys.executable, '-B', 'codebase-integrity/commun/check_presentation.py',
                            action, '--', 'make', '--no-print-directory', '_output-' + action],
                           env=dict(os.environ, WEBAPP_BASE_URL=url))


def run(action):
    target = os.environ.get('GD_TARGET') or 'showcase-immobilier'
    if target not in ('showcase-immobilier', 'dashboard', 'client2-immobilier'):
        raise ValueError('Cible de test inconnue')
    automatic = action.startswith('runtime-tests-')
    if automatic and os.environ.get('WEBAPP_BASE_URL'):
        return control(action, os.environ['WEBAPP_BASE_URL'])
    scope = 'local'
    legacy = [TREE.name + '-checks-fixture-' + target]
    if git(TREE, 'branch', '--show-current').startswith('demands/'):
        root, _, demand = identity(TREE)
        scope = demand.lower()
        port = reserve(TREE)['ports'][4]
        legacy.append(legacy_prefix(root, demand) + 'test')
    else:
        port = int(os.environ.get('WEBAPP_TEST_PORT', 19856))
    name = f'gd-{scope}-{target}-runtime-server'
    url = f'http://127.0.0.1:{port}'
    folder = TREE / 'webapp/.tmp/quality'
    folder.mkdir(parents=True, exist_ok=True)
    with (folder / 'runtime.lock').open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise ValueError('Un contrôle runtime est déjà en cours dans ce worktree') from None
        item = inspect_server(name, target)
        if not item:
            for old in legacy:
                item = inspect_server(old, target)
                if item:
                    break
        if action == 'demand-test-down':
            if item:
                docker('stop', '--timeout', '15', item['Id'])
            else:
                print('Serveur absent')
            return 0
        if item:
            if not ready(item, port, target):
                raise ValueError('Serveur non prêt ou ancien port : vérifier demand-test-down')
            print(f'Serveur partagé conservé : {url}', flush=True)
            return control(action, url) if automatic else 0
        if action == 'demand-test-status':
            raise ValueError(f'Serveur absent : {name}')
        if not 1024 <= port <= 65535 or not available([port]):
            raise ValueError(f'Port indisponible : {port}. Aucun serveur lancé.')
        return start(action, lock, name, target, port, url)


def start(action, lock, name, target, port, url):
    automatic = action.startswith('runtime-tests-')
    make = ['make', '--no-print-directory']
    subprocess.run(make + ['checks-image-rebuild' if automatic else 'checks-image-prepare'], check=True)
    token = secrets.token_hex(16)
    try:
        # Ne pas interrompre Compose entre la création et l’identification du conteneur.
        signals = {signal.SIGINT, signal.SIGTERM}
        previous = signal.pthread_sigmask(signal.SIG_BLOCK, signals)
        try:
            subprocess.run(make + ['_lane-test-up', 'CHECKS_FIXTURE_NAME=' + name,
                                   f'WEBAPP_TEST_PORT={port}', f'FIXTURE_OWNER={token}'],
                           check=True, timeout=60)
        finally:
            signal.pthread_sigmask(signal.SIG_SETMASK, previous)
        for _ in range(300):
            item = inspect_server(name, target)
            if not item or item['Config']['Labels'].get(OWNER) != token:
                raise ValueError(f'Échec SSR : consulter webapp/.tmp/quality/browser-fixture-build-{target}.log')
            if ready(item, port, target):
                break
            time.sleep(1)
        else:
            raise ValueError('Délai de démarrage SSR dépassé')
        print(f'Environnement de test prêt : {url}', flush=True)
        if automatic:
            return control(action, url)
        fcntl.flock(lock, fcntl.LOCK_UN)
        code = int(subprocess.check_output(['docker', 'wait', item['Id']], text=True))
        # Après wait, Docker supprime lui-même le conteneur --rm.
        token = None
        return 0 if code in (137, 143) else code
    finally:
        signal.signal(signal.SIGINT, signal.SIG_IGN)
        signal.signal(signal.SIGTERM, signal.SIG_IGN)
        current = inspect_server(name, target) if token else None
        if current and current['State']['Running'] and current['Config']['Labels'].get(OWNER) == token:
            docker('stop', '--timeout', '15', current['Id'])


if __name__ == '__main__':
    signal.signal(signal.SIGTERM, signal.default_int_handler)
    try:
        sys.exit(run(sys.argv[1]))
    except KeyboardInterrupt:
        sys.exit(130)
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        sys.exit(f'Erreur runtime : {error}')
