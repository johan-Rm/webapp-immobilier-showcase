import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

SPEC = importlib.util.spec_from_file_location('agent_references', Path(__file__).parents[1] / 'scripts/check_agent_references.py')
checker = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(checker)


class AgentReferencesTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / '.codex').mkdir()
        (self.root / '.github/agents').mkdir(parents=True)
        (self.root / 'doc.md').write_text('doc')
        (self.root / '.codex/config.toml').write_text('[document_references]\nproject=["doc.md"]\nglobal=["~/missing"]\n')
        self.hooks = {'hooks': {'UserPromptSubmit': [{'hooks': [{'type': 'command', 'command': 'printf documents pertinents'}]}]}}
        self.write_hooks()
        for agent in checker.AGENTS:
            (self.root / agent).write_text('lis impérativement `.codex/config.toml`')

    def write_hooks(self):
        (self.root / '.codex/hooks.json').write_text(json.dumps(self.hooks))

    def test_valid_and_missing_global_is_informative(self):
        errors, warnings = checker.check(self.root, self.root)
        self.assertEqual(errors, [])
        self.assertEqual(len(warnings), 1)

    def test_missing_local_and_unreadable_local(self):
        (self.root / 'doc.md').unlink()
        self.assertTrue(checker.check(self.root, self.root)[0])
        (self.root / 'doc.md').mkdir()
        self.assertTrue(checker.check(self.root, self.root)[0])

    def test_invalid_toml_and_escaping_paths(self):
        (self.root / '.codex/config.toml').write_text('invalid = [')
        self.assertTrue(checker.check(self.root, self.root)[0])
        (self.root / '.codex/config.toml').write_text('[document_references]\nproject=["../other"]\nglobal=["~/../other"]')
        self.assertEqual(len(checker.check(self.root, self.root)[0]), 2)

    def test_missing_hook_or_instruction(self):
        self.hooks['hooks']['UserPromptSubmit'] = []
        self.write_hooks()
        (self.root / checker.AGENTS[0]).write_text('sans instruction')
        self.assertEqual(len(checker.check(self.root, self.root)[0]), 2)

    def test_global_home_expansion(self):
        (self.root / 'missing').write_text('ok')
        self.assertEqual(checker.check(self.root, self.root), ([], []))


if __name__ == '__main__':
    unittest.main()
