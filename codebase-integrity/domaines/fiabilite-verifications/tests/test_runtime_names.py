import importlib.util
from pathlib import Path
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts/check_runtime_names.py'
spec = importlib.util.spec_from_file_location('check_runtime_names', SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class RuntimeNamesTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        for name, required_names in module.REQUIRED.items():
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text('\n'.join(required_names))
        (self.root / 'Makefile').write_text('help:\n\t@echo "Manuel : make codebase-integrity"\n')

    def test_help_refers_to_catalogue_without_listing_runtime_names(self):
        self.assertEqual(module.inspect(self.root), [])

    def test_reference_outside_help_does_not_count(self):
        (self.root / 'Makefile').write_text('help:\n\t@echo "Aide"\nother:\n\t@echo "make codebase-integrity"\n')
        self.assertEqual(module.inspect(self.root), [
            'Renvoi vers make codebase-integrity absent de la cible help du Makefile',
        ])

    def test_missing_active_runtime_name_in_catalogue_metadata(self):
        path = self.root / 'codebase-integrity/commun/check_presentation.py'
        path.write_text(path.read_text().replace('runtime-tests-browser', 'runtime-tests-browser-extra'))
        self.assertEqual(module.inspect(self.root), [
            'Référence runtime-tests-browser absente de codebase-integrity/commun/check_presentation.py',
        ])

    def test_missing_catalogue_entry_point(self):
        path = self.root / 'infra/make/Makefile.ai-development-engineering'
        path.write_text('')
        self.assertEqual(module.inspect(self.root), [
            f'Référence {module.CATALOGUE} absente de infra/make/Makefile.ai-development-engineering',
        ])

    def test_obsolete_name_in_active_reference(self):
        for name in ('Makefile', 'infra/make/Makefile.ai-development-engineering', module.CATALOGUE):
            with self.subTest(name=name):
                path = self.root / name
                original = path.read_text()
                path.write_text(original + '\n# test-browser\n')
                self.assertEqual(module.inspect(self.root), [f'Ancien nom test-browser dans {name}'])
                path.write_text(original)

    def test_required_files_remain_required(self):
        for name in (
            'Makefile',
            'infra/make/Makefile.ai-development-engineering',
            'codebase-integrity/commun/check_catalog.py',
            'infra/make/Makefile.dev',
            'codebase-integrity/commun/check_presentation.py',
            'TEST.md',
        ):
            with self.subTest(name=name):
                path = self.root / name
                original = path.read_text()
                path.unlink()
                self.assertEqual(module.inspect(self.root), [f'Fichier actif absent : {name}'])
                path.write_text(original)

    def test_obsolete_names_in_history_are_excluded(self):
        path = self.root / 'dev-book/tasks/OPS-000-historique.md'
        path.parent.mkdir(parents=True)
        path.write_text('make test-browser\n')
        self.assertEqual(module.inspect(self.root), [])


if __name__ == '__main__':
    unittest.main()
