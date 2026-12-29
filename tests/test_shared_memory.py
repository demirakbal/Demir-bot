"""Exercise the installed interface without account access."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

TOOLS = Path(__file__).resolve().parents[1] / 'plugins/demir-bot-pilot/skills/demir-bot/tools'


class SharedMemoryTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.directory = Path(temp.name).resolve()
        self.path = self.directory / 'demir-bot-memory--project-atlas.json'
        self.initial = self.run_cli('init', '--confirm')['version']

    def run_cli(self, *args, scope='project-atlas', line='', fail=False):
        result = subprocess.run([sys.executable, str(TOOLS / 'shared_memory.py'),
                                 '--directory', str(self.directory), '--scope', scope, *args],
                                text=True, capture_output=True, input=line)
        if fail:
            self.assertNotEqual(result.returncode, 0)
            self.assertNotIn('Traceback', result.stderr)
            self.assertFalse(result.stdout)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
            return json.loads(result.stdout)

    def put(self, version, line, **kwargs):
        return self.run_cli('put', 'format', '--expect', version, '--confirm',
                            '--source', 'planning', line=line, **kwargs)

    def test_handoff_correction_and_removal(self):
        first = self.put(self.initial, 'CSV')
        self.assertNotIn('note', first)
        other = self.run_cli('get', 'format')
        self.assertEqual(other['note']['text'], 'CSV')
        self.assertEqual(other['version'], first['version'])
        self.put(self.initial, 'stale', fail=True)
        changed = self.put(other['version'], 'JSON')
        self.assertEqual(self.run_cli('get', 'format')['note']['text'], 'JSON')
        self.run_cli('forget', 'format', '--expect', changed['version'], '--confirm')
        self.assertEqual(self.run_cli('list')['keys'], [])
        self.put(changed['version'], 'obsolete', fail=True)
        self.run_cli('get', 'format', fail=True)

    def test_scope_and_identity(self):
        personal = self.run_cli('init', '--confirm', scope='personal')
        self.put(personal['version'], 'wrong store', fail=True)
        self.put(self.initial, 'CSV')
        self.assertEqual(self.run_cli('list', scope='personal')['keys'], [])
        self.run_cli('init', '--confirm', scope='../escape', fail=True)
        self.path.write_bytes((self.directory / 'demir-bot-memory--personal.json').read_bytes())
        self.run_cli('list', fail=True)

    def test_bad_writes_leave_original_intact(self):
        original = self.path.read_bytes()
        self.run_cli('init', '--confirm', fail=True)
        self.run_cli('put', 'format', '--source', 'sample', '--expect', self.initial,
                     line='missing confirmation', fail=True)
        for value in ('', 'invalid\nentry', 'a' * 501, 'password=example'):
            self.put(self.initial, value, fail=True)
        self.assertEqual(self.path.read_bytes(), original)
        self.assertEqual(self.path.stat().st_mode & 0o777, 0o600)

    def test_file_boundaries(self):
        self.path.chmod(0o644)
        self.run_cli('list', fail=True)
        self.path.chmod(0o600)
        target = self.path.rename(self.directory / 'other')
        self.path.symlink_to(target)
        self.run_cli('list', fail=True)
        self.path.unlink()
        target.rename(self.path)
        (self.directory / '.git').mkdir()
        self.run_cli('list', fail=True)

    def test_reject_duplicate_and_unrecognized_data(self):
        pristine = self.path.read_text()
        for value in ('{', pristine.replace('{', '{"revision":0,', 1),
                      pristine.replace('demir-memory-v1', 'unrecognized')):
            self.path.write_text(value)
            self.run_cli('list', fail=True)

    def test_routing(self):
        for prompt in ('Recall my GitHub decision from shared memory',
                       'Save this email preference in shared memory'):
            output = subprocess.check_output([sys.executable, str(TOOLS / 'route.py'),
                                              '--json', prompt], text=True)
            result = json.loads(output)
            self.assertEqual(result['skill'], 'demir-bot')
            self.assertIn('shared-memory.md', result['prompt'])
