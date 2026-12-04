"""Protéger les conteneurs de fixtures contre les suppressions étrangères."""
import json
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'infra/scripts'))
import fixture_container


class TestContainerRecovery(unittest.TestCase):
    def response(self, status, foreign=False, service='verify'):
        labels = {'com.docker.compose.service': service,
                  'com.docker.compose.oneoff': 'True',
                  'com.docker.compose.project.working_dir': '/foreign' if foreign else str(ROOT)}
        return subprocess.CompletedProcess([], 0,
            '|'.join(map(json.dumps, [{'Status': status}, True, labels])), '')

    def test_recovers_created_and_exited_without_force_or_volumes(self):
        for state in ('created', 'exited', 'dead'):
            with patch.object(fixture_container.subprocess, 'run', side_effect=[self.response(state),
                      subprocess.CompletedProcess([], 0)]) as call:
                self.assertFalse(fixture_container.prepare_test_container(ROOT, 'owned'))
                self.assertEqual(call.call_args.args[0], ['docker', 'rm', 'owned'])

    def test_preserves_running_and_foreign(self):
        with patch.object(fixture_container.subprocess, 'run', return_value=self.response('running')) as call:
            self.assertTrue(fixture_container.prepare_test_container(ROOT, 'owned'))
            self.assertEqual(call.call_count, 1)
        with patch.object(fixture_container.subprocess, 'run', return_value=self.response('running', service='app-test')) as call:
            self.assertTrue(fixture_container.prepare_test_container(ROOT, 'owned'))
            self.assertEqual(call.call_count, 1)
        with patch.object(fixture_container.subprocess, 'run', return_value=self.response('created', True, 'app-test')) as call:
            with self.assertRaises(ValueError):
                fixture_container.prepare_test_container(ROOT, 'owned')
            self.assertEqual(call.call_count, 1)

    def test_distinguishes_absent_container_from_daemon_error(self):
        with patch.object(fixture_container.subprocess, 'run', return_value=subprocess.CompletedProcess([], 1, '', 'error: no such object: owned')) as call:
            self.assertFalse(fixture_container.prepare_test_container(ROOT, 'owned'))
            self.assertEqual(call.call_count, 1)
        with patch.object(fixture_container.subprocess, 'run', return_value=subprocess.CompletedProcess([], 1, '', 'No such object: owned')):
            self.assertFalse(fixture_container.prepare_test_container(ROOT, 'owned'))
        with patch.object(fixture_container.subprocess, 'run', return_value=subprocess.CompletedProcess([], 1, '', 'permission denied')):
            with self.assertRaises(ValueError):
                fixture_container.prepare_test_container(ROOT, 'owned')


if __name__ == '__main__':
    unittest.main()
