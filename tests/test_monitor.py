"""Disposable monitor fixtures. Never install a schedule or deliver a banner."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import plistlib
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

TOOLS = Path(__file__).resolve().parents[1] / 'plugins/demir-bot-pilot/skills/demir-bot/tools'


with mock.patch.object(sys, 'path', [str(TOOLS), *sys.path]):
    import monitor


class MonitorTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name).resolve()
        self.folder = root / 'state'
        self.folder.mkdir(mode=0o700)
        self.file = self.folder / 'monitor.json'
        self.source = root / 'source'
        self.installed = root / 'installed'
        for directory in (self.source, self.installed):
            manifest = directory / '.codex-plugin/plugin.json'
            manifest.parent.mkdir(parents=True)
            manifest.write_text('{"name":"example","version":"1"}')
            (directory / 'a').write_text('example')
        self.until = (datetime.now(timezone.utc) + timedelta(days=1)).isoformat()

    def cli(self, *args, fail=False):
        result = subprocess.run([sys.executable, '-EB', TOOLS / 'monitor.py',
                                 '--state', self.folder, *args], text=True,
                                capture_output=True, timeout=10)
        if fail:
            self.assertEqual(result.returncode, 2)
            self.assertNotIn('Traceback', result.stderr)
            return
        self.assertEqual(result.returncode, 0, result.stderr)
        if args[0] == 'launchd':
            return plistlib.loads(result.stdout.encode())
        if result.stdout:
            return json.loads(result.stdout)

    def prepare(self, *args, limit=20, fail=False):
        resources = args or ('--source', self.source, '--installed', self.installed)
        return self.cli('prepare', '--max-runs', str(limit), '--until', self.until,
                        '--interval-minutes', '60', '--timeout-seconds', '10',
                        *resources, fail=fail)

    def ready(self):
        # Move only the disposable next-due marker. No change to the approved plan.
        state = json.loads(self.file.read_text())
        state['next_at'] = 0
        self.file.write_text(json.dumps(state))

    def advance(self):
        self.ready()
        return self.cli('tick')

    def test_idle_lifecycle_and_nonexecuting_schedule_export(self):
        self.assertEqual(self.prepare()['state'], 'prepared')
        self.prepare(fail=True)
        self.assertEqual(self.file.stat().st_mode & 0o777, 0o600)
        plan = self.cli('launchd')
        self.assertEqual(plan['ProgramArguments'][-3:], ['--state', str(self.folder), 'tick'])
        self.assertEqual(plan['StartInterval'], 3600)
        self.assertIsNone(self.cli('tick'))
        self.cli('enable', fail=True)
        self.assertEqual(self.cli('enable', '--confirm')['runs'], 0)
        self.assertIsNone(self.cli('tick'))
        self.assertIsNone(self.cli('tick'))
        self.cli('pause', '--confirm')
        self.assertIsNone(self.advance())
        self.assertEqual(self.cli('resume', '--confirm')['runs'], 1)
        self.cli('disable', '--confirm')
        self.assertIsNone(self.advance())
        self.cli('resume', '--confirm', fail=True)
        self.assertEqual(self.cli('status')['state'], 'disabled')

    def test_initial_drift_is_actionable_and_recovery_is_quiet_after_ack(self):
        (self.installed / 'a').unlink()
        self.prepare()
        self.cli('enable', '--confirm')
        first = self.cli('tick')
        self.assertEqual(first['changes'], ['drift'])
        self.assertIsNone(self.advance())
        self.assertEqual(self.cli('events'), [first])
        self.assertNotIn(str(self.source), json.dumps(first))
        self.cli('ack', first['id'])
        self.assertEqual(self.cli('events'), [])
        self.assertIsNone(self.advance())
        (self.installed / 'a').write_text('example')
        self.assertEqual(self.advance()['changes'], ['cleared'])
        self.assertIsNone(self.advance())

    def test_failure_retains_baseline_and_resumes_once(self):
        self.prepare('--upstream-root', self.source, '--file', 'a')
        self.cli('enable', '--confirm')
        self.assertIsNone(self.cli('tick'))
        original = json.loads(self.file.read_text())['baseline']
        (self.source / 'a').unlink()
        self.assertEqual(self.advance()['changes'], ['failed'])
        self.assertEqual(json.loads(self.file.read_text())['baseline'], original)
        self.assertIsNone(self.advance())
        self.assertEqual(self.cli('status')['state'], 'blocked')
        (self.source / 'a').write_text('new content')
        self.cli('resume', '--confirm')
        self.assertEqual(self.advance()['changes'], ['upstream', 'recovered'])
        self.assertIsNone(self.advance())
        self.assertNotIn('new content', self.file.read_text())

    def test_time_only_refresh_and_stale_crossing(self):
        evidence = self.source / 'providers.json'
        row = dict(name='Example', installed='yes', available='unknown', authenticated='unknown',
                   operation='unverified', approval='unknown')

        def update(hours):
            stamp = datetime.now(timezone.utc) - timedelta(hours=hours)
            evidence.write_text(json.dumps(dict(providers=[dict(row, observed_at=stamp.isoformat())])))

        update(2)
        self.prepare('--providers', evidence, '--stale-days', '1')
        self.cli('enable', '--confirm')
        self.assertIsNone(self.cli('tick'))
        update(1)
        self.assertIsNone(self.advance())
        update(36)
        self.assertEqual(self.advance()['changes'], ['providers', 'stale'])
        self.assertIsNone(self.advance())
        update(0)
        self.assertEqual(self.advance()['changes'], ['providers'])
        self.assertNotIn('Example', self.file.read_text())

    def test_supplied_index_mismatch(self):
        evidence = self.folder.parent / 'index.json'
        evidence.write_text(json.dumps(dict(collection='sample', source_snapshot='0' * 64,
                                            indexed_at=datetime.now(timezone.utc).isoformat(),
                                            documents=2)))
        self.prepare('--source', self.source, '--qmd-evidence', evidence, '--stale-days', '3')
        self.cli('enable', '--confirm')
        self.assertEqual(self.cli('tick')['changes'], ['index'])
        self.assertIsNone(self.advance())

    def test_concurrent_ticks_and_budget(self):
        self.prepare(limit=2)
        self.cli('enable', '--confirm')
        with ThreadPoolExecutor(max_workers=3) as pool:
            list(pool.map(self.cli, ['tick'] * 3))
        self.assertEqual(self.cli('status')['runs'], 1)
        self.advance()
        self.assertEqual(self.cli('status')['state'], 'exhausted')
        self.advance()
        self.assertEqual(self.cli('status')['runs'], 2)

    def test_scope_and_path_limits(self):
        self.prepare('--upstream-root', self.source, '--file', '../a', fail=True)
        self.prepare('--installed', self.installed, fail=True)
        self.prepare('--source', self.folder, fail=True)
        self.prepare(limit=0, fail=True)
        self.assertFalse(self.file.exists())
        self.prepare()
        self.cli('enable', '--confirm')
        (self.source / 'a').unlink()
        (self.source / 'a').symlink_to(self.installed / 'a')
        self.assertEqual(self.cli('tick')['changes'], ['failed'])
        data = json.loads(self.file.read_text())
        data['config']['max_runs'] += 1
        self.file.write_text(json.dumps(data))
        self.cli('tick', fail=True)

    def test_expired_plan_and_lost_observation(self):
        self.until = '2000-01-01T00:00:00+00:00'
        self.prepare(fail=True)
        self.until = (datetime.now(timezone.utc) + timedelta(days=1)).isoformat()
        self.prepare()
        self.cli('enable', '--confirm')
        state = json.loads(self.file.read_text())
        state.update(mode='checking', runs=1)
        self.file.write_text(json.dumps(state))
        self.assertEqual(self.cli('status')['state'], 'blocked')
        self.assertEqual(self.cli('events')[0]['changes'], ['interrupted'])
        self.assertIsNone(self.cli('tick'))
        self.assertEqual(len(self.cli('events')), 1)

    def test_deadline_and_observation_timeout(self):
        self.prepare()
        self.cli('enable', '--confirm')
        with mock.patch.object(monitor, 'observe', side_effect=TimeoutError):
            failure = monitor.run(argparse.Namespace(state=self.folder, action='tick'))
        self.assertEqual(failure['changes'], ['failed'])
        self.assertEqual(self.cli('status')['state'], 'blocked')
        self.cli('resume', '--confirm')
        with mock.patch.object(monitor.time, 'time', return_value=2**40):
            result = monitor.run(argparse.Namespace(state=self.folder, action='status'))
            self.assertEqual(result['state'], 'expired')
            self.assertIsNone(monitor.run(argparse.Namespace(state=self.folder, action='tick')))
        self.assertEqual(self.cli('status')['runs'], 1)

    def test_failed_local_banner_preserves_item_and_does_not_retry(self):
        self.prepare()
        self.cli('enable', '--confirm')
        (self.installed / 'a').unlink()
        state = monitor.read(self.file)
        state['config']['mac_notify'] = True
        state['scope'] = monitor.fingerprint(state['config'])
        monitor.save(self.file, state)
        args = argparse.Namespace(state=self.folder, action='tick')
        with mock.patch.object(monitor.subprocess, 'run', side_effect=OSError) as post:
            item = monitor.run(args)
            self.assertEqual(item['banner'], 'unconfirmed')
            self.ready()
            self.assertIsNone(monitor.run(args))
            post.assert_called_once()
        self.assertEqual(self.cli('events'), [item])

    def test_routes(self):
        for prompt in ('Monitor my Demir Bot installation', 'Pause the maintenance monitor',
                       'Watch upstream files for changes'):
            result = subprocess.check_output([sys.executable, '-B', TOOLS / 'route.py',
                                              '--json', prompt], text=True)
            self.assertIn('capability-maintenance.md', json.loads(result)['prompt'])
