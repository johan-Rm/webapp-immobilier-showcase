#!/usr/bin/env python3
"""Interface des commandes Make : contexte, journal hôte et bilan sans altérer les contrôles."""
import argparse
from dataclasses import dataclass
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
CHECK_IMAGE = 'Image des contrôles préparée.'
TARGETED = f'{CHECK_IMAGE} TARGET si nécessaire (showcase-immobilier par défaut).'
FIXTURES = 'Docker ; serveur automatique ou WEBAPP_BASE_URL explicite avec image préparée.'
LOCAL_FIXTURES = f'{FIXTURES} Origine HTTP de boucle locale.'
NO_REQUIREMENTS = 'Aucun (commande inactive).'


@dataclass(frozen=True)
class Control:
    category: str
    kind: str
    subject: str
    tools: str
    level: str
    description: str
    requirements: str = TARGETED


# Métadonnées utilisées par le bandeau d’exécution et le manuel consultatif.
META = {
    'demand-test-status': Control(
        'Serveur de test', 'Environnement', 'État des fixtures', 'Docker Compose', 'Préparation',
        'Indique si le serveur de la cible est prêt.',
        'Docker ; TARGET si nécessaire.',
    ),
    'demand-test-down': Control(
        'Serveur de test', 'Environnement', 'Arrêt des fixtures', 'Docker', 'Préparation',
        'Arrête le conteneur de fixtures de la cible sans arrêter les autres.',
        'Docker et conteneur de fixtures de la cible ; TARGET si nécessaire.',
    ),
    'checks-image-prepare': Control(
        'Préparation', 'Environnement', 'Réutiliser ou construire l’image', 'Docker Compose', 'Prérequis',
        'Vérifie la présence de l’image Docker des contrôles et la construit lorsqu’elle est absente '
        'pour préparer les prochaines commandes.',
        'Docker Compose ; réseau si une construction est nécessaire.',
    ),
    'checks-image-rebuild': Control(
        'Préparation', 'Environnement', 'Construire explicitement l’image', 'Docker Compose', 'Prérequis',
        'Reconstruit l’image Docker des contrôles à partir des sources et dépendances actuelles du '
        'worktree.',
        'Docker Compose ; dépendances nécessaires à la reconstruction.',
    ),
    'conventions-tests-architecture': Control(
        'Architecture', 'Conventions', 'Imports des services', 'dependency-cruiser', 'Bloquant',
        'Construit le graphe des dépendances des services et vérifie les règles d’imports documentées '
        'avec dependency-cruiser.',
        CHECK_IMAGE,
    ),
    'conventions-tests-business-logic': Control(
        'Frontend', 'Conventions', 'Logique des composants', 'Vérificateur spécifique', 'Erreurs bloquantes ; warnings à relire',
        'Recherche la logique métier interdite dans les composants selon les conventions documentées.',
    ),
    'conventions-tests-code-quality': Control(
        'Frontend', 'Conventions', 'Conventions de code', 'Vérificateur spécifique', 'Erreurs bloquantes ; warnings à relire',
        'Vérifie les conventions de code propres au projet sur les sources frontend.',
    ),
    'conventions-tests-contracts': Control(
        'Contrats', 'Conventions', 'Reproductibilité locale', 'Générateur YAML', 'Bloquant',
        'Génère deux fois les contrats YAML locaux dans des environnements isolés et compare les '
        'résultats pour vérifier leur reproductibilité.',
        CHECK_IMAGE,
    ),
    'conventions-tests-docs': Control(
        'Documentation', 'Conventions', 'Registre, documentation et README', 'Python', 'Bloquant',
        'Vérifie le registre, les règles documentaires et les références du rappel des agents.',
        'Git et Python 3 ; documents et registre du dépôt.',
    ),
    'conventions-tests-webapp-code-duplication-composables': Control(
        'Code', 'Conventions', 'Composables', 'Analyse textuelle', 'Signalements à relire',
        'Compare les fichiers JavaScript et TypeScript des composables de la webapp.',
        CHECK_IMAGE,
    ),
    'conventions-tests-webapp-code-duplication-logic': Control(
        'Code', 'Conventions', 'Logique applicative', 'Analyse textuelle', 'Signalements à relire',
        'Compare les composables, les services et les blocs script setup de la webapp.',
        CHECK_IMAGE,
    ),
    'conventions-tests-webapp-code-duplication-templates': Control(
        'Code', 'Conventions', 'Templates Vue', 'Analyse textuelle', 'Signalements à relire',
        'Compare les blocs template des composants Vue de la webapp.',
        CHECK_IMAGE,
    ),
    'conventions-tests-frontend': Control(
        'Frontend', 'Conventions', 'Structure et marqueurs', 'AST Vue / TypeScript', 'Erreurs bloquantes ; warnings à relire',
        'Analyse les sources Vue pour vérifier les marqueurs de pages et de composants, les sections '
        'sémantiques et les règles de structure frontend documentées.',
        CHECK_IMAGE,
    ),
    'conventions-tests-functions': Control(
        'Code', 'Conventions', 'Fonctions et débogage', 'AST TypeScript / Vue', 'Debugger bloquant ; signalements à relire',
        'Signale les fonctions longues ou complexes et les journaux suspects ; bloque les instructions '
        'debugger non exemptées.',
    ),
    'conventions-tests-guards': Control(
        'Gardes', 'Conventions', 'Gardes suspectes', 'Vérificateur spécifique', 'Relecture humaine',
        'Repère les conditions de protection potentiellement redondantes et fournit les occurrences à '
        'examiner avec leur contexte de code.',
        CHECK_IMAGE,
    ),
    'conventions-tests-images': Control(
        'Frontend', 'Conventions', 'Images Vue', 'Vérificateur spécifique', 'Erreurs bloquantes ; warnings à relire',
        'Vérifie les composants et attributs d’image attendus dans les templates Vue.',
    ),
    'conventions-tests-responsibilities': Control(
        'Frontend', 'Conventions', 'Séparation des responsabilités', 'Vérificateur spécifique', 'Erreurs bloquantes ; warnings à relire',
        'Vérifie la séparation des responsabilités entre pages et composants.',
    ),
    'conventions-tests-script-setup': Control(
        'Frontend', 'Conventions', 'Sections script setup', 'Vérificateur spécifique', 'Erreurs bloquantes ; warnings à relire',
        'Vérifie les marqueurs présents et leur ordre dans les scripts couverts.',
    ),
    'conventions-tests-services': Control(
        'Services', 'Conventions', 'Indépendance du framework', 'Vérificateur spécifique', 'Bloquant',
        'Vérifie que les services respectent leur indépendance vis-à-vis du framework en recherchant '
        'les imports interdits par les conventions du projet.',
        CHECK_IMAGE,
    ),
    'conventions-tests-solid': Control(
        'Frontend', 'Conventions', 'Responsabilités SOLID', 'Vérificateur spécifique', 'Erreurs bloquantes ; warnings à relire',
        'Vérifie les seuils documentés de responsabilités des composables, composants et types.',
    ),
    'conventions-tests-types-placement': Control(
        'Frontend', 'Conventions', 'Placement des types', 'Vérificateur spécifique', 'Erreurs bloquantes ; warnings à relire',
        'Vérifie le placement des types partagés conformément aux conventions du socle.',
    ),
    'dev-check-dashboard-ssr': Control(
        'Serveur SSR', 'Exploitation', 'Contrôle de la pile locale avec Dashboard', 'Python / Docker Compose', 'Diagnostic',
        'Contrôle les routes SSR de la pile de développement avec Dashboard.',
        'Pile SSR Dashboard de développement démarrée derrière Nginx.',
    ),
    'dev-check-ssr': Control(
        'Serveur SSR', 'Exploitation', 'Contrôle de la pile locale', 'Python / Docker Compose', 'Diagnostic',
        'Contrôle les routes SSR de la pile de développement.',
        'Pile SSR de développement démarrée derrière Nginx.',
    ),
    'dev-playwright': Control(
        'Navigateur', 'Parcours de développement', 'Tests Playwright en développement', 'Docker Compose / Playwright', 'Assertions bloquantes',
        'Exécute le parcours Playwright dans la pile de développement, distincte du serveur de '
        'fixtures.',
        'Docker Compose et environnement de développement ; BUILD=1 pour reconstruire.',
    ),
    'dev-playwright-report': Control(
        'Navigateur', 'Rapports', 'Rapport Playwright de développement', 'Bun / Playwright', 'Consultation',
        'Ouvre le rapport Playwright déjà produit ; ne lance pas de test.',
        'Bun et rapport Playwright disponible.',
    ),
    'internal-tests-components': Control(
        'Composants', 'Tests internes', 'Pilote Dashboard', 'Nuxt / Vitest', 'Bloquant',
        'Monte le formulaire pilote Dashboard dans un environnement Nuxt et vérifie ses champs, ses '
        'interactions et ses états.',
        'Image des contrôles préparée ; TARGET=dashboard uniquement.',
    ),
    'internal-tests-coverage': Control(
        'Couverture', 'Tests internes', 'Code exécuté', 'Vitest / V8', 'Exécution bloquante ; résultat informatif',
        'Mesure la couverture Vitest Node et indique les sources non mesurables ainsi que les '
        'environnements non exécutés.',
    ),
    'internal-tests-integrity-protection': Control(
        'Demandes', 'Tests internes', 'Protection de l’intégrité', 'Git et Python 3', 'Bloquant',
        'Réserve les changements des contrôles et des instructions des agents aux consolidations.',
        'Historique Git complet et branche develop locale ; seuls les commits sont comparés.',
    ),
    'internal-tests-demand-management': Control(
        'Demandes', 'Tests internes', 'Gestion des demandes', 'Python unittest', 'Bloquant',
        'Vérifie la création des worktrees, la gestion des environnements et la livraison des demandes '
        'dans des dépôts temporaires avec Docker simulé.',
        'Git et Python 3 ; tous les tests de gestion des demandes.',
    ),
    'internal-tests-integration': Control(
        'Intégration', 'Tests internes', 'Interactions applicatives et outils internes', 'Vitest', 'Bloquant',
        'Vérifie les échanges entre modules, les réponses HTTP simulées et le fonctionnement des '
        'commandes de préparation et de contrôle.',
    ),
    'internal-tests-mutation': Control(
        'Mutation', 'Tests internes', 'Efficacité des tests', 'Stryker / Vitest', 'Exécution bloquante ; score informatif',
        'Modifie volontairement le module pilote et relance ses tests pour mesurer les erreurs '
        'détectées, les mutations survivantes et les parties couvertes.',
        CHECK_IMAGE,
    ),
    'internal-tests-mutation-extended': Control(
        'Mutation', 'Tests internes', 'Efficacité des tests étendue', 'Stryker / Vitest', 'Inactif',
        'Contrôle de mutation étendue suspendu ; aucun test exécuté.',
        NO_REQUIREMENTS,
    ),
    'internal-tests-unit': Control(
        'Tests unitaires', 'Tests internes', 'Logique applicative et outils du projet', 'Vitest / Bun', 'Bloquant',
        'Exécute avec Vitest et Bun les tests unitaires de la logique applicative et des outils '
        'internes : calculs, transformations de données et gestion des erreurs.',
    ),
    'internal-tests-verifiers': Control(
        'Vérificateurs', 'Fiabilité des outils', 'Fonctionnement des vérificateurs', 'Python / Vitest / Bun', 'Bloquant',
        'Exécute les tests Python, Vitest et Bun de nos vérificateurs sur des exemples conformes, des '
        'violations et des exceptions pour contrôler leurs diagnostics et leurs codes de sortie.',
        CHECK_IMAGE,
    ),
    'internal-tests-with-coverage': Control(
        'Tests avec couverture', 'Tests internes', 'Unitaires et intégration', 'Vitest / V8 / Bun', 'Exécution bloquante ; couverture informative',
        'Exécute les tests unitaires et d’intégration Vitest Node une fois sous couverture V8, et les '
        'unitaires Bun sans instrumentation.',
    ),
    'preprod-check': Control(
        'Déploiement', 'Exploitation', 'Contrôle de la configuration de préproduction', 'Docker Compose', 'Prévol bloquant',
        'Vérifie la configuration de préproduction avant la construction et le démarrage.',
        'Docker Compose et configuration de préproduction (PREPROD_ENV_FILE si personnalisé).',
    ),
    'prod-check': Control(
        'Déploiement', 'Exploitation', 'Contrôle de la configuration de production', 'Docker Compose', 'Prévol bloquant',
        'Vérifie la configuration de production avant la construction et le démarrage.',
        'Docker Compose et configuration de production (PROD_ENV_FILE si personnalisé).',
    ),
    'runtime-tests-browser': Control(
        'Navigateur', 'Tests internes', 'Parcours et accessibilité', 'Playwright / axe-core', 'Assertions bloquantes',
        'Exécute les parcours navigateur de la cible dans Chromium et contrôle les réponses HTTP, les '
        'éléments attendus et les erreurs du navigateur selon les assertions de chaque scénario.',
        FIXTURES,
    ),
    'runtime-tests-lighthouse': Control(
        'Pages', 'Outils tiers', 'Audit des pages SSR', 'Lighthouse / Chromium', 'Exécution bloquante ; scores informatifs',
        'Audite les pages servies par le serveur de test avec Lighthouse et Chromium et produit les '
        'mesures de performance, d’accessibilité, de bonnes pratiques et de référencement.',
        f'{LOCAL_FIXTURES} PROFILE=desktop ou mobile requis.',
    ),
    'runtime-tests-load': Control(
        'Charge', 'Tests internes', 'Charge locale bornée', 'k6', 'Exécution bloquante ; latences informatives',
        'Envoie un nombre borné de requêtes au serveur de test local avec k6 et mesure les temps de '
        'réponse ainsi que les erreurs rencontrées.',
        f'{LOCAL_FIXTURES} LOAD_PROFILE=smoke (défaut) ou measure.',
    ),
    'runtime-tests-saas-api-load': Control(
        'Charge', 'Tests internes', 'Lectures SaaS via BFF', 'k6', 'Inactif',
        'Contrôle de charge des lectures SaaS suspendu ; aucun test exécuté.',
        NO_REQUIREMENTS,
    ),
    'demand-test-up': Control(
        'Serveur de test', 'Environnement', 'Démarrage des fixtures', 'Docker Compose', 'Préparation',
        'Prépare l’image si nécessaire et construit le serveur SSR de fixtures.',
        'Docker Compose ; TARGET et WEBAPP_TEST_PORT si le port par défaut ne convient pas.',
    ),
    'third-party-tests-format': Control(
        'Code', 'Outils tiers', 'Mise en forme des fichiers', 'Prettier', 'Bloquant',
        'Vérifie la mise en forme des fichiers de l’application et des vérificateurs selon la '
        'configuration Prettier du projet : indentation, guillemets, points-virgules, retours à la '
        'ligne et ordre des classes Tailwind.',
        CHECK_IMAGE,
    ),
    'third-party-tests-lint': Control(
        'Code', 'Outils tiers', 'Règles de code', 'ESLint', 'Bloquant',
        'Analyse le code de l’application Nuxt et des vérificateurs avec ESLint : contrôle le respect '
        'des règles configurées et signale les erreurs et avertissements.',
        CHECK_IMAGE,
    ),
    'third-party-tests-security': Control(
        'Sécurité', 'Outils tiers', 'Avis des dépendances', 'Bun audit', 'High/critical bloquants',
        'Analyse les dépendances de l’application et des vérificateurs à partir de leurs fichiers de '
        'verrouillage et recense les vulnérabilités connues par niveau de gravité.',
        f'{CHECK_IMAGE} Accès au registre des avis de sécurité.',
    ),
    'third-party-tests-sonar': Control(
        'Code', 'Outils tiers', 'Analyse SonarQube Cloud', 'SonarScanner', 'Service distant',
        'Soumet une analyse isolée à SonarQube Cloud et suit son traitement pendant 120 s '
        'au maximum. Affiche le verdict informatif du Quality Gate et les indicateurs disponibles.',
        'Linux x64, Git, Python 3, Bubblewrap, socat, curl, unzip, sha256sum et accès réseau ; '
        'SONAR_ORGANIZATION, SONAR_PROJECT_KEY et SONAR_TOKEN configurés.',
    ),
    'third-party-tests-sonar-preview': Control(
        'Code', 'Outils tiers', 'Périmètre SonarQube', 'Python / Git', 'Aperçu local',
        'Affiche les fichiers de Showcase Immobilier retenus et leurs empreintes ; ne lance ni ne '
        'soumet d’analyse.',
        'Git et Python 3.',
    ),
    'third-party-tests-types': Control(
        'Code', 'Outils tiers', 'Types de la cible', 'Nuxt / Vue TSC', 'Bloquant',
        'Prépare les fichiers générés par Nuxt, puis vérifie la cohérence des types TypeScript, des '
        'composants Vue et de leurs usages pour la cible sélectionnée.',
    ),
}

ANSI = re.compile(r'\x1b\[[0-?]*[ -/]*[@-~]')
# Les producteurs peuvent annoncer un groupe, un total réel et des avertissements
# informatifs ; les lignes non reconnues restent des diagnostics.
TEST_GROUP = 'Groupe de tests : '
TEST_TOTAL = re.compile(
    r'(?:Total : \d+ tests?\.?|Ran \d+ tests? (?:in|across) .+|Tests\s+.+ \(\d+\))'
)
TEST_WARNINGS = re.compile(r'(\d+) avertissements? à relire(?:\s*[.;].*)?')
ORANGE = '\x1b[38;2;255;165;0m'



def precondition(command, env):
    if command in ('runtime-tests-browser', 'runtime-tests-load', 'runtime-tests-lighthouse') and not env.get('WEBAPP_BASE_URL'):
        return 'WEBAPP_BASE_URL absente ; préparer un serveur de test séparément.'
    if command == 'internal-tests-components' and env.get('GD_TARGET', 'showcase-immobilier') != 'dashboard':
        return 'Le pilote de composants est disponible uniquement avec TARGET=dashboard.'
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
    if command.startswith('conventions-tests-webapp-code-duplication-'):
        target, profile = 'webapp', ''
    else:
        target = ('Codebase Integrity' if command in ('conventions-tests-docs', 'internal-tests-verifiers', 'internal-tests-integrity-protection')
                  else env.get('GD_TARGET') or 'showcase-immobilier')
        profile = env.get('PROFILE', '')
    control = META[command]
    color = supports_color(sys.stdout, env)
    verbose = env.get('VERBOSE') == '1'
    grouped = verbose and (command.startswith('conventions-tests-') or command in (
        'internal-tests-demand-management', 'internal-tests-verifiers',
    ))
    group_started = False
    informative = []
    context = f'{command} | {target}' + (f' | {profile}' if profile else '')
    def say(status, message, tone='blue'):
        print(paint(f'[{context}] {status} — {message}', tone, color), flush=True)
    def relay_line(line):
        nonlocal group_started
        line = ANSI.sub('', line)
        if not grouped:
            say('OUTIL', line, 'gray')
            return
        if line.startswith(TEST_GROUP) and line[len(TEST_GROUP):].strip():
            say('TESTS', line[len(TEST_GROUP):], 'gray')
            group_started = True
            return
        total = TEST_TOTAL.fullmatch(line.strip())
        if not group_started and line.strip():
            say('TESTS', control.subject, 'gray')
            group_started = True
        if total:
            print(paint(line, 'brand', color), flush=True)
        else:
            print(paint(line, 'gray', color) if line else '', flush=True)
        warning = TEST_WARNINGS.fullmatch(line.strip())
        if warning and int(warning[1]):
            count = int(warning[1])
            informative.append(f'{count} avertissement{"s" if count != 1 else ""} à relire')

    print('\n' + paint('═' * 88, 'brand', color), flush=True)
    print(paint(f'NOM — make {command}', 'brand', color), flush=True)
    print()
    print(paint('DESCRIPTION', 'brand', color), flush=True)
    print(paint(textwrap.fill(control.description, width=88), 'brand', color), flush=True)
    print(paint('─' * 88, 'gray', color), flush=True)
    for label, value in zip(('Catégorie', 'Type de contrôle', 'Ce qu’on vérifie', 'Commandes Make', 'Outils', 'Niveau'),
                            (control.category, control.kind, control.subject, f'make {command}', control.tools, control.level)):
        print(paint(f'{label:18}', 'gray', color) + ' │ ' + value, flush=True)
    print('Cible              │ ' + target + (f' ; profil {profile}' if profile else ''), flush=True)
    print(paint('═' * 88, 'brand', color), flush=True)
    directory = Path(report_root) if report_root else ROOT / 'webapp/.tmp/quality/console'
    directory.mkdir(parents=True, exist_ok=True)
    session = Path(tempfile.mkdtemp(prefix=command + '-', dir=directory))
    log = session / 'output.log'
    start = time.monotonic()
    missing = precondition(command, env)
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
                        relay_line(line)
                    if final and pending:
                        relay_line(pending)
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
    concise = raw.splitlines() if command == 'internal-tests-integrity-protection' else details(raw, bool(code))
    for line in ([] if missing or verbose else concise):
        say('DÉTAIL', line, 'gray')
    if command == 'conventions-tests-docs' and not verbose:
        for line in raw.splitlines():
            if line.strip().startswith('Information :'):
                say('INFO', line.strip(), 'yellow')
    # Pas de total d’avertissements inventé à partir des logs des fixtures.
    warnings = [line.strip() for line in raw.splitlines() if re.search(r'\d+ (avertissements à relire|garde\(s\).*revue|occurrence\(s\).*revue)', line)]
    if not grouped:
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
    if warnings and not grouped:
        say('AVERTISSEMENTS', 'Signalements à relire ; décompte global non consolidé.', 'yellow')
    say('RAPPORT', str(log), 'gray')
    if informative:
        summary = 'AVERTISSEMENTS — ' + ' ; '.join(dict.fromkeys(informative))
        print(f'{ORANGE}{summary}\x1b[0m' if color else summary, flush=True)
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
