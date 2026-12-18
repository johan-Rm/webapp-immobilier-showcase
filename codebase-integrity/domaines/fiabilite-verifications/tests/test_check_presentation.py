"""La présentation contextualise sans transformer un échec en réussite."""
from contextlib import redirect_stdout
import io
import json
import os
import subprocess
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'commun'))
import check_presentation as presentation


class PresentationTest(unittest.TestCase):
    def test_lighthouse_displays_scores_from_the_current_successful_report(self):
        for profile in ('mobile', 'desktop'):
            for mode in ('valid', 'missing', 'invalid', 'failed'):
                with self.subTest(profile=profile, mode=mode), tempfile.TemporaryDirectory() as directory:
                    root = Path(directory)
                    report = root / 'webapp/.tmp/quality/lighthouse' / f'showcase-immobilier-{profile}-123'
                    report.mkdir(parents=True)
                    data = {
                        'target': 'showcase-immobilier', 'profile': profile,
                        'results': [{'route': {'path': '/fr'}, 'median': {'scores': {
                            'performance': 1, 'accessibility': .96, 'best-practices': .42, 'seo': .69,
                        }}}],
                    }
                    if mode != 'missing':
                        (report / 'summary.json').write_text(json.dumps(data) if mode != 'invalid' else '{')
                    announced = f'Rapports : /workspace/{report.relative_to(root)}'
                    status = 7 if mode == 'failed' else 0
                    argv = [sys.executable, '-c', f'import sys; print({announced!r}); sys.exit({status})']
                    env = {'PROFILE': profile, 'WEBAPP_BASE_URL': 'http://127.0.0.1:19856', 'NO_COLOR': '1'}
                    output = io.StringIO()
                    with patch.object(presentation, 'ROOT', root), redirect_stdout(output):
                        result = presentation.run('runtime-tests-lighthouse', argv, env)
                        if mode == 'valid':
                            rendered, = presentation.lighthouse_scores(announced, 'showcase-immobilier', profile, True)
                            for color, score in ((32, '100'), (31, ' 42'), (33, ' 69')):
                                self.assertIn(f'\x1b[{color}m{score}/100', rendered)
                    self.assertEqual(result['exit_code'], status)
                    terminal = output.getvalue()
                    self.assertNotIn('\x1b', terminal)
                    self.assertEqual('SCORES MÉDIANS' in terminal, mode == 'valid')
                    self.assertEqual('Scores médians indisponibles' in terminal, mode in ('missing', 'invalid'))
                    if mode == 'valid':
                        for line in ('Performance       100/100', 'Accessibilité      96/100',
                                     'Bonnes pratiques   42/100', 'SEO                69/100'):
                            self.assertIn(line, terminal)

    def test_status_code_context_and_persistent_plain_report(self):
        for status in (0, 7):
            with self.subTest(status=status), tempfile.TemporaryDirectory() as directory:
                output = io.StringIO()
                command = [sys.executable, '-c', f'import sys; print("\\x1b[31mError: exemple\\x1b[0m"); sys.exit({status})']
                with redirect_stdout(output):
                    result = presentation.run('conventions-tests-docs', command, {'GD_TARGET': 'client2-immobilier'}, directory)
                self.assertEqual(result['exit_code'], status)
                self.assertEqual(result['status'], 'ÉCHEC' if status else 'RÉUSSI')
                self.assertIn('[conventions-tests-docs | Codebase Integrity]', output.getvalue())
                for title in ('Catégorie', 'Type de contrôle', 'Ce qu’on vérifie', 'Commandes Make', 'Outils', 'Niveau'):
                    self.assertIn(title, output.getvalue())
                log = Path(result['log'])
                self.assertNotIn('\033[', log.read_text())
                self.assertIn('Error: exemple', log.read_text())
                self.assertEqual(json.loads(log.with_name('result.json').read_text())['exit_code'], status)
                self.assertIsNone(result['warning_count'])

    def test_document_reference_information_is_visible_without_verbose(self):
        with tempfile.TemporaryDirectory() as directory:
            output = io.StringIO()
            argv = [sys.executable, '-c', 'print("Information : source globale absente")']
            with redirect_stdout(output):
                result = presentation.run('conventions-tests-docs', argv, {}, directory)
            self.assertEqual(result['exit_code'], 0)
            self.assertIn('Information : source globale absente', output.getvalue())

    def test_transverse_commands_display_codebase_integrity_for_any_target(self):
        for command in ('conventions-tests-docs', 'internal-tests-verifiers', 'internal-tests-integrity-protection'):
            for env in ({}, {'GD_TARGET': 'dashboard'}):
                with self.subTest(command=command, env=env), tempfile.TemporaryDirectory() as directory:
                    output = io.StringIO()
                    with redirect_stdout(output):
                        result = presentation.run(command, [sys.executable, '-c', 'pass'], env, directory)
                    self.assertEqual(result['target'], 'Codebase Integrity')
                    self.assertIn('Cible              │ Codebase Integrity', output.getvalue())
                    self.assertIn(f'[{command} | Codebase Integrity]', output.getvalue())
        with tempfile.TemporaryDirectory() as directory:
            with redirect_stdout(io.StringIO()):
                result = presentation.run('internal-tests-unit', [sys.executable, '-c', 'pass'], {'GD_TARGET': 'dashboard'}, directory)
            self.assertEqual(result['target'], 'dashboard')

    def test_every_command_has_a_description_and_requirements(self):
        self.assertTrue(all(control.description and control.requirements for control in presentation.META.values()))
        self.assertIn('38;2;168;185;122', presentation.paint('marque', 'brand', True))
        self.assertNotEqual(presentation.paint('x', 'brand', True), presentation.paint('x', 'green', True))
        self.assertEqual(presentation.paint('marque', 'brand', False), 'marque')

    def test_demand_management_make_command_selects_the_three_suites(self):
        root = Path(__file__).resolve().parents[4]
        result = subprocess.run(
            ['make', '-n', '_output-internal-tests-demand-management'],
            cwd=root, text=True, capture_output=True, check=True,
        )
        for name in ('worktree', 'delivery', 'environment'):
            self.assertIn(f'test_demand_{name}.py', result.stdout)
        self.assertEqual(result.stdout.count('python3 -B -m unittest discover'), 3)
        self.assertIn('internal-tests-demand-management', presentation.META)

    def test_verbose_is_opt_in_and_keeps_full_report_and_failure(self):
        for flag in (None, '0', '1'):
            with self.subTest(flag=flag), tempfile.TemporaryDirectory() as directory:
                env = {} if flag is None else {'VERBOSE': flag}
                output = io.StringIO()
                argv = [sys.executable, '-u', '-c',
                        'import sys,time;print("detail-unique",flush=True);time.sleep(.2);print("erreur-unique",file=sys.stderr);sys.exit(7)']
                with redirect_stdout(output):
                    result = presentation.run('internal-tests-unit', argv, env, directory)
                self.assertEqual(result['exit_code'], 7)
                self.assertIn('NOM — make internal-tests-unit', output.getvalue())
                self.assertLess(output.getvalue().index('NOM —'), output.getvalue().index('DESCRIPTION'))
                self.assertIn('DESCRIPTION', output.getvalue())
                self.assertLess(output.getvalue().index('DESCRIPTION'), output.getvalue().index('Catégorie'))
                self.assertIn('─' * 88, output.getvalue())
                self.assertEqual('OUTIL — detail-unique' in output.getvalue(), flag == '1')
                self.assertIn('detail-unique', Path(result['log']).read_text())
                self.assertIn('erreur-unique', Path(result['log']).read_text())

    def test_named_groups_native_totals_and_informative_warning_summary(self):
        cases = (
            ('conforme', 0, ['Total : 2 tests', 'Tests  3 passed (3)', 'Ran 4 tests across 1 file.'], ''),
            ('avertissement', 0, ['1 avertissement à relire.'], '1 avertissement à relire'),
            ('mixte', 7, ['erreur bloquante', '2 avertissements à relire ; 3 exemptions explicites.'],
             '2 avertissements à relire'),
            ('exemption', 0, ['0 avertissement à relire ; 1 exemption explicite.'], ''),
        )
        for name, code, details, warning in cases:
            for color in (False, True):
                with self.subTest(name=name, color=color), tempfile.TemporaryDirectory() as directory:
                    lines = ['Groupe de tests : Vérifier les exemples', 'premier détail', *details]
                    env = {'VERBOSE': '1', 'TERM': 'xterm'}
                    if not color:
                        env['NO_COLOR'] = '1'
                    payload = '\n'.join(lines)
                    argv = [sys.executable, '-c', f'print({payload!r}); raise SystemExit({code})']
                    output = io.StringIO()
                    with redirect_stdout(output), patch.object(output, 'isatty', return_value=True):
                        result = presentation.run('internal-tests-verifiers', argv, env, directory)
                    screen = output.getvalue()
                    plain = presentation.ANSI.sub('', screen)
                    self.assertEqual(result['exit_code'], code)
                    self.assertEqual(plain.count('TESTS — Vérifier les exemples'), 1)
                    self.assertIn('premier détail\n', plain)
                    totals = [line for line in plain.splitlines()
                              if line.startswith(('Total :', 'Tests  ', 'Ran '))]
                    self.assertEqual(totals, details if name == 'conforme' else [])
                    if color:
                        for total in totals:
                            self.assertIn(presentation.paint(total, 'brand', True), screen)
                    else:
                        self.assertEqual(screen, plain)
                    summaries = [line for line in plain.splitlines() if line.startswith('AVERTISSEMENTS —')]
                    self.assertEqual(summaries, ['AVERTISSEMENTS — ' + warning] if warning else [])
                    if warning and color:
                        self.assertIn(presentation.ORANGE + summaries[0], screen)
                    self.assertEqual(Path(result['log']).read_text(), '\n'.join(lines) + '\n')

    def test_verifier_modes_propagate_environment_and_preserve_results(self):
        for verbose in ('0', '1'):
            for status in (0, 7):
                with self.subTest(verbose=verbose, status=status), tempfile.TemporaryDirectory() as directory:
                    command = [sys.executable, '-c',
                               'import os,sys; print("mode=" + os.environ.get("VERBOSE", "")); '
                               'print("parent=" + os.environ.get("CHECK_PRESENTATION_ACTIVE", "")); '
                               f'sys.exit({status})']
                    with redirect_stdout(io.StringIO()):
                        result = presentation.run('internal-tests-verifiers', command, {'VERBOSE': verbose}, directory)
                    self.assertEqual(result['exit_code'], status)
                    log = Path(result['log']).read_text()
                    self.assertIn('mode=' + verbose, log)
                    self.assertIn('parent=1', log)

    def test_verifier_container_receives_presentation_flags(self):
        result = subprocess.run(['make', '-n', '_output-internal-tests-verifiers', 'VERBOSE=1'],
                                cwd=presentation.ROOT, env={**os.environ, 'GITHUB_ACTIONS': 'false'},
                                capture_output=True, text=True, check=True)
        command = next(line for line in result.stdout.splitlines() if ' --entrypoint bun verify ' in line)
        self.assertIn(' -e VERBOSE ', command)
        self.assertIn(' -e CHECK_PRESENTATION_ACTIVE ', command)

    def test_nested_output_is_not_abbreviated_in_verbose_mode(self):
        import run_check_output
        with patch.dict(os.environ, {'VERBOSE': '1', 'CHECK_PRESENTATION_ACTIVE': '1'}), \
             patch.object(run_check_output.subprocess, 'run') as execute:
            execute.return_value.returncode = 7
            self.assertEqual(run_check_output.run('tests-python', ['fake']), 7)
            self.assertNotIn('stdout', execute.call_args.kwargs)
            execute.reset_mock()
            with redirect_stdout(io.StringIO()):
                self.assertEqual(run_check_output.run('conventions', ['fake', '--env-file', '/absent-live-fixture.env']), 2)
            execute.assert_not_called()

    def test_missing_prerequisite_never_launches_process_or_succeeds(self):
        with tempfile.TemporaryDirectory() as directory, patch.object(presentation.subprocess, 'Popen') as launch, redirect_stdout(io.StringIO()):
            result = presentation.run('runtime-tests-browser', ['unused'], {}, directory)
        launch.assert_not_called()
        self.assertEqual(result['status'], 'NON EXÉCUTÉ')
        self.assertEqual(result['exit_code'], 2)

    def test_all_missing_prerequisites_are_explicit(self):
        for name in ('runtime-tests-load', 'runtime-tests-lighthouse', 'internal-tests-components'):
            with self.subTest(command=name):
                self.assertTrue(presentation.precondition(name, {}))
        self.assertIsNone(presentation.precondition('internal-tests-components', {'GD_TARGET': 'dashboard'}))

    def test_runtime_commands_accept_the_same_origin_parameter(self):
        for command in ('runtime-tests-browser', 'runtime-tests-load', 'runtime-tests-lighthouse'):
            with self.subTest(command=command):
                self.assertIsNone(presentation.precondition(
                    command, {'WEBAPP_BASE_URL': 'http://127.0.0.1:19856'},
                ))

    def test_unavailable_executable_is_not_a_test_failure(self):
        with tempfile.TemporaryDirectory() as directory, redirect_stdout(io.StringIO()):
            result = presentation.run('conventions-tests-docs', ['/does-not-exist-presentation'], {}, directory)
        self.assertEqual(result['status'], 'NON EXÉCUTÉ')
        self.assertEqual(result['exit_code'], 2)

    def test_color_respects_no_color_and_non_terminal(self):
        with tempfile.TemporaryDirectory() as directory, redirect_stdout(io.StringIO()) as output:
            presentation.run('runtime-tests-browser', ['unused'], {'NO_COLOR': ''}, directory)
        self.assertNotIn('\033[', output.getvalue())

    def test_logs_remain_complete_when_screen_is_short(self):
        with tempfile.TemporaryDirectory() as directory, redirect_stdout(io.StringIO()) as output:
            result = presentation.run('conventions-tests-docs', [sys.executable, '-c', 'print("verbose\\n" * 1000)'], {}, directory)
            self.assertEqual(Path(result['log']).read_text().count('verbose'), 1000)
        self.assertLess(output.getvalue().count('verbose'), 10)

    def test_interruption_stops_only_the_owned_group(self):
        with tempfile.TemporaryDirectory() as directory, patch.object(presentation.subprocess, 'Popen') as launch, patch.object(presentation.os, 'killpg') as stop, redirect_stdout(io.StringIO()):
            launch.return_value.pid = 12345
            launch.return_value.wait.side_effect = [KeyboardInterrupt, 0]
            result = presentation.run('conventions-tests-docs', ['fake'], {}, directory)
        stop.assert_called_once_with(12345, presentation.signal.SIGTERM)
        self.assertEqual(result['exit_code'], 130)
        self.assertEqual(result['status'], 'INTERROMPU')


if __name__ == '__main__':
    unittest.main()
