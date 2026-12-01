"""Vérifier la lecture des espaces Git sans modifier le dépôt utilisateur."""
from pathlib import Path
import subprocess
import tempfile
import unittest
import sys

SCRIPTS = Path(__file__).resolve().parents[1] / 'scripts'
sys.path.insert(0, str(SCRIPTS))
import worktrees as wt


class Worktrees(unittest.TestCase):
    def test_context_discovers_worktrees_and_paths_with_spaces(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder) / 'projet avec espaces'
            root.mkdir()
            subprocess.run(['git', 'init', '-q', '-b', 'develop', str(root)], check=True)
            wt.git(root, 'config', 'user.name', 'Test')
            wt.git(root, 'config', 'user.email', 'test@example.invalid')
            wt.git(root, 'commit', '--allow-empty', '-qm', 'base')
            tree = Path(folder) / 'autre espace'
            wt.git(root, 'worktree', 'add', '-b', 'demands/DEM-999-test', str(tree), 'develop')
            principal, records = wt.context(tree)
            self.assertEqual(principal, root.resolve())
            self.assertIn(str(tree), [record['worktree'] for record in records])
            self.assertEqual(wt.git(tree, 'branch', '--show-current'), 'demands/DEM-999-test')

    def test_git_refuses_invalid_command(self):
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaises(ValueError):
                wt.git(Path(folder), 'rev-parse', '--show-toplevel')


if __name__ == '__main__':
    unittest.main()
