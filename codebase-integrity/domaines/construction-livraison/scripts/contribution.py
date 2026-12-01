#!/usr/bin/env python3
"""Charger la règle intégrée, ou le contenu explicitement approuvé pour amorcer DEM-001."""
import argparse
from pathlib import Path
import re
import subprocess
import sys
import tempfile

REPO_ROOT = next((p for p in Path(__file__).resolve().parents if (p / 'codebase-integrity').is_dir()), Path.cwd())
MODULE_PATHS = {'check_contributions.py': 'codebase-integrity/domaines/construction-livraison/scripts/check_contributions.py', 'check_commits.py': 'codebase-integrity/domaines/construction-livraison/scripts/check_commits.py', 'check_demands.py': 'codebase-integrity/domaines/construction-livraison/scripts/check_demands.py', 'check_docs.py': 'codebase-integrity/domaines/fiabilite-verifications/scripts/check_docs.py', 'bootstrap.py': 'codebase-integrity/commun/bootstrap.py'}
MODULES = tuple(MODULE_PATHS)
BOOTSTRAP_BASE = 'c365b4a6059c915ff639ffface5fa01c29fd6b3c'


def run(repo, base, head, approved_sha=None):
    def git(*args):
        return subprocess.run(['git', '-C', str(repo), *args], check=True, capture_output=True).stdout
    base = git('rev-parse', '--verify', '--end-of-options', base + '^{commit}').decode().strip()
    head = git('rev-parse', '--verify', '--end-of-options', head + '^{commit}').decode().strip()
    policy = base
    bootstrap_args = []
    source = 'codebase-integrity/domaines/construction-livraison/scripts/check_contributions.py'
    if not git('ls-tree', base, '--', source).strip():
        if not approved_sha:
            raise ValueError('vérificateur de base absent ; amorçage requis : approbation explicite manquante')
        if not re.fullmatch(r'[0-9a-f]{40}', approved_sha):
            raise ValueError('approbation attendue : SHA complet de commit, sans nom de branche')
        if base != BOOTSTRAP_BASE:
            raise ValueError('amorçage limité à la base initiale de DEM-001')
        policy = git('rev-parse', '--verify', '--end-of-options', approved_sha + '^{commit}').decode().strip()
        if git('rev-parse', policy + '^{tree}') != git('rev-parse', head + '^{tree}'):
            raise ValueError('contenu candidat différent du commit explicitement approuvé')
        bootstrap_args = ['--demand', 'DEM-001']
        print(f'Amorçage DEM-001 : contenu approuvé {policy}, sans désactivation des contrôles.', flush=True)
    with tempfile.TemporaryDirectory(prefix='contribution-policy-') as folder:
        for name in MODULES:
            source = MODULE_PATHS[name]
            metadata = git('ls-tree', policy, '--', source).decode().split()
            if not metadata or metadata[0] not in ('100644', '100755'):
                raise ValueError(f'vérificateur de base absent ou non régulier : {source} ; amorçage requis')
            (Path(folder) / name).write_bytes(git('cat-file', 'blob', metadata[2]))
        # -I exclut PYTHONPATH et le dossier courant ; seul le dossier extrait est ajouté.
        bootstrap = 'import runpy,sys; sys.path.insert(0,sys.argv[1]); sys.argv=sys.argv[2:]; runpy.run_path(sys.argv[0],run_name="__main__")'
        return subprocess.run([sys.executable, '-I', '-B', '-c', bootstrap, folder,
                               str(Path(folder) / MODULES[0]), '--repo', str(repo),
                               '--base', base, '--head', head, *bootstrap_args], cwd=folder, check=True)


def run_transition(repo, base, head, policy):
    if not re.fullmatch(r'[0-9a-f]{40}', policy):
        raise ValueError('transition : SHA complet du commit de contrôle requis')
    def git(*args):
        return subprocess.run(['git', '-C', str(repo), *args], check=True, capture_output=True).stdout.decode().strip()
    base = git('rev-parse', '--verify', '--end-of-options', base + '^{commit}')
    head = git('rev-parse', '--verify', '--end-of-options', head + '^{commit}')
    policy = git('rev-parse', '--verify', '--end-of-options', policy + '^{commit}')
    if len({base, policy, head}) != 3:
        raise ValueError('transition : les deux plages doivent être non vides')
    for parent, child in ((base, policy), (policy, head)):
        subprocess.run(['git', '-C', str(repo), 'merge-base', '--is-ancestor', parent, child],
                       check=True, capture_output=True)
    for sha in git('rev-list', f'{base}..{head}').splitlines():
        message = git('show', '-s', '--format=%B', sha)
        if not re.search(r'^Demande : DEM-032$', message, re.M):
            raise ValueError('transition réservée aux commits de DEM-032')
    paths = git('diff-tree', '--no-commit-id', '--name-only', '-r', policy).splitlines()
    if MODULE_PATHS['check_contributions.py'] not in paths:
        raise ValueError('transition : le commit indiqué doit modifier le contrôle de contribution')
    print(f'Transition DEM-032 : {base}..{policy} avec la base, '
          f'puis {policy}..{head} avec le contrôle intermédiaire à examiner.', flush=True)
    run(repo, base, policy)
    run(repo, policy, head)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, default=REPO_ROOT)
    parser.add_argument('--base', required=True)
    parser.add_argument('--head', default='HEAD')
    parser.add_argument('--bootstrap-policy-sha', default=None,
                        help='commit explicitement approuvé, réservé au premier amorçage de DEM-001')
    parser.add_argument('--transition-policy-sha', default=None,
                        help='SHA complet du commit de contrôle pour une vérification en deux plages')
    args = parser.parse_args(argv)
    try:
        if args.transition_policy_sha:
            if args.bootstrap_policy_sha:
                raise ValueError('transition et amorçage ne peuvent être combinés')
            run_transition(args.repo.resolve(), args.base, args.head, args.transition_policy_sha)
        else:
            run(args.repo.resolve(), args.base, args.head, args.bootstrap_policy_sha)
        return 0
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(f'Contrôle de contribution impossible : {exc}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
