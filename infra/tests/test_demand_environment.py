"""Allocation locale indépendante de Docker."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import sys
import json
import socket
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import runtime_server
from demand_environment import available, prepare, reserve, run
from demand_worktree import git, open_demand


class DemandEnvironment(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name) / 'repo'
        self.root.mkdir()
        git(self.root, 'init', '-b', 'develop')
        git(self.root, '-c', 'user.name=Tests', '-c', 'user.email=tests@example.invalid',
            'commit', '--allow-empty', '-m', 'base')
        self.first = open_demand(self.root, 'DEM-101', 'develop', 'one')
        self.second = open_demand(self.root, 'DEM-102', 'develop', 'two')

    def test_stable_and_separate_concurrent_allocations(self):
        with patch('demand_environment.available', return_value=True):
            with ThreadPoolExecutor(max_workers=2) as pool:
                first, second = list(pool.map(reserve, (self.first, self.second)))
        self.assertEqual(first, reserve(self.first))
        self.assertEqual(second, reserve(self.second))
        self.assertTrue(set(first['ports']).isdisjoint(second['ports']))
        self.assertNotEqual(first['host_suffix'], second['host_suffix'])

    def test_refuses_corrupt_registry_and_foreign_tree(self):
        (self.root / '.git/aide-demand-environments.json').write_text('[]')
        with self.assertRaisesRegex(ValueError, 'invalide'):
            reserve(self.first)
        with self.assertRaisesRegex(ValueError, 'requise|requis'):
            reserve(self.root)

    def test_rebind_preserves_identity_and_ports(self):
        with patch('demand_environment.available', return_value=True):
            original = dict(reserve(self.first))
        registry = self.root / '.git/aide-demand-environments.json'
        data = json.loads(registry.read_text())
        old = self.root / 'worktree' / self.first.name
        data['DEM-101']['worktree'] = str(old)
        registry.write_text(json.dumps(data))
        with self.assertRaisesRegex(ValueError, 'autre worktree'):
            reserve(self.first)
        with patch('demand_delivery.docker', return_value=''):
            updated = reserve(self.first, rebind=True)
        self.assertEqual(updated['worktree'], str(self.first))
        self.assertEqual(updated['ports'], original['ports'])
        self.assertEqual(updated['host_suffix'], original['host_suffix'])
        self.assertEqual(reserve(self.first), updated)

    def test_rebind_refuses_resources_and_preserves_registry(self):
        with patch('demand_environment.available', return_value=True):
            reserve(self.first)
        registry = self.root / '.git/aide-demand-environments.json'
        data = json.loads(registry.read_text())
        data['DEM-101']['worktree'] = str(self.root / 'worktree' / self.first.name)
        registry.write_text(json.dumps(data))
        before = registry.read_bytes()
        with patch('demand_delivery.docker', side_effect=['container', json.dumps([
                {'Config': {'Labels': {'com.docker.compose.project': 'foreign'}}}])]):
            with self.assertRaisesRegex(ValueError, 'ambigu'):
                reserve(self.first, rebind=True)
        self.assertEqual(registry.read_bytes(), before)
        with patch('demand_delivery.docker', side_effect=ValueError('Docker inaccessible')):
            with self.assertRaisesRegex(ValueError, 'inaccessible'):
                reserve(self.first, rebind=True)
        self.assertEqual(registry.read_bytes(), before)

    def test_rebind_concurrent_and_refuses_network(self):
        with patch('demand_environment.available', return_value=True):
            original = reserve(self.first)
        registry = self.root / '.git/aide-demand-environments.json'
        data = json.loads(registry.read_text())
        data['DEM-101']['worktree'] = str(self.root / 'worktree' / self.first.name)
        registry.write_text(json.dumps(data))
        before = registry.read_bytes()
        with patch('demand_delivery.docker', side_effect=['', 'network']):
            with self.assertRaisesRegex(ValueError, 'Réseau'):
                reserve(self.first, rebind=True)
        self.assertEqual(registry.read_bytes(), before)
        with patch('demand_delivery.docker', return_value=''):
            with ThreadPoolExecutor(max_workers=2) as pool:
                results = list(pool.map(lambda _: reserve(self.first, rebind=True), range(2)))
        self.assertEqual(results[0], results[1])
        self.assertEqual(results[0]['ports'], original['ports'])

    def test_rebind_refuses_absent_or_occupied_old_path(self):
        with self.assertRaisesRegex(ValueError, 'Aucune réservation'):
            reserve(self.first, rebind=True)
        with patch('demand_environment.available', return_value=True):
            reserve(self.first)
        registry = self.root / '.git/aide-demand-environments.json'
        data = json.loads(registry.read_text())
        old = self.root / 'worktree' / self.first.name
        old.mkdir(parents=True)
        data['DEM-101']['worktree'] = str(old)
        registry.write_text(json.dumps(data))
        with self.assertRaisesRegex(ValueError, 'ambigu'):
            reserve(self.first, rebind=True)

    def test_prepare_preserves_existing_file(self):
        webapp = self.first / 'webapp'
        webapp.mkdir()
        (webapp / '.env.example').write_text('COMPOSE_PROJECT_NAME=default\nNUXT_SESSION_PASSWORD=\n')
        with patch('demand_environment.available', return_value=True):
            env = prepare(self.first)
        first = env.read_text()
        self.assertIn('COMPOSE_PROJECT_NAME=showcase-dem-101', first)
        self.assertEqual(first, prepare(self.first).read_text())
        self.assertEqual(env.stat().st_mode & 0o777, 0o600)

    @patch("demand_environment.project_present", return_value=False)
    def test_commands_target_distinct_compose_projects(self, _present):
        webapp = self.first / 'webapp'
        webapp.mkdir()
        (webapp / '.env.example').write_text('COMPOSE_PROJECT_NAME=default\n')
        with patch('demand_environment.available', return_value=True):
            with patch('demand_environment.compose_run', return_value=0) as execute:
                self.assertEqual(run(self.first, 'up', 'showcase-immobilier'), 0)
                site_calls = execute.call_args_list
                execute.reset_mock()
                self.assertEqual(run(self.first, 'up', 'dashboard'), 0)
                dashboard_calls = execute.call_args_list

        for calls, target in ((site_calls, 'showcase-immobilier'), (dashboard_calls, 'dashboard')):
            self.assertTrue(calls)
            for call in calls:
                command = call.args[0]
                project = command[command.index('--project-name') + 1]
                self.assertEqual(project, f'gd-dem-101-{target}')

        site_environment = site_calls[0].args[2]
        dashboard_environment = dashboard_calls[0].args[2]
        self.assertNotEqual(site_environment['PUBLIC_PORT'], dashboard_environment['PUBLIC_PORT'])
        self.assertNotEqual(site_environment['DASHBOARD_HOST'], dashboard_environment['DASHBOARD_HOST'])

    def test_fixture_mode_uses_reserved_port_and_separate_name(self):
        for tree, demand, target in ((self.first, '101', 'showcase-immobilier'),
                                     (self.second, '102', 'dashboard')):
            with (patch.object(runtime_server, 'TREE', tree),
                  patch.dict('os.environ', {'GD_TARGET': target}, clear=True),
                  patch('demand_environment.available', return_value=True),
                  patch('runtime_server.inspect_server', return_value=None),
                  patch('runtime_server.available', return_value=True),
                  patch('runtime_server.start', return_value=0) as start):
                self.assertEqual(runtime_server.run('demand-test-up'), 0)
                port = reserve(tree)['ports'][4]
                self.assertEqual(start.call_args.args[2:], (
                    f'gd-dem-{demand}-{target}-runtime-server', target, port, f'http://127.0.0.1:{port}'))
                self.assertFalse((tree / 'webapp/.env').exists())

    def test_shared_runtime_is_not_rebuilt_or_stopped(self):
        with (patch.object(runtime_server, 'TREE', self.first),
              patch.dict('os.environ', {}, clear=True),
              patch('demand_environment.available', return_value=True),
              patch('runtime_server.inspect_server', return_value={'Id': 'shared'}),
              patch('runtime_server.ready', return_value=True),
              patch('runtime_server.control', return_value=7) as control,
              patch('runtime_server.start') as start, patch('runtime_server.docker') as docker):
            self.assertEqual(runtime_server.run('runtime-tests-load'), 7)
            control.assert_called_once_with('runtime-tests-load', f"http://127.0.0.1:{reserve(self.first)['ports'][4]}")
            start.assert_not_called()
            docker.assert_not_called()

    def test_occupied_local_port_is_not_available(self):
        with socket.socket() as listener:
            listener.bind(('127.0.0.1', 0))
            self.assertFalse(available([listener.getsockname()[1]]))

    def test_busy_ports_are_skipped(self):
        with patch('demand_environment.available', side_effect=[False, True]):
            self.assertEqual(reserve(self.first)['ports'][0], 22005)


if __name__ == '__main__':
    unittest.main()
