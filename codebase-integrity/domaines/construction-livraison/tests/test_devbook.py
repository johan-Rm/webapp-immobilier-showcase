"""Contrats des métadonnées et traces, dans des dépôts Git jetables."""
import importlib.util
from pathlib import Path
import tempfile
import subprocess
import unittest
import json
import hashlib

spec = importlib.util.spec_from_file_location('check_devbook', Path(__file__).parents[1] / 'scripts/check_devbook.py')
control = importlib.util.module_from_spec(spec)
spec.loader.exec_module(control)
VALID = '''# Carte

- Demande : DEM-999
- Couche : devops
- Session de création : 01a1d56d-446b-7931-bf53-7687a7d10912
- Branche : demands/DEM-999-sujet
- Worktree : worktree/DEM-999-sujet
- Chemins autorisés : fichier.txt
- Dépendances : aucune

## Verdict humain

Aucun verdict.
'''


class DevbookTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.git('init', '-q')
        self.git('-c', 'user.name=Test', '-c', 'user.email=test@example.invalid', 'commit', '-q', '--allow-empty', '-m', 'base')
        self.base = self.git('rev-parse', 'HEAD').strip()

    def git(self, *args):
        return subprocess.check_output(['git', *args], cwd=self.root, stderr=subprocess.PIPE, text=True)

    def card(self, text=VALID, name='OPS-999-test.md'):
        path = self.root / 'dev-book/tasks' / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        return path

    def verdict(self, record):
        return VALID.replace('Aucun verdict.', '```verdict-json\n' + json.dumps(record) + '\n```')

    def test_valid_pending_card_and_zero_changed_cards(self):
        self.assertEqual(control.check(self.root, self.base), ([], 0))
        self.card()
        self.assertEqual(control.check(self.root, self.base), ([], 1))

    def test_each_missing_metadata_fails_and_fixtures_do_not_supply_it(self):
        for line in VALID.splitlines():
            if line.startswith('- '):
                with self.subTest(line=line):
                    text = VALID.replace(line, '') + '\n```md\n' + line + '\n```'
                    self.assertTrue(control.card_errors(text, self.root, new=True))

    def test_new_card_requires_consistent_request_identity(self):
        for wrong in (VALID.replace('Demande : DEM-999', 'Demande : DEM-998'),
                      VALID.replace('demands/DEM-999-sujet', 'layers/devops'),
                      VALID.replace('worktree/DEM-999-sujet', 'worktree/DEM-999-other'),
                      VALID.replace('Couche : devops', 'Couche : <choisir>'),
                      VALID.replace('- Branche : demands/DEM-999-sujet', '- Branche : demands/DEM-999-sujet\n- Branche : layers/devops')):
            with self.subTest(text=wrong):
                self.assertTrue(control.card_errors(wrong, self.root, new=True))
        self.assertEqual(control.card_errors(VALID, self.root, new=True), [])

    def test_new_worktree_paths_are_statically_bounded(self):
        for path in ('worktree/DEM-999-sujet', '/projet/worktree/DEM-999-sujet',
                     '/projet/repo.worktrees/DEM-999-sujet'):
            card = VALID.replace('worktree/DEM-999-sujet', path)
            self.assertEqual(control.card_errors(card, self.root, new=True), [], path)
        for path in ('/autre/DEM-999-sujet', '/projet/repo.worktrees/../DEM-999-sujet',
                     'ailleurs/DEM-999-sujet', '/projet/.worktrees/DEM-999-sujet'):
            card = VALID.replace('worktree/DEM-999-sujet', path)
            self.assertTrue(control.card_errors(card, self.root, new=True), path)

    def test_current_worktree_reference_requires_matching_directory(self):
        card = VALID.replace('worktree/DEM-999-sujet', '.')
        self.assertEqual(control.card_errors(card, self.root / 'DEM-999-sujet', new=True), [])
        self.assertTrue(control.card_errors(card, self.root / 'DEM-998-autre', new=True))

    def test_historical_card_can_be_updated_without_new_identity(self):
        legacy = VALID.replace('- Demande : DEM-999\n', '').replace('- Couche : devops\n', '')
        legacy = legacy.replace('demands/DEM-999-sujet', 'layers/devops')
        legacy = legacy.replace('worktree/DEM-999-sujet', 'worktree/devops')
        self.card(legacy)
        self.git('add', '.')
        self.git('-c', 'user.name=Test', '-c', 'user.email=test@example.invalid', 'commit', '-qm', 'legacy')
        base = self.git('rev-parse', 'HEAD').strip()
        self.card(legacy + '\nPrécision historique.\n')
        self.assertEqual(control.check(self.root, base), ([], 1))

    def test_historical_unstructured_verdict_is_preserved_only_for_link_changes(self):
        legacy = VALID.replace('## Verdict humain', '[Convention](ancien/README.md)\n\n## Verdict humain').replace('Aucun verdict.', 'Validé historiquement.')
        self.card(legacy)
        self.git('add', '.')
        self.git('-c', 'user.name=Test', '-c', 'user.email=test@example.invalid', 'commit', '-qm', 'historique')
        base = self.git('rev-parse', 'HEAD').strip()
        self.card(legacy.replace('ancien/README.md', 'nouveau/convention.md'))
        self.assertEqual(control.check(self.root, base), ([], 1))
        self.card(legacy.replace('Validé historiquement.', 'Validé autrement.'))
        self.assertTrue(any('verdict non structuré' in error for error in control.check(self.root, base)[0]))
        altered_verdict = legacy.replace('Validé historiquement.', 'Validé [preuve](originale.md).')
        self.assertFalse(control.only_link_targets_changed(altered_verdict, altered_verdict.replace('originale.md', 'autre.md')))

    def test_unknown_verdict_fails_without_inventing_a_decision(self):
        self.assertTrue(control.card_errors(VALID.replace('Aucun verdict.', 'Validé.'), self.root))
        self.assertTrue(control.card_errors(VALID.replace('## Verdict humain', '## Autre'), self.root))

    def test_git_reference_and_scope(self):
        record = {'decision': 'validé', 'portee': 'Cette carte', 'contenu': {'type': 'git', 'valeur': self.base}}
        self.assertEqual(control.card_errors(self.verdict(record), self.root), [])
        for value in ('HEAD', 'f' * 40):
            record['contenu']['valeur'] = value
            self.assertTrue(control.card_errors(self.verdict(record), self.root))
        record.pop('portee')
        self.assertTrue(control.card_errors(self.verdict(record), self.root))

    def test_checksum_detects_changed_content(self):
        proof = self.root / 'proof.txt'
        proof.write_text('contenu examiné')
        record = {'decision': 'validé', 'portee': 'Cette carte', 'contenu': {'type': 'sha256', 'valeur': hashlib.sha256(proof.read_bytes()).hexdigest(), 'fichier': 'proof.txt'}}
        self.assertEqual(control.card_errors(self.verdict(record), self.root), [])
        proof.write_text('autre contenu')
        self.assertTrue(control.card_errors(self.verdict(record), self.root))
        record['contenu']['fichier'] = '../proof.txt'
        self.assertTrue(control.card_errors(self.verdict(record), self.root))

    def test_deleted_and_renamed_cards_fail_but_unchanged_history_is_not_reinterpreted(self):
        path = self.card('# Ancienne carte')
        self.git('add', '.')
        self.git('-c', 'user.name=Test', '-c', 'user.email=test@example.invalid', 'commit', '-qm', 'carte')
        base = self.git('rev-parse', 'HEAD').strip()
        self.assertEqual(control.check(self.root, base), ([], 0))
        path.rename(path.with_name('OPS-998-renamed.md'))
        errors, _ = control.check(self.root, base)
        self.assertTrue(any('suppression ou renommage' in e for e in errors))

    def test_changed_card_is_checked_including_staged_content(self):
        self.card()
        self.git('add', '.')
        self.git('-c', 'user.name=Test', '-c', 'user.email=test@example.invalid', 'commit', '-qm', 'carte')
        base = self.git('rev-parse', 'HEAD').strip()
        self.card('# Carte incomplète')
        self.git('add', '.')
        self.assertTrue(control.check(self.root, base)[0])

    def test_missing_base_and_symbolic_card_fail(self):
        with self.assertRaises(ValueError):
            control.check(self.root, 'HEAD')
        path = self.card()
        path.unlink()
        target = self.root / 'elsewhere'
        target.write_text(VALID)
        path.symlink_to(target)
        self.assertTrue(control.check(self.root, self.base)[0])


if __name__ == '__main__':
    unittest.main()
