#!/usr/bin/env python3
"""Affiche le manuel des contrôles sans évaluer les Makefiles."""

from collections import Counter
import re
import sys
import textwrap

from check_presentation import META, ROOT

FAMILIES = (
    ('third-party-tests-', 'OUTILS TIERS'),
    ('conventions-tests-', 'CONVENTIONS DU PROJET'),
    ('internal-tests-', 'TESTS INTERNES'),
    ('runtime-tests-', 'CONTRÔLES RUNTIME'),
)
EXTRAS = (
    ('PARCOURS ET RAPPORTS DE DÉVELOPPEMENT', ('dev-playwright', 'dev-playwright-report')),
    ('PRÉPARATION ET FIXTURES', (
        'checks-image-prepare', 'checks-image-rebuild', 'demand-test-up', 'demand-test-status', 'demand-test-down',
    )),
    ('DIAGNOSTICS D’EXPLOITATION', (
        'dev-check-ssr', 'dev-check-dashboard-ssr', 'preprod-check', 'prod-check',
    )),
)
PREFIXES = tuple(prefix for prefix, _ in FAMILIES)
EXTRA_COMMANDS = {name for _, commands in EXTRAS for name in commands}
TARGET_RULE = re.compile(r'^ *(?P<targets>[a-z0-9-]+(?:[ \t]+[a-z0-9-]+)*)[ \t]*:(?!=)')
MAKE_INCLUDE = re.compile(r'^ *include[ \t]+(infra/make/[a-zA-Z0-9_-][a-zA-Z0-9._-]*)[ \t]*(?:#.*)?$')


def statements(text):
    """Conserve les déclarations statiques hors recettes et blocs define."""
    definitions = 0
    for line in re.sub(r'\\\n[ \t]*', ' ', text).splitlines():
        if line.startswith('\t'):
            continue
        words = line.split(maxsplit=1)
        if words and words[0] == 'define':
            definitions += 1
        elif definitions and words and words[0] == 'endef':
            definitions -= 1
        elif not definitions:
            yield line


def declared_targets(root):
    """Lit le Makefile racine et ses inclusions littérales de projet."""
    main = (root / 'Makefile').read_text(encoding='utf-8')
    includes = [
        match[1] for line in statements(main)
        if (match := MAKE_INCLUDE.fullmatch(line))
    ]
    sources = [main, *((root / path).read_text(encoding='utf-8') for path in includes)]
    return Counter(
        target
        for source in sources
        for line in statements(source)
        if (rule := TARGET_RULE.match(line))
        for target in rule['targets'].split()
    )


def validate_catalogue(declarations, metadata):
    visible = {
        name for name in declarations
        if (name.startswith(PREFIXES) or name in EXTRA_COMMANDS)
        and not (name.endswith('-check') and name[:-6] in declarations)
    }
    discrepancies = (
        ('Cibles absentes du catalogue', visible - metadata.keys()),
        ('Entrées sans cible publique', metadata.keys() - visible),
        ('Cibles déclarées plusieurs fois', {name for name in visible if declarations[name] != 1}),
    )
    errors = [f'{label} : {", ".join(sorted(names))}' for label, names in discrepancies if names]
    if errors:
        raise ValueError('\n'.join(errors))


def catalogue(root):
    validate_catalogue(declared_targets(root), META)
    sections = [
        (label, sorted(name for name in META if name.startswith(prefix)))
        for prefix, label in FAMILIES
    ] + list(EXTRAS)
    lines = [
        'CODEBASE INTEGRITY — MANUEL DES CONTRÔLES',
        'Ce manuel décrit les commandes sans exécuter de contrôle ni préparer d’environnement.',
        'Quand TARGET est indiqué, les cibles sont showcase-immobilier, client2-immobilier et dashboard',
        '(sauf cible imposée par la commande).',
    ]
    for label, commands in sections:
        if not commands:
            continue
        lines += ['', label]
        for name in commands:
            control = META[name]
            lines.append(f'  make {name} — {control.level}')
            lines.append(textwrap.fill(control.description, width=88, initial_indent='    ', subsequent_indent='    '))
            lines.append(textwrap.fill(
                f'Cible et prérequis : {control.requirements}',
                width=88,
                initial_indent='    ',
                subsequent_indent='    ',
            ))
    return '\n'.join(lines)


def main():
    try:
        print(catalogue(ROOT))
    except (OSError, UnicodeError, ValueError) as error:
        print(f'Catalogue indisponible : {error}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
