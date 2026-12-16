"""Le catalogue correspond aux cibles publiques sans lancer de recette."""

from collections import Counter
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'commun'))
import check_catalog as catalog
from check_presentation import META, ROOT


class CatalogueTest(unittest.TestCase):
    def test_catalogue_covers_public_recipes_without_running_them(self):
        with patch.object(subprocess, 'Popen') as launch:
            manual = catalog.catalogue(ROOT)
        launch.assert_not_called()
        names = re.findall(r'^  make ([a-z0-9-]+) —', manual, re.MULTILINE)
        expected = set(catalog.declared_targets(ROOT))
        displayed_tests = [name for name in names if name.startswith(catalog.PREFIXES)]
        self.assertEqual(len(displayed_tests), 36)
        self.assertEqual(len(names), len(set(names)))
        self.assertLessEqual(set(names), expected)
        for name in ('dev-playwright', 'preprod-check', 'checks-image-prepare', 'checks-image-rebuild'):
            self.assertIn(name, names)
        self.assertNotIn('conventions-tests-frontend-check', names)
        self.assertNotIn('test-unit', names)

    def test_inactive_recipes_require_neither_fixtures_nor_image(self):
        manual = catalog.catalogue(ROOT)
        for name in ('internal-tests-mutation-extended', 'runtime-tests-saas-api-load'):
            block = re.search(rf'^  make {name} — Inactif\n(?:    .*\n)*', manual, re.MULTILINE)
            self.assertIsNotNone(block)
            self.assertIn('aucun test exécuté', block[0])
            self.assertIn('Cible et prérequis : Aucun', block[0])
            self.assertNotIn('WEBAPP_BASE_URL', block[0])
            self.assertNotIn('Image des contrôles', block[0])

    def test_sonar_preview_is_distinct_from_real_analysis(self):
        manual = catalog.catalogue(ROOT)
        self.assertIn('make third-party-tests-sonar — Service distant', manual)
        self.assertIn('make third-party-tests-sonar-preview — Aperçu local', manual)
        text = ' '.join(manual.split())
        self.assertIn('ne lance ni ne soumet d’analyse', text)
        self.assertIn('suit son traitement pendant 120 s au maximum', text)
        self.assertIn('verdict informatif du Quality Gate', text)

    def test_missing_duplicate_and_alias_entries_are_reported(self):
        metadata = {'conventions-tests-docs': META['conventions-tests-docs']}
        catalog.validate_catalogue(
            Counter({'conventions-tests-docs': 1, 'conventions-tests-docs-check': 1}),
            metadata,
        )
        for counts, entries, message in (
            ({'conventions-tests-docs': 1, 'conventions-tests-other': 1}, metadata,
             'Cibles absentes du catalogue : conventions-tests-other'),
            ({'conventions-tests-docs': 2}, metadata,
             'Cibles déclarées plusieurs fois : conventions-tests-docs'),
            ({'conventions-tests-docs': 1, 'conventions-tests-docs-check': 1},
             {**metadata, 'conventions-tests-docs-check': metadata['conventions-tests-docs']},
             'Entrées sans cible publique : conventions-tests-docs-check'),
        ):
            with self.subTest(message=message), self.assertRaisesRegex(ValueError, message):
                catalog.validate_catalogue(Counter(counts), entries)

    def test_scanner_ignores_comments_phony_recipes_macros_and_assignments(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'infra/make').mkdir(parents=True)
            (root / 'Makefile').write_text('include infra/make/Makefile.dev\n', encoding='utf-8')
            (root / 'infra/make/Makefile.dev').write_text(
                '# runtime-tests-comment: is not a declaration\n'
                '.PHONY: runtime-tests-phony\n'
                'runtime-tests-variable := ignored\n'
                'define macro\n'
                'runtime-tests-template: ignored\n'
                'endef\n'
                'runtime-tests-a runtime-tests-b: other-target\n'
                '\t@printf "runtime-tests-in-recipe:\\n"\n'
                '\t@printf "\\\n'
                'runtime-tests-continuation:"\n',
                encoding='utf-8',
            )
            self.assertEqual(
                catalog.declared_targets(root),
                Counter({'runtime-tests-a': 1, 'runtime-tests-b': 1}),
            )


if __name__ == '__main__':
    unittest.main()
