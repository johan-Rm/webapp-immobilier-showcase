#!/usr/bin/env python3
"""Lister les prévisualisations Docker publiées pour ce dépôt."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess

from demand_status import context


def docker(*args):
    return subprocess.check_output(['docker', *args], text=True, timeout=30)


def active_urls(root, worktrees, demand_filter):
    fingerprint = hashlib.sha256(str(root).encode()).hexdigest()[:8]
    current = re.compile(r'gd-(dem-[0-9]{3,})-(showcase-immobilier|dashboard)')
    legacy = re.compile(rf'showcase-{fingerprint}-(dem-[0-9]{{3,}})-(site|dashboard)')
    branches = {record['worktree']: record.get('branch', '') for record in worktrees}
    ids = docker('ps', '--filter', 'label=com.docker.compose.project',
                 '--filter', 'status=running', '--format', '{{.ID}}').splitlines()
    if not ids:
        return []

    details = docker('inspect', '--format',
                     '{{json .State.Running}} {{json .Config.Labels}} {{json .NetworkSettings.Ports}}',
                     *ids)
    projects = {}
    for line in details.splitlines():
        # Decode successive values without exposing container environment variables.
        running, rest = line.split(' ', 1)
        labels, end = json.JSONDecoder().raw_decode(rest)
        ports = json.loads(rest[end:])
        if running != 'true' or not labels:
            continue
        project = labels.get('com.docker.compose.project', '')
        match = current.fullmatch(project) or legacy.fullmatch(project)
        if not match or labels.get('com.docker.compose.oneoff') != 'False':
            continue
        demand, target = match[1].upper(), match[2]
        branch = branches.get(labels.get('com.docker.compose.project.working_dir'), '')
        if not re.fullmatch(rf'refs/heads/demands/{demand}-[a-z0-9]+(?:-[a-z0-9]+)*', branch):
            continue
        if not demand_filter or demand == demand_filter:
            services = projects.setdefault((demand, target, project), {})
            services[labels.get('com.docker.compose.service')] = labels, ports or {}

    entries = []
    for (demand, target, _), services in sorted(projects.items()):
        if 'nginx' not in services:
            continue
        labels, ports = services['nginx']
        published = {binding['HostPort'] for binding in ports.get('80/tcp') or []}
        if len(published) != 1:
            continue
        port, = published
        if target == 'dashboard':
            public_name, path, mode = 'dashboard', '/connexion', 'client'
        else:
            public_name, path = 'showcase-immobilier', '/fr'
            mode = labels.get('local.showcase.preview.mode')
            if mode not in ('client', 'ssr'):
                continue
        app_service = 'webapp-ssr' if mode == 'ssr' else 'webapp-localhost'
        if app_service in services:
            url = f'http://{public_name}.{demand.lower()}.localhost:{port}'
            entries.append((demand, public_name, mode, url + path))
    return entries


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--demand', type=str.upper, default='')
    args = parser.parse_args()
    if args.demand and not re.fullmatch(r'DEM-[0-9]{3,}', args.demand):
        parser.error('Identifiant attendu, par exemple DEM-043')
    try:
        root, worktrees = context(Path.cwd())
        entries = active_urls(root, worktrees, args.demand)
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        parser.exit(1, f'Inventaire des prévisualisations indisponible : {error}\n')

    for demand, target, mode, url in entries:
        print(f'{demand}  {target}  {mode}  {url}')
    if not entries:
        print('Aucune URL de demande active.')


if __name__ == '__main__':
    main()
