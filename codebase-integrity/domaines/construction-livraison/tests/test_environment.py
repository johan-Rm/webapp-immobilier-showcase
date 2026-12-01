"""Contrôler la sécurité des destinations locales dans un dossier temporaire."""
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from environment import inside


class Environments(unittest.TestCase):
    def test_inside_accepts_local_destination_and_refuses_escape(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve() / 'tree'
            root.mkdir()
            self.assertEqual(inside(root, 'webapp/.data'), root / 'webapp/.data')
            with self.assertRaises(ValueError):
                inside(root, '../outside')

    def test_inside_refuses_symlink_destination(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve() / 'tree'
            root.mkdir()
            (root / 'link').symlink_to(Path(folder))
            with self.assertRaises(ValueError):
                inside(root, 'link/data')


if __name__ == '__main__':
    unittest.main()
