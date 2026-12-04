#!/usr/bin/env python3
"""Lire les informations Git communes aux espaces de travail."""
from pathlib import Path as _Path
import sys as _sys
_common = _Path(__file__).resolve().parent
if not (_common / 'bootstrap.py').is_file():
    _common = next((p / 'codebase-integrity/commun' for p in _Path(__file__).resolve().parents if (p / 'codebase-integrity/commun').is_dir()), _common)
_sys.path.insert(0, str(_common))
from bootstrap import REPO_ROOT, configure_imports
configure_imports()

from pathlib import Path
import subprocess


def git(root, *args):
    result = subprocess.run(['git', '-C', str(root), *args], text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if result.returncode:
        raise ValueError(result.stderr.strip() or 'Git a échoué')
    return result.stdout.strip()


def context(cwd):
    common = Path(git(cwd, 'rev-parse', '--path-format=absolute', '--git-common-dir'))
    if common.name != '.git' or git(cwd, 'rev-parse', '--is-bare-repository') != 'false':
        raise ValueError('Un dépôt principal non bare avec un dossier .git est requis')
    root = common.parent.resolve()
    git(root, 'rev-parse', '--verify', 'HEAD')
    records = []
    # Le mode -z protège les chemins contenant espaces ou retours à la ligne.
    raw = subprocess.check_output(['git', '-C', str(root), 'worktree', 'list', '--porcelain', '-z'])
    record = {}
    for field in raw.decode().split('\0'):
        if not field:
            if record:
                records.append(record)
                record = {}
            continue
        key, _, value = field.partition(' ')
        record[key] = value
    if record:
        records.append(record)
    return root, records
