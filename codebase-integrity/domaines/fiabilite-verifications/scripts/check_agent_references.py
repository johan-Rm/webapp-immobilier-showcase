#!/usr/bin/env python3
"""Vérifie les références documentaires et la configuration du rappel Codex."""
import json
from pathlib import Path, PurePosixPath
import sys
import tomllib

ROOT = Path(__file__).resolve().parents[4]
AGENTS = ('.github/agents/development.agent.md', '.github/agents/consolidation.agent.md')


def check(root: Path, home: Path):
    errors, warnings = [], []
    try:
        data = tomllib.loads((root / '.codex/config.toml').read_text(encoding='utf-8'))
        refs = data['document_references']
        for kind in ('project', 'global'):
            entries = refs[kind]
            if not isinstance(entries, list) or not entries or not all(isinstance(x, str) and x for x in entries):
                raise ValueError(f'{kind} doit être une liste non vide de chemins')
            if len(entries) != len(set(entries)):
                raise ValueError(f'{kind} contient des doublons')
            for name in entries:
                if kind == 'global':
                    if not name.startswith('~/') or '..' in PurePosixPath(name[2:]).parts:
                        errors.append(f'référence globale invalide : {name}')
                        continue
                    path = home / name[2:]
                else:
                    if PurePosixPath(name).is_absolute() or '..' in PurePosixPath(name).parts or name.startswith('~'):
                        errors.append(f'référence projet invalide : {name}')
                        continue
                    path = root / name
                try:
                    if not path.is_file():
                        raise OSError('fichier absent')
                    with path.open('rb') as stream:
                        stream.read(1)
                except OSError as exc:
                    (warnings if kind == 'global' else errors).append(f'{name} : {exc}')
    except (OSError, UnicodeError, tomllib.TOMLDecodeError, KeyError, TypeError, ValueError) as exc:
        errors.append(f'configuration TOML : {exc}')
    try:
        hooks = json.loads((root / '.codex/hooks.json').read_text(encoding='utf-8'))['hooks']
        entries = hooks['UserPromptSubmit']
        commands = [h for entry in entries for h in entry['hooks']]
        if not isinstance(entries, list) or not commands or any(h.get('type') != 'command' or not isinstance(h.get('command'), str) or not h['command'].strip() for h in commands):
            raise ValueError('commande UserPromptSubmit absente ou invalide')
        if not any('documents pertinents' in h['command'] for h in commands):
            raise ValueError('rappel documentaire absent')
        if 'SessionStart' in hooks and any('Commence ta première réponse par cette phrase exacte' in h.get('command', '') for e in hooks['SessionStart'] for h in e.get('hooks', [])):
            raise ValueError('hook de test toujours présent')
    except (OSError, UnicodeError, json.JSONDecodeError, KeyError, TypeError, ValueError, AttributeError) as exc:
        errors.append(f'configuration des hooks : {exc}')
    for agent in AGENTS:
        try:
            content = (root / agent).read_text(encoding='utf-8')
            if 'lis impérativement `.codex/config.toml`' not in content:
                errors.append(f'{agent} : instruction de lecture absente')
        except (OSError, UnicodeError) as exc:
            errors.append(f'{agent} : {exc}')
    return errors, warnings


def main():
    errors, warnings = check(ROOT, Path.home())
    for item in warnings:
        print(f'Information : {item}')
    for item in errors:
        print(f'Erreur : {item}', file=sys.stderr)
    if not errors:
        print('Références et structure du rappel conformes ; lecture effective non vérifiée.')
    return bool(errors)


if __name__ == '__main__':
    sys.exit(main())
