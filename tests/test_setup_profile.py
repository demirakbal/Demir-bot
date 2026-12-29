"""Exercise setup with synthetic answers and disposable local profiles."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

PLUGIN = Path(__file__).resolve().parents[1] / 'plugins/demir-bot-pilot'
TOOLS = PLUGIN / 'skills/demir-bot/tools'
sys.path.insert(0, str(TOOLS))
import route
import setup_profile as setup


class SetupTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name).resolve()
        self.root = self.base / 'private'
        self.prefs = self.root / 'preferences.md'

    def run_setup(self, answers, *args, fail=False):
        result = subprocess.run(
            [sys.executable, '-B', str(TOOLS / 'setup_profile.py'), *args],
            env={**os.environ, 'DEMIR_BOT_PROFILE_DIR': str(self.root), 'CODEX_HOME': str(self.base)},
            input=answers, capture_output=True, text=True, timeout=10)
        self.assertEqual(result.returncode, int(fail), result.stderr)
        self.assertNotIn('Traceback', result.stderr)
        return result.stdout + result.stderr

    def test_setup_requests_and_starters(self):
        for manifest in ('plugin.json', '.codex-plugin/plugin.json'):
            data = json.loads((PLUGIN / manifest).read_text())
            if 'extensions' in data:
                data = data['extensions']['com.openai']
            self.assertIn(route.SETUP, route.select(data['interface']['defaultPrompt'])['prompt'])
        for prompt in ('setup demir bot', 'Set up Demir Bot', 'Resume my Demir Bot setup', 'Set up my email tone',
                       'Start the LinkedIn tone survey', 'Set up my preferences'):
            self.assertIn(route.SETUP, route.select(prompt)['prompt'])

    def test_normal_tasks_never_start_setup(self):
        for prompt in ('Draft an email', 'Set up my email server', 'Publish on LinkedIn',
                       'Set up shared memory', 'Do not set up Demir Bot', 'Run the tests',
                       'Set up Demir Bot maintenance monitoring'):
            self.assertNotIn(route.SETUP, route.select(prompt)['prompt'])

    def test_no_writes_without_approval(self):
        for answers in ('\n', 'skip\n', '2\na\nb\n\n', '2\na\nb\nyes\n',
                        '3\na\nnext\n', '1\nA\nstop\n', '1\na\nb\n'):
            self.run_setup(answers)
            self.assertFalse(self.root.exists())

    def test_all_topics_and_resume_when_complete(self):
        answers = ''.join('a\n' * n + 'save\n' for n in (4, 2, 3, 6, 6, 2, 3))
        output = self.run_setup('all\n' + answers)
        self.assertEqual(output.count('Saved and verified.'), 7)
        expected = {'facts.md': 4, 'preferences.md': 10, 'tones/email.md': 6, 'tones/linkedin.md': 6}
        for filename, count in expected.items():
            path = self.root / filename
            self.assertEqual(len(path.read_text().splitlines()), count)
            self.assertEqual(path.stat().st_mode & 0o777, 0o600)
            self.assertEqual(path.parent.stat().st_mode & 0o777, 0o700)
        self.assertNotIn('A)', self.run_setup('', '--resume'))
        self.assertEqual({p.name for p in self.root.iterdir()},
                         {'facts.md', 'preferences.md', 'tones', '.memory.lock'})

    def test_tone_approvals_are_independent(self):
        self.run_setup('4\n' + 'a\n' * 6 + 'save\n' + 'b\n' * 6 + '\n')
        email = self.root / 'tones/email.md'
        previous = email.read_bytes()
        self.assertFalse((self.root / 'tones/linkedin.md').exists())
        self.run_setup('c\n' * 6 + 'save\n', '--section', 'linkedin')
        self.assertEqual(email.read_bytes(), previous)
        self.assertIn('Kind regards', email.read_text())
        self.assertNotIn('Kind regards', (self.root / 'tones/linkedin.md').read_text())

    def test_resume_only_missing_fields(self):
        self.run_setup('2\na+b\n\nsave\n')
        output = self.run_setup('Custom choice\nsave\n', '--section', 'communication', '--resume')
        self.assertEqual(output.count('A)'), 1)
        self.assertIn('Just the answer, Answer and brief reason', self.prefs.read_text())
        self.assertIn('Custom choice', self.prefs.read_text())

    def test_edit_preserves_manual_notes_and_skipped_fields(self):
        self.root.mkdir(mode=0o700)
        original = b'# Notes\r\nKeep this.\r\n'
        self.prefs.write_bytes(original)
        self.prefs.chmod(0o600)
        self.run_setup('2\na\nc\nsave\n')
        self.run_setup('2\nb\nb\nedit\nback\nc\nskip\nsave\n')
        updated = self.prefs.read_bytes()
        self.assertTrue(updated.startswith(original))
        self.assertIn(b'Walk me through it', updated)
        self.assertIn(b'Comparison table', updated)
        self.assertNotIn(b'Just the answer', updated)
        self.assertEqual(updated.count(b'[Communication]'), 2)

    def test_reject_credential_like_answer(self):
        result = self.run_setup('2\npassword=' + 'example\nb\nc\nsave\n')
        self.assertIn('without secrets', result)
        self.assertNotIn('example', result + self.prefs.read_text())

    def test_reject_stale_review(self):
        self.run_setup('2\na\nb\nsave\n')
        before = self.prefs.read_text()
        self.prefs.write_text('Another edit\n')
        with self.assertRaisesRegex(setup.MemoryProblem, 'changed during review'):
            setup.save(self.root, self.prefs, before, {'field': (None, 'value')})
        self.assertEqual(self.prefs.read_text(), 'Another edit\n')

    def test_refuse_git_symlinks_and_insecure_files(self):
        (self.base / '.git').mkdir()
        self.run_setup('2\na\nb\nsave\n', fail=True)
        self.assertFalse(self.root.exists())
        (self.base / '.git').rmdir()
        self.root.mkdir(mode=0o700)
        target = self.base / 'external'
        target.write_text('Untouched')
        self.prefs.symlink_to(target)
        self.run_setup('2\na\nb\nsave\n', fail=True)
        self.assertEqual(target.read_text(), 'Untouched')
        self.prefs.unlink()
        self.prefs.write_text('Private')
        self.prefs.chmod(0o644)
        self.run_setup('2\na\nb\nsave\n', fail=True)
        self.assertEqual(self.prefs.read_text(), 'Private')

    def test_personalised_followup(self):
        for task, expected in [('studying', 'Hints first'), ('coding', 'Minimal patch'),
                               ('internships', 'Interview practice'), ('research', 'Evidence summary'),
                               ('writing', 'Ready-to-edit draft'), ('travel', 'Checklist'),
                               ('gardening', 'A worked example'), ('A+B', 'Different approaches by task')]:
            output = self.run_setup(f'1\n{task}\nstop\n')
            self.assertIn('What do you usually use ChatGPT for?', output)
            self.assertIn(expected, output)
            self.assertNotIn('sign-off', output)
            self.assertFalse(self.root.exists())

    def test_resume_uses_approved_context(self):
        self.run_setup('1\ncoursework\n\n\n\nsave\n')
        output = self.run_setup('a\nb\nc\nsave\n', '--resume', '--section', 'background')
        self.assertIn('Hints first', output)
        self.assertNotIn('What do you usually use ChatGPT for?', output)
        self.assertIn('Hints first', (self.root / 'facts.md').read_text())

    def test_profile_precedence(self):
        with patch.dict(os.environ, {'CODEX_HOME': str(self.base)}, clear=True):
            self.assertEqual(setup.profile_root(), self.base / 'demir-bot-private')
        self.run_setup('1\na\nb\nc\na\nsave\n', '--profile', str(self.base / 'other'))
        self.assertTrue((self.base / 'other/facts.md').is_file())
        self.assertFalse(self.root.exists())
