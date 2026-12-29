"""Offline contracts for the seven workflows. No model sessions or provider calls."""
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from xml.etree import ElementTree

SKILLS = Path(__file__).resolve().parents[1] / 'plugins/demir-bot-pilot/skills'


def tool(skill, filename):
    spec = importlib.util.spec_from_file_location(filename, SKILLS/skill/'tools'/(filename+'.py'))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def fixture(module, name):
    return json.loads((Path(module.__file__).parents[1]/'examples'/name).read_text())


rag = tool('ai-rag-evaluation', 'score')
clip = tool('visual-debugging', 'timeline')
flow = tool('demonstration-development', 'check_spec')
repo = tool('repository-to-skill', 'verify')
plot = tool('scientific-visualization', 'figure')
demo = tool('project-demonstrations', 'demo')
learn = tool('interactive-learning', 'study')
catalogue = tool('agent-configuration-review', 'catalogue')


class Contracts(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.temp = Path(folder.name)

    def test_components(self):
        a = fixture(rag, 'cases.json')
        result = rag.summary(a)
        self.assertEqual(result['hit'], {'value': .5, 'n': 2})
        self.assertEqual(result['mrr']['value'], .25)
        self.assertEqual(result['abstention']['value'], 1)
        self.assertEqual(result['cases']['B']['issues'], ['retrieval miss', 'unanswered'])
        self.assertIsNone(result['routing']['value'])

    def test_compare_diagnoses(self):
        a, b = [fixture(rag, 'cases.json') for _ in range(2)]
        b['parsed'].remove('p3')
        b['cases'][0].update(supported=False, citation='p9', expected_route='x', actual_route='y')
        a['cases'][0]['expected_route'] = 'x'
        comparison = rag.compare(a, b)
        self.assertEqual(set(comparison['changes']), {'A','B'})
        self.assertIn('missing from parsed corpus', comparison['after']['cases']['B']['issues'])
        self.assertEqual(comparison['after']['cases']['A']['issues'],
                         ['citation error','unsupported answer','wrong route'])
        b['k'] = 1
        with self.assertRaises(ValueError):
            rag.compare(a, b)

    def test_unreviewed(self):
        a = fixture(rag, 'cases.json')
        a['cases'][0]['supported'] = None
        a['cases'][2]['answered'] = True
        self.assertIsNone(rag.summary(a)['support']['value'])
        self.assertEqual(rag.summary(a)['abstention']['value'], 0)
        a['cases'].append(a['cases'][0])
        with self.assertRaises(ValueError):
            rag.summary(a)

    def test_first_visible_failure(self):
        data = fixture(clip, 'events.json')
        out = clip.report(data)
        self.assertEqual(out['mismatch']['first_visible_seconds'], 3.2)
        self.assertEqual(out['mismatch']['expected'], 'pending')
        self.assertFalse(out['independently_reproduced'])
        self.assertEqual(out['cause'], 'unknown')
        data['events'][1]['observed'] = 'pending'
        self.assertIsNone(clip.report(data)['mismatch'])
        data['events'].reverse()
        with self.assertRaises(ValueError):
            clip.report(data)

    def test_demo_spec(self):
        data = fixture(flow, 'flow.json')
        self.assertEqual(flow.validate(data), ['R1'])
        for key, value in [('alternative',''), ('failure',''), ('source','clip2')]:
            invalid = fixture(flow, 'flow.json')
            invalid['requirements'][0][key] = value
            with self.assertRaises(ValueError):
                flow.validate(invalid)
        data['requirements'] *= 2
        with self.assertRaises(ValueError):
            flow.validate(data)

    def test_revision_and_flag(self):
        data = fixture(repo, 'contract.json')
        def git(*args):
            return subprocess.check_output(['git', '-C', str(self.temp),
                '-c','user.name=Fixture','-c','user.email=test@example.invalid',
                '-c','core.hooksPath=/dev/null','-c','commit.gpgsign=false',*args], text=True)
        git('init','-q')
        (self.temp/'cli.py').write_text('\n'.join(x['line'] for x in data['evidence'].values()))
        git('add','cli.py')
        git('commit','-qm','Reviewed example')
        data['revision'] = git('rev-parse','HEAD').strip()
        self.assertEqual(repo.verify(self.temp, data)['status'], 'needs human review')
        for cmd in ['render --output', 'render --format=png', 'unknown --format=svg']:
            with self.assertRaises(ValueError):
                repo.verify(self.temp, dict(data, examples=[cmd]))
        git('commit','-qm','Second revision','--allow-empty')
        with self.assertRaisesRegex(ValueError, 'revision changed'):
            repo.verify(self.temp,data)

    def test_figure(self):
        data = fixture(plot, 'counts.json')
        xml = ElementTree.fromstring(plot.render(data))
        text = ' '.join(xml.itertext())
        self.assertIn('Group A 80.0%', text)
        self.assertIn('Group B 60.0%', text)
        for rows in [[['Group B',8,10],['Group A',12,20]],
                     [['Group A',8,10]], [['Group A',8,11],['Group B',12,20]]]:
            with self.assertRaises(ValueError):
                plot.render(dict(data, rows=rows))

    def test_project_walkthrough(self):
        target = self.temp/'demo'
        demo.build(target)
        for item in ('index.html','README.md','walkthrough.txt'):
            self.assertIn('50% across 2', (target/item).read_text())
        self.assertEqual(json.loads((target/'report.json').read_text())['hit']['value'], .5)
        with self.assertRaises(FileExistsError):
            demo.build(target)

    def test_study_resume_and_reset(self):
        path = self.temp/'progress.json'
        course = Path(learn.__file__).parents[1]/'examples/cards.json'
        cards, state = learn.load(course, path)
        self.assertFalse(path.exists())
        with patch('builtins.input', side_effect=['h','','n','q']), patch('builtins.print'):
            learn.practice(cards, state, path)
        self.assertEqual(learn.load(course,path)[1]['misses'], [0])
        self.assertEqual(set(json.loads(path.read_text())), {'position','misses','course'})
        with patch('builtins.input', side_effect=['','y','','y']), patch('builtins.print'):
            learn.practice(cards,state,path)
            learn.practice(cards,state,path)
        self.assertEqual(learn.load(course,path)[1]['misses'], [])
        subprocess.check_call([sys.executable,'-B',learn.__file__,course,'--progress',path,'--reset'])
        self.assertEqual(learn.load(course,path)[1]['position'],0)
        with self.assertRaises(ValueError):
            learn.load(course, course)

    def test_no_silent_persistence_or_missing_source(self):
        data = fixture(learn, 'cards.json')
        with patch('builtins.input',side_effect=['','y','q']), patch('builtins.print'):
            learn.practice(data, {'position':0, 'misses':[]})
        self.assertEqual(list(self.temp.iterdir()), [])
        del data[0]['source']
        p = self.temp/'cards.json'
        p.write_text(json.dumps(data))
        with self.assertRaises(ValueError):
            learn.load(p)

    def test_migrations(self):
        aliases = json.loads((SKILLS/'demir-bot/references/legacy-routes.json').read_text())
        self.assertEqual(len(aliases),5)
        for name, mapping in aliases.items():
            retired = SKILLS/name
            self.assertFalse(retired.is_symlink() or retired.is_file())
            self.assertFalse(any(p.is_symlink() or p.is_file() for p in retired.rglob('*')))
            self.assertTrue((SKILLS/mapping['skill']/'SKILL.md').is_file())
            self.assertTrue((SKILLS/mapping['guide']).is_file())
        for channel in ['email', 'linkedin']:
            guide = (SKILLS/aliases[channel+'-tone']['guide']).read_text()
            self.assertIn('tones/'+channel+'.md', guide)
        self.assertEqual(catalogue.audit(SKILLS)['count'],30)

    def test_duplicate_triggers(self):
        for n in ('alpha','beta'):
            (self.temp/n).mkdir()
            (self.temp/n/'SKILL.md').write_text(
                f'---\nname: {n}\ndescription: Report visual defects\n---\n')
        self.assertTrue(catalogue.audit(self.temp)['issues'])
