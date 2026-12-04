#!/usr/bin/env python3
"""Contrôles documentaires locaux ; règles et limites dans les conventions documentaires."""
from pathlib import Path as _Path
import sys as _sys
_common = _Path(__file__).resolve().parent
if not (_common / 'bootstrap.py').is_file():
    _common = next((p / 'codebase-integrity/commun' for p in _Path(__file__).resolve().parents if (p / 'codebase-integrity/commun').is_dir()), _common)
_sys.path.insert(0, str(_common))
from bootstrap import REPO_ROOT, configure_imports
configure_imports()

from html import unescape
from html.parser import HTMLParser
from pathlib import Path
import os
import re
import shlex
import subprocess
import sys
import unicodedata
from urllib.parse import unquote, urlsplit


class Elements(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.links = []
        self.ids = set()
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if value is None:
                continue
            if key == 'id' or (tag == 'a' and key == 'name'):
                self.ids.add(value)
            if key == 'href' or (tag in ('img', 'source') and key == 'src'):
                self.links.append(value)


def without_fences(text):
    lines = []
    fence = None
    for line in text.splitlines():
        marker = re.match(r'^ {0,3}(`{3,}|~{3,})(.*)$', line)
        if fence:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= len(fence) and not marker[2].strip():
                fence = None
            lines.append('')
        elif marker:
            fence = marker[1]
            lines.append('')
        else:
            lines.append(line)
    return '\n'.join(lines)


def without_code(text):
    return re.sub(r'(`+)([^`]|(?!\1)`)*?\1', '', without_fences(text))


def destination(raw):
    raw = raw.strip()
    if raw.startswith('<'):
        end = raw.find('>')
        if end < 0:
            raise ValueError('destination entre chevrons non fermée')
        return raw[1:end]
    # Une destination sans chevrons n'admet pas d'espaces non échappés.
    return re.split(r'(?<!\\)\s', raw, maxsplit=1)[0].replace('\\ ', ' ')


def links(text):
    """Liens en ligne équilibrés, références explicites et raccourcies, HTML."""
    text = without_code(text)
    definitions = {}
    result = []
    for line in text.splitlines():
        match = re.match(r'^ {0,3}\[([^\]]+)\]:\s*(.+)$', line)
        if match:
            definitions[' '.join(match[1].casefold().split())] = destination(match[2])
    text = re.sub(r'^ {0,3}\[[^\]]+\]:.*$', '', text, flags=re.M)
    pos = 0
    while True:
        start = text.find('](', pos)
        if start < 0:
            break
        i, depth, angle = start + 2, 1, False
        while i < len(text):
            char = text[i]
            if char == '\\':
                i += 2
                continue
            if char == '<':
                angle = True
            elif char == '>':
                angle = False
            elif not angle:
                if char == '(':
                    depth += 1
                elif char == ')':
                    depth -= 1
                    if depth == 0:
                        break
            i += 1
        if depth:
            raise ValueError('lien Markdown non fermé')
        result.append(destination(text[start + 2:i]))
        pos = i + 1
    for match in re.finditer(r'\[([^\]\n]+)\]\[([^\]\n]*)\]', text):
        label = ' '.join((match[2] or match[1]).casefold().split())
        if label not in definitions:
            raise ValueError(f'référence non définie : {label}')
        result.append(definitions[label])
    # Les références raccourcies sont des liens seulement si elles sont définies.
    for match in re.finditer(r'(?<!!)\[([^\]\n]+)\](?![\[(])', text):
        label = ' '.join(match[1].casefold().split())
        if label in definitions:
            result.append(definitions[label])
    result.extend(Elements(text).links)
    return result


def anchors(text, markdown=True):
    result = Elements(without_fences(text) if markdown else text).ids
    if not markdown:
        return result
    seen = set()
    for line in without_fences(text).splitlines():
        match = re.match(r'^ {0,3}#{1,6}\s+(.+?)(?:\s+#+\s*)?$', line)
        if not match:
            continue
        title = re.sub(r'!?\[([^\]]+)\]\([^)]*\)', r'\1', match[1])
        title = re.sub(r'<[^>]*>', '', title)
        title = unescape(title).lower().replace('`', '')
        slug = ''.join(c for c in title if c in ' -_' or unicodedata.category(c)[0] in 'LNM')
        slug = slug.replace(' ', '-')
        unique, suffix = slug, 0
        while unique in seen:
            suffix += 1
            unique = f'{slug}-{suffix}'
        seen.add(unique)
        result.add(unique)
    return result


def structure(path, text):
    errors = []
    if len(path.parts) > 2 and re.match(r'^\d', path.parts[1]):
        errors.append('thématique de premier niveau numérotée sous docs/')
    if path.suffix != '.md':
        return errors
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if path.name == 'index.md':
        for number, line in enumerate(lines):
            if re.match(r'^#{1,6}\s', line):
                continue
            if re.match(r'^\|[\s:|\-]+\|$', line):
                continue
            if line.startswith('|'):
                # En-tête d'un tableau, ou ligne de navigation comportant un lien.
                header = number + 1 < len(lines) and re.match(r'^\|[\s:|\-]+\|$', lines[number + 1])
                if re.search(r'\[[^\]]+\]\(', line) or header:
                    continue
            if re.match(r'^[-*+]\s', line) and re.search(r'\[[^\]]+\]\(', line):
                continue
            errors.append('index réservé aux titres et entrées de navigation : ' + line[:90])
    elif path.name != 'README.md':
        if len(lines) < 2 or not re.match(r'^#\s', lines[0]) or not lines[1].startswith('> '):
            errors.append('citation requise immédiatement après le H1')
    return errors


ROOT_GUIDES = ('TEST.md', 'SETUP.md')
RUNTIME_TARGETS = {'runtime-tests-browser', 'runtime-tests-load', 'runtime-tests-lighthouse'}


def check_recipe(root, name, text):
    errors, commands = [], []
    for block in re.findall(r'^`{3}bash[ \t]*\n(.*?)^`{3}[ \t]*$', text, re.MULTILINE | re.DOTALL):
        syntax = subprocess.run(['bash', '-n'], input=block, text=True, capture_output=True)
        if syntax.returncode:
            errors.append('bloc Bash invalide : ' + syntax.stderr.strip())
            continue
        for line in block.splitlines():
            if re.match(r'^\s*make\s+', line):
                words = shlex.split(line, comments=True)
                if len(words) < 2:
                    errors.append('cible Make explicite requise')
                    continue
                commands.append((words[1], dict(word.split('=', 1) for word in words[2:] if '=' in word)))
    makefiles = [root / 'Makefile', *sorted((root / 'infra/make').glob('Makefile*'))]
    targets = {
        target for path in makefiles if path.is_file()
        for target in re.findall(r'^([\w-]+):', path.read_text(encoding='utf-8'), re.MULTILINE)
    }
    errors.extend(f'cible Make inconnue : {target}' for target, _ in commands if target not in targets)
    if name == 'TEST.md':
        start_commands = [args for target, args in commands if target == 'test-up']
        if start_commands != [{}]:
            errors.append('une commande make test-up sans paramètre est requise')
        fixture_makefile = root / 'infra/make/Makefile.dev'
        ports = re.findall(
            r'^WEBAPP_TEST_PORT[ \t]*\?=[ \t]*([0-9]{1,5})[ \t]*$',
            fixture_makefile.read_text(encoding='utf-8') if fixture_makefile.is_file() else '',
            re.MULTILINE,
        )
        if len(ports) != 1 or not 1024 <= int(ports[0]) <= 65535:
            errors.append('port par défaut des fixtures introuvable ou invalide dans Makefile.dev')
        else:
            origin = f'http://127.0.0.1:{ports[0]}'
            for target, args in commands:
                if target in RUNTIME_TARGETS and args.get('WEBAPP_BASE_URL') != origin:
                    errors.append(f'{target} : origine des fixtures attendue {origin}')
    return errors


def check(root, paths, *, legacy_structure=True):
    root = root.resolve()
    errors, notices = [], []
    cache = {}
    for relative in sorted(set(paths)):
        path = root / relative
        if not path.exists():
            continue  # Suppression locale non encore indexée.
        if relative.parts[0] == 'worktree':
            continue
        if any(part.startswith('.env') and part != '.env.example' for part in relative.parts):
            continue
        if path.is_symlink():
            errors.append(f'{relative} : lien symbolique non analysé')
            continue
        if not path.is_file():
            continue
        if relative.suffix != '.md':
            if legacy_structure and relative.parts[0] == 'docs':
                errors.extend(f'{relative} : {e}' for e in structure(relative, ''))
            continue
        try:
            text = path.read_text(encoding='utf-8')
            if legacy_structure and relative.parts[0] == 'docs':
                errors.extend(f'{relative} : {e}' for e in structure(relative, text))
            if relative.as_posix() in ROOT_GUIDES:
                errors.extend(f'{relative} : {e}' for e in check_recipe(root, relative.name, text))
            for target in links(text):
                if re.search(r'\$|\{\{|<[^>]+>', target):
                    notices.append(f'{relative} : cible dynamique à examiner : {target}')
                    continue
                url = urlsplit(target)
                if url.scheme or url.netloc:
                    continue
                candidate = Path(os.path.abspath(path.parent / unquote(url.path))) if url.path else path
                if candidate.is_relative_to(root / 'dev-book'):
                    continue
                dest = (path.parent / unquote(url.path)).resolve() if url.path else path
                if not dest.is_relative_to(root):
                    errors.append(f'{relative} : cible hors dépôt : {target}')
                    continue
                if not dest.exists():
                    errors.append(f'{relative} : cible absente : {target}')
                    continue
                if url.fragment:
                    if dest.suffix.lower() not in ('.md', '.html'):
                        notices.append(f'{relative} : ancre non vérifiée : {target}')
                        continue
                    if dest not in cache:
                        cache[dest] = anchors(dest.read_text(encoding='utf-8'), dest.suffix.lower() == '.md')
                    if unquote(url.fragment) not in cache[dest]:
                        errors.append(f'{relative} : ancre absente : {target}')
        except (OSError, UnicodeError, ValueError) as exc:
            errors.append(f'{relative} : analyse impossible : {exc}')
    return errors, sorted(set(notices))


def check_documentation_tree(root, paths):
    """Check the published documentation without adopting legacy style rules."""
    root = root.resolve()
    docs_paths = {
        path for path in paths
        if path.parts[0] == 'docs' and path != Path('docs/README.md') and ((root / path).exists() or (root / path).is_symlink())
    }
    errors, notices = check(root, docs_paths, legacy_structure=False)
    root_index = Path('docs/index.md')
    readme = Path('docs/10.conventions-techniques/docs/README.md')
    for path in sorted({root_index, readme} - docs_paths):
        errors.append(f'{path} : fichier requis')
    for path in sorted(docs_paths):
        if len(path.parts) == 2 and path != root_index:
            errors.append(f'{path} : fichier inattendu à la racine de docs/')

    def local_targets(index):
        if index not in docs_paths or (root / index).is_symlink():
            return set()
        try:
            targets = (urlsplit(target) for target in links((root / index).read_text(encoding='utf-8')))
            return {
                (root / index.parent / unquote(url.path)).resolve()
                for url in targets if not url.scheme and not url.netloc and url.path
            }
        except (OSError, UnicodeError, ValueError):
            return set()  # Link validation already reports unreadable or invalid indexes.

    theme_links = local_targets(root_index)
    themes = {Path(*path.parts[:2]) for path in docs_paths if len(path.parts) > 2}
    for theme in sorted(themes):
        index = theme / 'index.md'
        if index not in docs_paths or root / index not in theme_links:
            errors.append(f'{theme} : index absent du sommaire principal')
        indexed = local_targets(index)
        for path in sorted(docs_paths):
            if (path.is_relative_to(theme) and path.suffix.lower() == '.md'
                    and path.name not in ('README.md', 'index.md') and root / path not in indexed):
                errors.append(f'{path} : page absente du sommaire de sa thématique')
    return errors, notices


AGENT_HEADINGS = [
    '## 1. Contexte du projet', '## 2. Documentation',
    '## 3. Architecture et conventions', '## 4. Agents et orchestration',
    '## 5. Responsabilités et restrictions', '## 6. Processus de développement',
    '## 7. Tests et validation', '## 8. Git et traçabilité',
    '## 9. Critères de finalisation',
]


def check_agents(root, paths):
    errors = []
    present = [p for p in paths if p.name == 'AGENTS.md' and (root / p).is_file()]
    if present != [Path('AGENTS.md')]:
        errors.append('AGENTS.md : un seul fichier racine est autorisé')
    path = root / 'AGENTS.md'
    if not path.is_file():
        return errors
    lines = path.read_text(encoding='utf-8').splitlines()
    if len(lines) > 50:
        errors.append('AGENTS.md : maximum 50 lignes')
    if [line for line in lines if line.startswith('## ')] != AGENT_HEADINGS:
        errors.append('AGENTS.md : les neuf rubriques doivent être présentes et ordonnées')
    return errors


def main():
    root = REPO_ROOT
    try:
        if not (root / 'docs/10.conventions-techniques/docs/README.md').is_file():
            raise ValueError('source des conventions documentaires absente')
        output = subprocess.check_output(['git', 'ls-files', '--cached', '--others', '--exclude-standard', '-z'], cwd=root)
        paths = [Path(os.fsdecode(name)) for name in output.split(b'\0') if name]
        from check_readmes import check_readmes
        readme_errors, readme_count = check_readmes(root, paths)
        agent_errors = check_agents(root, paths)
        tree_errors, tree_notices = check_documentation_tree(root, paths)
        # Les liens hors README et hors guides conservent leur adoption bornée.
        paths = [p for p in paths if p.as_posix() in ('README.md', 'AGENTS.md', *ROOT_GUIDES)]
        errors, notices = check(root, paths)
        errors.extend(readme_errors + tree_errors + agent_errors)
        notices = sorted(set(notices + tree_notices))
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(f'Contrôle documentaire impossible : {exc}', file=sys.stderr)
        return 1
    for notice in notices:
        print('À examiner : ' + notice)
    if errors:
        print('\n'.join(errors), file=sys.stderr)
        return 1
    print(f'Structure documentaire, {readme_count} documents de conventions et liens locaux conformes ; limites : conventions documentaires.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
