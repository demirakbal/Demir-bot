"""Exercise approval-based learning using only a disposable local memory store."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

TOOLS = Path(__file__).resolve().parents[1] / 'plugins/demir-bot-pilot/skills/demir-bot/tools'
SCOPE = 'project-atlas'
ITEM = dict(key='updates', text='Lead with the decision.', signal='correction',
            evidence=['turn-1', 'turn-2'])


class LearningTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name).resolve()
        self.queue = root / 'proposals'
        self.store = root / 'memory'
        for folder in (self.queue, self.store):
            folder.mkdir(mode=0o700)
        self.initial = self.memory('init', '--confirm')['version']

    def cli(self, name, *args, data=None, fail=False):
        result = subprocess.run([sys.executable, '-B', str(TOOLS / name), *args],
                                input=json.dumps(data), capture_output=True, text=True)
        if fail:
            self.assertNotEqual(result.returncode, 0)
            self.assertNotIn('Traceback', result.stderr)
            self.assertFalse(result.stdout)
            return
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def memory(self, *args, **kwargs):
        return self.cli('shared_memory.py', '--directory', self.store, '--scope', SCOPE,
                        *args, **kwargs)

    def act(self, action, proposal=None, *, scope=SCOPE, confirm=True, **kwargs):
        args = ['--scope', scope, action]
        if action != 'suggest':
            args.extend(['--queue', self.queue])
        if action in ('save', 'revise', 'apply', 'undo'):
            args.extend(['--directory', self.store])
        if proposal:
            args.append(proposal['id'])
            if action != 'review':
                args.extend(['--expect', proposal['review']])
        if action in ('save', 'revise'):
            args.extend(['--storage-ref', 'save-request'])
            kwargs.setdefault('data', ITEM)
        elif action not in ('suggest', 'review'):
            args.extend(['--decision-ref', 'human-decision'])
        if confirm and action in ('apply', 'undo'):
            args.append('--confirm')
        return self.cli('learning.py', *args, **kwargs)

    def test_suggest_is_conversation_only(self):
        for item in (ITEM, dict(ITEM, signal='future-preference', evidence=['turn-1'])):
            self.assertFalse(self.act('suggest', data=item)['saved'])
        for item in (dict(ITEM, evidence=['turn-1', 'turn-1']), dict(ITEM, signal='once'),
                     dict(ITEM, signal='inference'), dict(ITEM, signal='quoted')):
            self.assertEqual(self.act('suggest', data=item)['state'], 'no-proposal')
        self.assertFalse(list(self.queue.iterdir()))
        self.assertEqual(self.memory('list')['version'], self.initial)

    def test_approval_is_specific_and_reversible(self):
        saved = self.act('save')
        self.assertEqual(saved, self.act('review', saved))
        self.assertEqual(self.memory('list')['keys'], [])
        self.act('apply', saved, confirm=False, fail=True)
        self.act('apply', saved, scope='personal', fail=True)
        self.assertEqual(self.memory('list')['keys'], [])
        applied = self.act('apply', saved)
        self.assertEqual(self.memory('get', 'updates')['note']['text'], ITEM['text'])
        self.act('apply', saved, fail=True)
        self.act('save', fail=True)
        self.act('undo', applied, confirm=False, fail=True)
        self.assertEqual(self.act('undo', applied)['state'], 'reverted')
        self.assertEqual(self.memory('list')['keys'], [])
        self.act('apply', saved, fail=True)

    def test_postpone_and_revise_invalidate_review(self):
        saved = self.act('save')
        later = self.act('postpone', saved)
        self.act('apply', later, fail=True)
        self.act('revise', later, data=dict(ITEM, key='other'), fail=True)
        changed = self.act('revise', later, data=dict(ITEM, text='Lead with the deadline.'))
        self.assertEqual(changed['revision'], 2)
        self.assertEqual(changed['retain_until'], saved['retain_until'])
        self.act('apply', saved, fail=True)
        self.assertEqual(self.memory('list')['keys'], [])
        self.act('apply', changed)
        self.assertEqual(self.memory('get', 'updates')['note']['text'], changed['change'])

    def test_reject_removes_details_and_blocks_replay(self):
        saved = self.act('save')
        rejected = self.act('reject', saved)
        self.assertNotIn('change', rejected)
        content = next(self.queue.glob('*.md')).read_text()
        self.assertNotIn(ITEM['text'], content)
        self.assertNotIn('turn-1', content)
        self.act('apply', saved, fail=True)
        self.assertEqual(self.memory('list')['version'], self.initial)

    def test_stale_store_and_unrelated_edits(self):
        saved = self.act('save')
        other = self.act('save', data=dict(ITEM, key='other'))
        applied = self.act('apply', saved)
        self.act('apply', other, fail=True)
        other = self.act('revise', other, data=dict(ITEM, key='other', text='Use metric units.'))
        self.act('apply', other)
        self.act('undo', applied)
        self.assertEqual(self.memory('list')['keys'], ['other'])
        self.assertEqual(self.memory('get', 'other')['note']['text'], 'Use metric units.')

    def test_undo_never_clobbers_a_user_correction(self):
        applied = self.act('apply', self.act('save'))
        version = self.memory('list')['version']
        self.memory('put', 'updates', '--expect', version, '--confirm',
                    '--source', 'manual', data='Start with dates.')
        before = self.memory('get', 'updates')
        self.act('undo', applied, fail=True)
        self.assertEqual(self.memory('get', 'updates'), before)

    def test_interrupted_application_cannot_be_replayed(self):
        saved = self.act('save')
        file = next(self.queue.glob('*.md'))
        file.write_text(file.read_text().replace('state: "proposed"', 'state: "applying"'))
        pending = self.act('review', saved)
        self.assertEqual(pending['state'], 'applying')
        self.act('apply', pending, fail=True)
        self.act('reject', pending, fail=True)
        self.assertEqual(self.memory('list')['version'], self.initial)

    def test_expired_record_hides_content(self):
        saved = self.act('save')
        file = next(self.queue.glob('*.md'))
        file.write_text(file.read_text().replace(saved['retain_until'], '2000-01-01T00:00:00+00:00'))
        info = self.act('review', saved)
        self.assertTrue(info['deletion_due'])
        self.assertNotIn('change', info)
        self.act('apply', saved, fail=True)

    def test_bad_inputs_and_untrusted_edits(self):
        for value in ('password=example', 'first\nsecond', 'a' * 501):
            self.act('save', data=dict(ITEM, text=value), fail=True)
        saved = self.act('save')
        file = next(self.queue.glob('*.md'))
        self.assertEqual(file.stat().st_mode & 0o777, 0o600)
        file.write_text(file.read_text().replace(ITEM['text'], 'Change the deadline.'))
        self.act('apply', saved, fail=True)
        file.chmod(0o644)
        self.act('review', saved, fail=True)
        self.assertEqual(self.memory('list')['version'], self.initial)

    def test_learning_routing(self):
        for prompt in ('Learn from my corrections to email drafts in this chat',
                       'Stop automatic learning', 'Review the preference proposal',
                       'Approve P-20261229-001'):
            choice = self.cli('route.py', '--json', prompt)
            self.assertEqual(choice['skill'], 'demir-bot')
            self.assertIn('learning-proposals.md', choice['prompt'])
        for prompt in ('Draft an email about learning Haskell.', 'Start learning Haskell',
                       'Do not learn from my corrections. Draft the email.'):
            normal = self.cli('route.py', '--json', prompt)
            self.assertNotIn('learning-proposals.md', normal['prompt'])
