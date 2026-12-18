"""Autoriser les changements protégés à partir des objets Git de la contribution."""
import argparse
import os
import re
import subprocess
import sys


def git(*args):
    return subprocess.check_output(['git', *args])


def protected(path):
    return path == b'AGENTS.md' or any(
        path == root or path.startswith(root + b'/')
        for root in (b'codebase-integrity', b'.github/agents')
    )


def field(document, name):
    values = re.findall(rf'(?m)^-[ \t]+{name}[ \t]*:[ \t]*(.*)$', document)
    if len(values) != 1:
        raise ValueError(f'{name} absent ou ambigu')
    value = values[0].strip()
    return value[1:-1] if value.startswith('`') and value.endswith('`') else value


def trace(message):
    if os.environ.get('VERBOSE') == '1':
        print(message, flush=True)


def authorize(head, branch):
    match = re.fullmatch(r'demands/(DEM-[0-9]{3})-[a-z0-9]+(?:-[a-z0-9]+)*', branch)
    if not match:
        raise ValueError('branche de demande invalide')
    identity = match[1]
    entries = git('ls-tree', '-z', head, '--', 'dev-book/demand/').split(b'\0')
    candidates = []
    for entry in filter(None, entries):
        metadata, path = entry.split(b'\t', 1)
        if path.startswith(f'dev-book/demand/{identity}-'.encode()) and path.endswith(b'.md'):
            candidates.append(metadata.split())
    if len(candidates) != 1:
        raise ValueError(f'{identity} : demande absente ou ambiguë')
    mode, kind, oid = candidates[0]
    if kind != b'blob' or mode not in (b'100644', b'100755'):
        raise ValueError('fichier de demande invalide')
    document = git('cat-file', 'blob', oid).decode()
    if not re.match(rf'# {identity}\b', document):
        raise ValueError('identifiant de demande incohérent')
    if field(document, 'Branche') != branch:
        raise ValueError('branche déclarée incohérente')
    trace(f'Demande identifiée : {identity}')
    kind = field(document, 'Type')
    trace(f'Type déclaré : {kind!r}')
    if kind != 'consolidation':
        raise ValueError('Type : consolidation requis')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--base', default='develop')
    parser.add_argument('--head', default='HEAD')
    parser.add_argument('--branch')
    args = parser.parse_args()
    verbose = os.environ.get('VERBOSE') == '1'
    paths = []
    try:
        head = git('rev-parse', '--verify', args.head + '^{commit}').strip().decode()
        branch = args.branch if args.branch is not None else git('branch', '--show-current').decode().strip()
        if verbose:
            trace(f'Source : {branch or "HEAD détachée"} → cible : {args.base}')
            trace('Seuls les changements commités sont pris en compte.')
            count = git('rev-list', '--count', f'{args.base}..{head}', '--').decode().strip()
            trace(f'Commits analysés : {count}')
        diff = git('diff', '--no-renames', '--name-only', '-z', f'{args.base}...{head}', '--')
        files = diff.split(b'\0')[:-1]
        paths = [os.fsdecode(path) for path in files if protected(path)]
        trace(f'Fichiers modifiés : {len(files)} (renommage compté comme suppression et ajout)')
        trace(f'Chemins protégés : {len(paths)}')
        if paths:
            for path in paths:
                trace(f'  {path!r}')
            authorize(head, branch)
            trace('Autorisation : consolidation liée à la branche source.')
        else:
            trace('Aucun chemin protégé modifié : lecture de la demande inutile.')
    except (ValueError, subprocess.CalledProcessError, OSError) as error:
        print(f'Protection de l’intégrité : contribution refusée — {error}', file=sys.stderr)
        if not verbose:
            for path in paths:
                print(f'  {path!r}', file=sys.stderr)
        return 1
    print(f'Protection de l’intégrité : {len(paths)} chemin(s) protégé(s), contribution autorisée.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
