"""Tests du garde-fou README, en mémoire et dans un dépôt Git temporaire."""
from pathlib import Path
import sys
import tempfile
import unittest
import subprocess
from unittest.mock import patch
from contextlib import redirect_stdout, redirect_stderr
import io

scripts = Path(__file__).parents[1] / 'scripts'
sys.path.insert(0, str(scripts))
import check_readmes as checker

VALID = '''# Dossier

## Rôle et responsabilités

- Expliquer les responsabilités.

## Conventions techniques

### Convention lisible

Décrire le comportement attendu.

- Préciser son périmètre.
'''


class ReadmesTest(unittest.TestCase):
    def test_compliant_with_nested_examples_and_other_sections(self):
        self.assertEqual(checker.readme_errors(VALID + '\n#### Exemple\n\n```md\n# Faux titre\n```\n\n#### Précision\n\nContenu.\n'), [])

    def test_links_paths_and_temporary_content_are_rejected_everywhere(self):
        for text in ('[Guide](guide.md)', 'https://example.test', '<a href="guide">Guide</a>', '../source', 'scripts/check.py', '/home/personne', '2026-11-15', 'DEM-011', '130 tests réussis', 'Actuellement disponible', 'a' * 40):
            with self.subTest(text=text):
                self.assertTrue(checker.readme_errors(VALID + '\n' + text))
                self.assertTrue(checker.readme_errors(VALID + '\n```text\n' + text + '\n```'))

    def test_additional_readme_sections_are_rejected(self):
        self.assertTrue(checker.readme_errors(VALID + '\n## Commandes\n'))

    def test_missing_description_variants(self):
        for body in ('', '- Règle sans description.', '> Citation.', '| Table |', '[Renvoi](README.md)', '<!-- Commentaire -->', '    code_indenté()', '```sh\ncommande\n```\nTexte après exemple.'):
            with self.subTest(body=body):
                text = VALID.split('Décrire')[0] + body
                self.assertTrue(any('description' in msg for _, msg in checker.readme_errors(text)))

    def test_each_convention_needs_its_description(self):
        errors = checker.readme_errors(VALID + '\n### Autre\n\n- Détail.\n')
        self.assertTrue(any('description' in msg for _, msg in errors))

    def test_direct_conventions_and_wrong_heading_depth(self):
        for text in (VALID.replace('### Convention lisible\n\n', ''), VALID.replace('### Convention lisible', '#### Convention lisible')):
            with self.subTest(text=text):
                self.assertTrue(checker.readme_errors(text))

    def test_required_unique_headings_and_order(self):
        for text in (VALID.replace('# Dossier', 'Introduction'), VALID + '\n# Autre\n', VALID + '\n## Conventions techniques\n', VALID.replace('## Rôle et responsabilités', '## Autre'), VALID.replace('## Rôle et responsabilités', '## TEMP').replace('## Conventions techniques', '## Rôle et responsabilités').replace('## TEMP', '## Conventions techniques')):
            with self.subTest(text=text):
                self.assertTrue(checker.readme_errors(text))

    def test_responsibilities_are_a_list_without_links(self):
        for text in (VALID.replace('- Expliquer les responsabilités.', 'Un paragraphe.'), VALID.replace('- Expliquer les responsabilités.', '- [Renvoi](README.md)')):
            with self.subTest(text=text):
                self.assertTrue(checker.readme_errors(text))

    def test_fenced_and_commented_headings_do_not_count(self):
        self.assertEqual(checker.readme_errors(VALID + '\n~~~md\n# Faux\n~~~\n<!--\n# Faux\n-->\n'), [])

    def test_discovery_accepts_conventions_and_rejects_non_root_readmes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'README.md').write_text('# Projet')
            conventions = root / 'docs/10.conventions-techniques'
            conventions.mkdir(parents=True)
            (conventions / 'infra').mkdir()
            (conventions / 'infra/README.md').write_text(VALID)
            paths = [Path('README.md'), Path('docs/10.conventions-techniques/infra/README.md')]
            self.assertEqual(checker.check_readmes(root, paths), ([], 1))
            nested = root / 'infra/README.md'
            nested.parent.mkdir()
            nested.symlink_to('../docs/10.conventions-techniques/infra/README.md')
            errors, _ = checker.check_readmes(root, paths + [Path('infra/README.md')])
            self.assertEqual(errors, [])
            nested.unlink()
            nested.write_text(VALID)
            self.assertTrue(checker.check_readmes(root, paths + [Path('infra/README.md')])[0])
            (conventions / 'infra/README.md').write_text('# Incomplet')
            self.assertTrue(checker.check_readmes(root, paths)[0])

    def test_symlink_convention_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'README.md').write_text('# Projet')
            folder = root / 'docs/10.conventions-techniques'
            folder.mkdir(parents=True)
            (folder / 'infra').mkdir()
            (folder / 'infra/README.md').symlink_to(root / 'README.md')
            errors, _ = checker.check_readmes(root, [Path('README.md'), Path('docs/10.conventions-techniques/infra/README.md')])
            self.assertTrue(any('symbolique' in error for error in errors))

    def test_untracked_conventions_and_readmes_are_discovered(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            subprocess.run(['git', 'init', '-q', directory], check=True)
            (root / 'README.md').write_text('# Projet')
            folder = root / 'docs/10.conventions-techniques'
            folder.mkdir(parents=True)
            (folder / 'infra.md').write_text(VALID)
            with patch.object(checker, 'REPO_ROOT', root), redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
                self.assertEqual(checker.main(), 0)
                (folder / 'infra.md').write_text('# Convention incomplète')
                self.assertEqual(checker.main(), 1)
                (folder / 'infra.md').write_text(VALID)
                (root / 'readme.MD').write_text('# Supplément')
                self.assertEqual(checker.main(), 1)


if __name__ == '__main__':
    unittest.main()
