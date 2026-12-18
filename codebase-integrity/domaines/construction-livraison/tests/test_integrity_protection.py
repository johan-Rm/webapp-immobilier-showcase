"""Tester les décisions sur des historiques Git jetables."""
from pathlib import Path
import os
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts/check_integrity_protection.py'
BRANCH = 'demands/DEM-001-exemple'
DEMAND = 'dev-book/demand/DEM-001-exemple.md'
VALID = f'# DEM-001 — Exemple\n- Branche : `{BRANCH}`\n- Type : consolidation\n'


class IntegrityProtectionTest(unittest.TestCase):
    def git(self, *args):
        return subprocess.check_output(['git', *args], cwd=self.root, text=True).strip()

    def commit(self, files):
        for name, content in files.items():
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content)
        self.git('add', '-A')
        self.git('commit', '-qm', 'exemple')
        return self.git('rev-parse', 'HEAD')

    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.git('init', '-q', '-b', 'develop')
        self.git('config', 'user.name', 'Test')
        self.git('config', 'user.email', 'test@example.org')
        self.base = self.commit({'AGENTS.md': 'base', 'codebase-integrity/a': 'a', 'source': 'b'})
        self.git('switch', '-qc', BRANCH)

    def verify(self, code, *args, verbose=False):
        result = subprocess.run([sys.executable, '-I', SCRIPT, *args], cwd=self.root,
                                text=True, capture_output=True, env=dict(os.environ, VERBOSE=str(int(verbose))))
        self.assertEqual(result.returncode, code, result.stderr)
        return result.stdout + result.stderr

    def test_unprotected_without_demand(self):
        self.commit({'webapp/AGENTS.md': '', '.github/agents-old/a': '', 'codebase-integrity2/a': ''})
        self.verify(0)

    def test_both_rename_directions_and_full_range(self):
        (self.root / 'codebase-integrity/a').rename(self.root / 'outside')
        (self.root / 'source').rename(self.root / 'codebase-integrity/in')
        self.commit({'webapp/page': 'page'})
        self.commit({'.github/agents/futur agent.md': '', 'AGENTS.md': 'modifié'})
        errors = self.verify(1)
        for expected in ('absente', 'codebase-integrity/a', 'codebase-integrity/in',
                         '.github/agents/futur agent.md', 'AGENTS.md'):
            self.assertIn(expected, errors)

    def test_committed_metadata_and_ci_revisions(self):
        (self.root / 'codebase-integrity/a').unlink()
        head = self.commit({DEMAND: VALID})
        (self.root / DEMAND).write_text('non commité')
        self.verify(0)
        self.commit({'dev-book/demand/DEM-001-autre.md': VALID})
        self.assertIn('ambiguë', self.verify(1))
        self.verify(0, '--base', self.base, '--head', head, '--branch', BRANCH)

    def test_inconsistent_metadata(self):
        for document, reason in (
            (VALID.replace('consolidation', 'développement'), 'consolidation requis'),
            (VALID.replace(BRANCH, BRANCH + '-autre'), 'incohérente'),
            (VALID.replace('# DEM-001', '# DEM-002'), 'incohérent'),
            (VALID.split('- Type')[0], 'absent'),
            (VALID + '- Type : développement\n', 'ambigu'),
            (VALID + f'- Branche : {BRANCH}\n', 'ambigu'),
        ):
            with self.subTest(document=document):
                self.commit({DEMAND: document, 'AGENTS.md': 'modifié'})
                self.assertIn(reason, self.verify(1))

    def test_invalid_branch_and_missing_history(self):
        self.commit({'AGENTS.md': 'modifié', DEMAND: VALID})
        self.assertIn('invalide', self.verify(1, '--branch', 'feature'))
        self.verify(1, '--base', 'missing')

    def test_verbose_explains_each_decision(self):
        output = self.verify(0, verbose=True)
        for expected in (BRANCH, 'cible : develop', 'Commits analysés : 0', 'Fichiers modifiés : 0',
                         'Chemins protégés : 0', 'lecture de la demande inutile'):
            self.assertIn(expected, output)
        self.commit({DEMAND: VALID, 'AGENTS.md': 'modifié'})
        output = self.verify(0, verbose=True)
        for expected in ('Commits analysés : 1', 'Fichiers modifiés : 2', 'Chemins protégés : 1',
                         'AGENTS.md', 'Demande identifiée : DEM-001', "Type déclaré : 'consolidation'",
                         'contribution autorisée'):
            self.assertIn(expected, output)
        self.assertNotIn('Commits analysés', self.verify(0))
        self.commit({DEMAND: VALID.replace('consolidation', 'développement')})
        output = self.verify(1, verbose=True)
        self.assertIn("Type déclaré : 'développement'", output)
        self.assertIn('contribution refusée', output)
        self.assertEqual(output.count('AGENTS.md'), 1)
