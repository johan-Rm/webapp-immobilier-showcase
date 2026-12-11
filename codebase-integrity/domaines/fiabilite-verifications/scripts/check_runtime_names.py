#!/usr/bin/env python3
"""Vérifie les noms publics runtime dans les références actives identifiées."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[4]
CURRENT = ('runtime-tests-browser', 'runtime-tests-load', 'runtime-tests-lighthouse')
OBSOLETE = ('internal-tests-browser', 'internal-tests-load', 'third-party-tests-lighthouse', 'test-browser', 'load-check', 'lighthouse-check')
CATALOGUE = 'codebase-integrity/commun/check_catalog.py'
REQUIRED = {
    'Makefile': (),
    'infra/make/Makefile.ai-development-engineering': (CATALOGUE,),
    CATALOGUE: (),
    'infra/make/Makefile.dev': CURRENT,
    'codebase-integrity/commun/check_presentation.py': CURRENT,
    'TEST.md': CURRENT,
}


def has_name(content, name):
    return re.search(r'(?<![\w-])' + re.escape(name) + r'(?![\w-])', content) is not None


def inspect(root):
    errors = []
    for name, required_names in REQUIRED.items():
        path = root / name
        try:
            content = path.read_text(encoding='utf-8')
        except OSError:
            errors.append(f'Fichier actif absent : {name}')
            continue
        if name == 'Makefile':
            help_recipe = re.search(r'^help:[^\n]*\n((?:\t[^\n]*\n?|\n)*)', content, re.MULTILINE)
            if not help_recipe or not has_name(help_recipe[1], 'make codebase-integrity'):
                errors.append('Renvoi vers make codebase-integrity absent de la cible help du Makefile')
        for old in OBSOLETE:
            if has_name(content, old):
                errors.append(f'Ancien nom {old} dans {name}')
        for required in required_names:
            if not has_name(content, required):
                errors.append(f'Référence {required} absente de {name}')
    return errors


def main():
    errors = inspect(ROOT)
    for error in errors:
        print(error, file=sys.stderr)
    if errors:
        return 1
    print('Noms runtime conformes dans les références actives contrôlées.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
