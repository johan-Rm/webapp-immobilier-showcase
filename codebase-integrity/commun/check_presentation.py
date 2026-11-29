#!/usr/bin/env python3
"""Interface des commandes Make : contexte, journal hôte et bilan sans altérer les contrôles."""
import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import signal
import subprocess
import sys
import tempfile
import textwrap
import time

from run_aide_checks import paint, supports_color

ROOT = Path(__file__).resolve().parents[2]
# Catégorie, type, objet, outils, niveau : métadonnées d’affichage uniquement.
META = {
    'conventions-tests-functions': ('Code', 'Conventions', 'Fonctions et débogage', 'AST TypeScript / Vue', 'Debugger bloquant ; signalements à relire'),
    'conventions-tests-duplicates': ('Code', 'Conventions', 'Fragments similaires', 'Analyse textuelle', 'Signalements à relire'),
    'internal-tests-coverage': ('Couverture', 'Tests internes', 'Code exécuté', 'Vitest / V8', 'Exécution bloquante ; résultat informatif'),
    'internal-tests-mutation-extended': ('Mutation', 'Tests internes', 'Efficacité des tests étendue', 'Stryker / Vitest', 'Exécution bloquante ; score informatif'),
    'conventions-tests-types-placement': ('Frontend', 'Conventions', 'Placement des types', 'Vérificateur spécifique', 'Erreurs bloquantes ; warnings à relire'),
    'conventions-tests-images': ('Frontend', 'Conventions', 'Images Vue', 'Vérificateur spécifique', 'Erreurs bloquantes ; warnings à relire'),
    'conventions-tests-business-logic': ('Frontend', 'Conventions', 'Logique des composants', 'Vérificateur spécifique', 'Erreurs bloquantes ; warnings à relire'),
    'conventions-tests-script-setup': ('Frontend', 'Conventions', 'Sections script setup', 'Vérificateur spécifique', 'Erreurs bloquantes ; warnings à relire'),
    'conventions-tests-responsibilities': ('Frontend', 'Conventions', 'Séparation des responsabilités', 'Vérificateur spécifique', 'Erreurs bloquantes ; warnings à relire'),
    'conventions-tests-code-quality': ('Frontend', 'Conventions', 'Conventions de code', 'Vérificateur spécifique', 'Erreurs bloquantes ; warnings à relire'),
    'conventions-tests-solid': ('Frontend', 'Conventions', 'Responsabilités SOLID', 'Vérificateur spécifique', 'Erreurs bloquantes ; warnings à relire'),

    'internal-tests-unit': ('Tests unitaires', 'Tests internes', 'Logique applicative et outils du projet', 'Vitest / Bun', 'Bloquant'),
    'internal-tests-integration': ('Intégration', 'Tests internes', 'Interactions applicatives et outils internes', 'Vitest', 'Bloquant'),
    'internal-tests-components': ('Composants', 'Tests internes', 'Pilote Dashboard', 'Nuxt / Vitest', 'Bloquant'),
    'runtime-tests-browser': ('Navigateur', 'Tests internes', 'Parcours et accessibilité', 'Playwright / axe-core', 'Assertions bloquantes'),
    'internal-tests-mutation': ('Mutation', 'Tests internes', 'Efficacité des tests', 'Stryker / Vitest', 'Exécution bloquante ; score informatif'),
    'third-party-tests-lint': ('Code', 'Outils tiers', 'Règles de code', 'ESLint', 'Bloquant'),
    'third-party-tests-format': ('Code', 'Outils tiers', 'Mise en forme des fichiers', 'Prettier', 'Bloquant'),
    'third-party-tests-types': ('Code', 'Outils tiers', 'Types de la cible', 'Nuxt / Vue TSC', 'Bloquant'),
    'third-party-tests-security': ('Sécurité', 'Outils tiers', 'Avis des dépendances', 'Bun audit', 'High/critical bloquants'),
    'runtime-tests-saas-api-load': ('Charge', 'Tests internes', 'Lectures SaaS via BFF', 'k6', 'Inactif ; aucun test exécuté'),
    'runtime-tests-load': ('Charge', 'Tests internes', 'Charge locale bornée', 'k6', 'Exécution bloquante ; latences informatives'),
    'runtime-tests-lighthouse': ('Pages', 'Outils tiers', 'Audit des pages SSR', 'Lighthouse / Chromium', 'Exécution bloquante ; scores informatifs'),
    'conventions-tests-frontend': ('Frontend', 'Conventions', 'Structure et marqueurs', 'AST Vue / TypeScript', 'Erreurs bloquantes ; warnings à relire'),
    'conventions-tests-guards': ('Gardes', 'Conventions', 'Gardes suspectes', 'Vérificateur spécifique', 'Relecture humaine'),
    'conventions-tests-services': ('Services', 'Conventions', 'Indépendance du framework', 'Vérificateur spécifique', 'Bloquant'),
    'conventions-tests-architecture': ('Architecture', 'Conventions', 'Imports des services', 'dependency-cruiser', 'Bloquant'),
    'conventions-tests-contracts': ('Contrats', 'Conventions', 'Reproductibilité locale', 'Générateur YAML', 'Bloquant'),
    'conventions-tests-docs': ('Documentation', 'Conventions', 'Registre, demandes et README', 'Python', 'Bloquant'),
    'conventions-tests-devbook': ('Traces', 'Conventions', 'Métadonnées et verdicts des cartes', 'Python', 'Bloquant'),
    'internal-tests-verifiers': ('Vérificateurs', 'Fiabilité des outils', 'Fonctionnement des vérificateurs', 'Python / Vitest / Bun', 'Bloquant'),
    'internal-tests-demand-management': ('Demandes', 'Tests internes', 'Gestion des demandes', 'Python unittest', 'Bloquant'),
    'checks-prepare': ('Préparation', 'Environnement', 'Réutiliser ou construire l’image', 'Docker Compose', 'Prérequis'),
    'checks-rebuild': ('Préparation', 'Environnement', 'Construire explicitement l’image', 'Docker Compose', 'Prérequis'),
}
DESCRIPTIONS = {
    'conventions-tests-functions': 'Signale les fonctions longues ou complexes et les journaux suspects ; bloque les instructions debugger non exemptées.',
    'conventions-tests-duplicates': 'Signale les fragments similaires entre sources de la cible, code partagé et autres cibles.',
    'internal-tests-coverage': 'Mesure la couverture Vitest Node et indique les sources non mesurables ainsi que les environnements non exécutés.',
    'internal-tests-mutation-extended': 'Modifie temporairement les sources compatibles dans une copie isolée et présente les mutants et fichiers non mesurables.',
    'conventions-tests-types-placement': 'Vérifie le placement des types partagés conformément aux conventions du socle.',
    'conventions-tests-images': 'Vérifie les composants et attributs d’image attendus dans les templates Vue.',
    'conventions-tests-business-logic': 'Recherche la logique métier interdite dans les composants selon les conventions documentées.',
    'conventions-tests-script-setup': 'Vérifie les sections documentées du script setup et leurs exceptions explicites.',
    'conventions-tests-responsibilities': 'Vérifie la séparation des responsabilités entre pages et composants.',
    'conventions-tests-code-quality': 'Vérifie les conventions de code propres au projet sur les sources frontend.',
    'conventions-tests-solid': 'Vérifie les seuils documentés de responsabilités des composables, composants et types.',

    'internal-tests-unit': (
        'Exécute avec Vitest et Bun les tests unitaires de la logique applicative et des outils internes : calculs, transformations de données et gestion des erreurs.'
    ),
    'internal-tests-integration': (
        'Vérifie les échanges entre modules, les réponses HTTP simulées et le fonctionnement des commandes de préparation et de contrôle.'
    ),
    'internal-tests-components': (
        'Monte le formulaire pilote Dashboard dans un environnement Nuxt et vérifie ses champs, ses interactions et ses états.'
    ),
    'runtime-tests-browser': (
        'Exécute les parcours navigateur de la cible dans Chromium et contrôle les réponses HTTP, les éléments attendus et les erreurs du navigateur selon les assertions de chaque scénario.'
    ),
    'internal-tests-mutation': (
        'Modifie volontairement le module pilote et relance ses tests pour mesurer les erreurs détectées, les mutations survivantes et les parties couvertes.'
    ),
    'third-party-tests-lint': (
        'Analyse le code de l’application Nuxt et des vérificateurs avec ESLint : contrôle le respect des règles configurées et signale les erreurs et avertissements.'
    ),
    'third-party-tests-format': (
        'Vérifie la mise en forme des fichiers de l’application et des vérificateurs selon la configuration Prettier du projet : indentation, guillemets, points-virgules, retours à la ligne et ordre des classes Tailwind.'
    ),
    'third-party-tests-types': (
        'Prépare les fichiers générés par Nuxt, puis vérifie la cohérence des types TypeScript, des composants Vue et de leurs usages pour la cible sélectionnée.'
    ),
    'third-party-tests-security': (
        'Analyse les dépendances de l’application et des vérificateurs à partir de leurs fichiers de verrouillage et recense les vulnérabilités connues par niveau de gravité.'
    ),
    'runtime-tests-saas-api-load': (
        'Contrôle de charge des lectures SaaS conservé mais inactif ; aucun test exécuté.'
    ),
    'runtime-tests-load': (
        'Envoie un nombre borné de requêtes au serveur de test local avec k6 et mesure les temps de réponse ainsi que les erreurs rencontrées.'
    ),
    'runtime-tests-lighthouse': (
        'Audite les pages servies par le serveur de test avec Lighthouse et Chromium et produit les mesures de performance, d’accessibilité, de bonnes pratiques et de référencement.'
    ),
    'conventions-tests-frontend': (
        'Analyse les sources Vue pour vérifier les marqueurs de pages et de composants, les sections sémantiques et les règles de structure frontend documentées.'
    ),
    'conventions-tests-guards': (
        'Repère les conditions de protection potentiellement redondantes et fournit les occurrences à examiner avec leur contexte de code.'
    ),
    'conventions-tests-services': (
        'Vérifie que les services respectent leur indépendance vis-à-vis du framework en recherchant les imports interdits par les conventions du projet.'
    ),
    'conventions-tests-architecture': (
        'Construit le graphe des dépendances des services et vérifie les règles d’imports documentées avec dependency-cruiser.'
    ),
    'conventions-tests-contracts': (
        'Génère deux fois les contrats YAML locaux dans des environnements isolés et compare les résultats pour vérifier leur reproductibilité.'
    ),
    'conventions-tests-docs': (
        'Vérifie la cohérence du registre des conventions, les métadonnées des demandes et la conformité des documents et README aux règles documentaires du projet.'
    ),
    'conventions-tests-devbook': (
        'Examine les cartes modifiées depuis l’ancêtre commun de develop et HEAD, ou depuis BASE si fourni, et vérifie leurs métadonnées, leur traçabilité et leurs références de verdict.'
    ),
    'internal-tests-verifiers': (
        'Exécute les tests Python, Vitest et Bun de nos vérificateurs sur des exemples conformes, des violations et des exceptions pour contrôler leurs diagnostics et leurs codes de sortie.'
    ),
    'internal-tests-demand-management': (
        'Vérifie la création des worktrees, la gestion des environnements et la livraison des demandes dans des dépôts temporaires avec Docker simulé.'
    ),
    'checks-prepare': (
        'Vérifie la présence de l’image Docker des contrôles et la construit lorsqu’elle est absente pour préparer les prochaines commandes.'
    ),
    'checks-rebuild': (
        'Reconstruit l’image Docker des contrôles à partir des sources et dépendances actuelles du worktree.'
    ),
}

ANSI = re.compile(r'\x1b\[[0-?]*[ -/]*[@-~]')


def precondition(command, env):
    if command in ('runtime-tests-browser', 'runtime-tests-load', 'runtime-tests-lighthouse') and not env.get('WEBAPP_BASE_URL'):
        return 'WEBAPP_BASE_URL absente ; préparer un serveur de test séparément.'
    if command == 'internal-tests-components' and env.get('GD_TARGET', 'showcase-immobilier') != 'dashboard':
        return 'Le pilote de composants est disponible uniquement avec GD_TARGET=dashboard.'
    if command == 'conventions-tests-devbook' and not env.get('BASE'):
        return 'BASE absente ; fournir le SHA de départ des traces à vérifier.'
    return None


def details(text, failed):
    lines = [line.strip() for line in ANSI.sub('', text).splitlines() if line.strip()]
    summary = [line for line in lines if re.search(r'^(Test Files|Tests\s+\d+|Ran \d+|\d+ (pass|fail)\b|Contrats :|Architecture services :|Résultat :|INFO — (?:Image|Utilise)|\[\d+/\d+\]|\d+ avertissements|\d+ garde)', line)]
    if failed:
        errors = []
        for index, line in enumerate(lines):
            if re.search(r'(^FAIL\s|^Error:|^error:|^Caused by:|^make:|^✗|erreurs bloquantes|\[app-)', line):
                errors.append(line)
                if '[app-' in line and index + 1 < len(lines):
                    errors.append(lines[index + 1])
        summary = (errors[:8] if errors else lines[-6:]) + summary[-2:]
    return list(dict.fromkeys(summary))[-10:]


def resolve_devbook_base(env):
    if env.get('BASE'):
        return None
    try:
        result = subprocess.run(['git', 'merge-base', 'develop', 'HEAD'], cwd=ROOT,
                                capture_output=True, text=True, check=False)
    except OSError:
        return 'Base Git inaccessible ; vérifier Git ou fournir BASE=<SHA>.'
    if result.returncode or not result.stdout.strip():
        return 'Impossible de déterminer la base commune de develop et HEAD ; vérifier develop ou fournir BASE=<SHA>.'
    env['BASE'] = result.stdout.strip()
    return None


LIGHTHOUSE_CATEGORIES = (
    ('performance', 'Performance'),
    ('accessibility', 'Accessibilité'),
    ('best-practices', 'Bonnes pratiques'),
    ('seo', 'SEO'),
)


def lighthouse_scores(log, target, profile, color):
    prefix = re.escape(f'{target}-{profile}')
    match = re.search(rf'^Rapports : [^\r\n]*/\.tmp/quality/lighthouse/({prefix}-[0-9]+)[ \t]*$', log, re.MULTILINE)
    if not match:
        raise ValueError('chemin du rapport absent du journal')
    directory = (ROOT / 'webapp/.tmp/quality/lighthouse').resolve()
    report_path = (directory / match[1] / 'summary.json').resolve()
    if not report_path.is_relative_to(directory):
        raise ValueError('rapport hors du répertoire Lighthouse')
    report = json.loads(report_path.read_text(encoding='utf-8'))
    if report['target'] != target or report['profile'] != profile or not report['results']:
        raise ValueError('rapport sans résultat pour la cible et le profil courants')

    blocks = []
    for result in report['results']:
        route = result['route']['path']
        if not isinstance(route, str) or not route.startswith('/') or not route.isprintable():
            raise ValueError('route illisible dans le rapport')
        lines = [paint(f'SCORES MÉDIANS — {route}', 'brand', color)]
        for key, label in LIGHTHOUSE_CATEGORIES:
            value = result['median']['scores'][key]
            if type(value) not in (float, int) or not 0 <= value <= 1:
                raise ValueError(f'score invalide : {key}')
            score = round(value * 100)
            tone = 'green' if score >= 90 else 'yellow' if score >= 50 else 'red'
            lines.append(f"  {label:<17} {paint(f'{score:>3}/100', tone, color)}")
        blocks.append('\n'.join(lines))
    return blocks


def run(command, argv, env=None, report_root=None):
    env = dict(os.environ if env is None else env)
    base_error = resolve_devbook_base(env) if command == 'conventions-tests-devbook' else None
    target = 'dépôt' if command == 'conventions-tests-devbook' else env.get('GD_TARGET') or 'showcase-immobilier'
    profile = env.get('PROFILE', '')
    category, kind, subject, tools, level = META[command]
    color = supports_color(sys.stdout, env)
    verbose = env.get('VERBOSE') == '1'
    context = f'{command} | {target}' + (f' | {profile}' if profile else '')
    def say(status, message, tone='blue'):
        print(paint(f'[{context}] {status} — {message}', tone, color), flush=True)
    print('\n' + paint('═' * 88, 'brand', color), flush=True)
    print(paint(f'NOM — make {command}', 'brand', color), flush=True)
    print()
    print(paint('DESCRIPTION', 'brand', color), flush=True)
    print(paint(textwrap.fill(DESCRIPTIONS[command], width=88), 'brand', color), flush=True)
    print(paint('─' * 88, 'gray', color), flush=True)
    for label, value in zip(('Catégorie', 'Type de contrôle', 'Ce qu’on vérifie', 'Commandes Make', 'Outils', 'Niveau'),
                            (category, kind, subject, f'make {command}', tools, level)):
        print(paint(f'{label:18}', 'gray', color) + ' │ ' + value, flush=True)
    if command == 'conventions-tests-devbook':
        print('Base Git           │ ' + (env.get('BASE') or 'indisponible'), flush=True)
    print('Cible              │ ' + target + (f' ; profil {profile}' if profile else ''), flush=True)
    print(paint('═' * 88, 'brand', color), flush=True)
    directory = Path(report_root) if report_root else ROOT / 'webapp/.tmp/quality/console'
    directory.mkdir(parents=True, exist_ok=True)
    session = Path(tempfile.mkdtemp(prefix=command + '-', dir=directory))
    log = session / 'output.log'
    start = time.monotonic()
    missing = base_error or precondition(command, env)
    code, state = 2, 'NON EXÉCUTÉ'
    interrupted = False
    if missing:
        log.write_text(missing + '\n')
        say('[1/1] NON EXÉCUTÉ', missing, 'yellow')
    else:
        say('[1/1] EN COURS', 'Sortie en direct ; journal complet conservé.' if verbose else 'Exécution ; les détails sont conservés dans le journal.')
        child_env = {**env, 'CHECK_PRESENTATION_ACTIVE': '1', 'NO_COLOR': '1', 'TERM': 'dumb', 'PYTHONUNBUFFERED': '1'}
        # Les journaux temporaires des contrôles imbriqués restent accessibles sur l’hôte.
        child_env['TMPDIR'] = str(session)
        try:
            with log.open('w') as stream, log.open(encoding='utf8', errors='replace') as reader:
                pending = ''
                def relay(final=False):
                    nonlocal pending
                    if not verbose:
                        return
                    pending += reader.read()
                    lines = pending.split('\n')
                    pending = lines.pop()
                    for line in lines:
                        say('OUTIL', ANSI.sub('', line), 'gray')
                    if final and pending:
                        say('OUTIL', ANSI.sub('', pending), 'gray')
                        pending = ''
                heartbeat = time.monotonic()
                child = subprocess.Popen(argv, cwd=ROOT, env=child_env, stdout=stream, stderr=subprocess.STDOUT, start_new_session=True)
                while True:
                    try:
                        code = child.wait(timeout=0.1 if verbose else 10)
                        relay(final=True)
                        break
                    except subprocess.TimeoutExpired:
                        relay()
                        if time.monotonic() - heartbeat >= 10:
                            say('[1/1] EN COURS', f'{time.monotonic() - start:.0f} s ; journal : {log}')
                            heartbeat = time.monotonic()
                    except KeyboardInterrupt:
                        interrupted = True
                        os.killpg(child.pid, signal.SIGTERM)
                        try:
                            child.wait(timeout=5)
                        except subprocess.TimeoutExpired:
                            os.killpg(child.pid, signal.SIGKILL)
                            child.wait()
                        relay(final=True)
                        code = 130
                        break
            state = 'INTERROMPU' if interrupted else 'RÉUSSI' if code == 0 else 'ÉCHEC'
            code = code if code >= 0 else 128 - code
        except OSError as error:
            log.write_text(str(error) + '\n')
            missing = str(error)
    raw = log.read_text(errors='replace')
    log.write_text(ANSI.sub('', raw))
    for line in ([] if missing or verbose else details(raw, bool(code))):
        say('DÉTAIL', line, 'gray')
    # Pas de total d’avertissements inventé à partir des logs des fixtures.
    warnings = [line.strip() for line in raw.splitlines() if re.search(r'\d+ (avertissements à relire|garde\(s\).*revue|occurrence\(s\).*revue)', line)]
    for line in dict.fromkeys(warnings):
        say('À RELIRE', line, 'yellow')
    elapsed = round(time.monotonic() - start, 2)
    say('BILAN ' + state, f'{elapsed:.1f} s ; code {code}', 'green' if code == 0 else 'yellow' if missing or interrupted else 'red')
    if command == 'runtime-tests-lighthouse' and code == 0:
        try:
            blocks = lighthouse_scores(ANSI.sub('', raw), target, profile, color)
        except (OSError, ValueError, KeyError, TypeError, RuntimeError):
            say('INFO', 'Scores médians indisponibles dans le rapport Lighthouse courant.', 'gray')
        else:
            print('\n' + '\n\n'.join(blocks) + '\n', flush=True)
    if warnings:
        say('AVERTISSEMENTS', 'Signalements à relire ; décompte global non consolidé.', 'yellow')
    say('RAPPORT', str(log), 'gray')
    result = {'command': command, 'target': target, 'profile': profile, 'status': state, 'exit_code': code,
              'duration_seconds': elapsed, 'log': str(log), 'warning_count': None,
              'reason': missing, 'timestamp': datetime.now(timezone.utc).isoformat()}
    (session / 'result.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('command', choices=list(META))
    parser.add_argument('args', nargs=argparse.REMAINDER)
    args = parser.parse_args()
    argv = args.args[1:] if args.args[:1] == ['--'] else args.args
    if os.environ.get('CHECK_PRESENTATION_ACTIVE') == '1':
        return subprocess.call(argv, cwd=ROOT) if argv else 2
    if not argv:
        parser.error('Commande interne requise après --')
    return run(args.command, argv)['exit_code']


if __name__ == '__main__':
    sys.exit(main())
