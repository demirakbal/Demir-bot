"""Exercise the local workflow entry points using synthetic inputs only."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

SKILLS = Path(__file__).resolve().parents[1] / 'plugins/demir-bot-pilot/skills'
REPO = SKILLS/'repository-to-skill'
FIG = SKILLS/'scientific-visualization'
STUDY = SKILLS/'interactive-learning'
RESEARCH = SKILLS/'deep-research-and-idea-validation'
ROUTE = SKILLS/'demir-bot/tools/route.py'


def module(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def cli(self, path, *args, stdin='', error=None):
        p = subprocess.run([sys.executable, '-B', path, *args], input=stdin,
                           cwd=self.root, text=True, capture_output=True, timeout=20)
        if error:
            self.assertNotEqual(p.returncode, 0)
            self.assertIn(error, p.stderr)
        else:
            self.assertEqual(p.returncode, 0, p.stderr)
        return p.stdout

    def snapshot(self, flag='p.add_argument("--format",choices=["svg","png"])'):
        repo = self.root/'checkout'
        repo.mkdir(exist_ok=True)
        (repo/'cli.py').write_text('import argparse\np = argparse.ArgumentParser()\n'+flag+
                                   '\nraise RuntimeError("never run this")\n')
        for args in (['init','-q'], ['add','cli.py'], ['commit','-qm','test']):
            subprocess.run(['git','-c','user.name=Sample','-c','user.email=test@example.invalid',
                            '-c','core.hooksPath=/dev/null','-c','commit.gpgSign=false',*args],
                           cwd=repo, check=True, timeout=10)
        return repo

    def test_inactive_draft_and_tamper(self):
        repo = self.snapshot()
        out = self.root/'draft'
        self.cli(REPO/'tools/generate.py', repo, out, '--name', 'demo-guide')
        self.assertFalse((out/'SKILL.md').exists())
        draft = out/'SKILL.md.draft'
        self.assertIn('--format=svg', draft.read_text())
        verify = (REPO/'tools/verify.py',repo,out/'generated.json')
        self.assertIn('needs human review',self.cli(*verify))
        draft.write_text(draft.read_text()+' --invented')
        self.cli(*verify,error='draft differs')
        self.snapshot('p.add_argument("--new")')
        self.cli(*verify,error='revision changed')

    def test_sensitive_or_dynamic_metadata(self):
        for arg, message in [('p.add_argument("--token")','sensitive option'),
                             ('p.add_argument(name)','dynamic argument')]:
            self.cli(REPO/'tools/generate.py', self.snapshot(arg), 'draft',
                     '--name', 'demo-guide', error=message)
            self.assertFalse((self.root/'draft').exists())

    def test_order_and_uncertainty(self):
        source = json.loads((FIG/'examples/ordered.json').read_text())
        plot = module(FIG/'tools/figure.py')
        self.assertIn('49.0% – 94.3%',plot.render(source))
        self.assertIn('<polyline',plot.render(source))
        self.assertNotIn('<polyline',plot.render(dict(source,chart='dot')))
        with self.assertRaises(ValueError):
            plot.render(dict(source,independent_binomial=False))
        del source['order']
        with self.assertRaises(ValueError):
            plot.render(source)

    def test_export_changes(self):
        path = self.root/'graph.svg'
        source = FIG/'examples/ordered.json'
        self.cli(FIG/'tools/figure.py',source,path)
        svg = path.read_text()
        for before, after in [('80.0%', '70.0%'),('960','100'),('12/20','12/25')]:
            path.write_text(svg.replace(before,after))
            self.cli(FIG/'tools/figure.py',source,path,'--check',error='export differs')

    def test_static_demo_and_optional_scroll(self):
        out = self.root/'lab'
        self.cli(SKILLS/'project-demonstrations/tools/demo.py',out)
        page = (out/'index.html').read_text()
        for tag in ('prefers-reduced-motion','aria-current','aria-pressed','@media print'):
            self.assertIn(tag, page)
        for i in range(3):
            self.assertIn(f'href="#step{i}"',page)
            self.assertIn(f'id="step{i}"',page)
        self.assertNotIn('.mp4',page)
        self.assertNotIn('.pdf',page)
        self.assertEqual(json.loads(self.cli(out/'score.py',out/'cases.json')),
                         json.loads((out/'report.json').read_text()))

    def course(self):
        self.cli(STUDY/'tools/course.py',STUDY/'examples/chapter.md','course')
        return self.root/'course/cards.json'

    def test_source_links_and_progression(self):
        cards = self.course()
        deck = json.loads(cards.read_text())
        self.assertEqual(len(deck),6)
        self.assertIn('p. 4',deck[0]['source'])
        self.assertIn('p. 6',(cards.parent/'revision.md').read_text())
        self.assertEqual(json.loads((cards.parent/'concepts.json').read_text())[-1]['requires'],
                         ['Precision','Recall'])
        source = self.root/'cycle.md'
        source.write_text('## One\nRequires: One\nSelf dependency.')
        self.cli(STUDY/'tools/course.py',source,'fail',error='put prerequisites')

    def test_adaptive_retry(self):
        cards = self.course()
        progress = self.root/'state.json'
        log = self.cli(STUDY/'tools/study.py',cards,'--adaptive','--progress',progress,
                       stdin='\nn\n'+'\ny\n'*6)
        self.assertLess(log.index('Explain Recall'),log.index('Review Precision'))
        self.assertEqual(json.loads(progress.read_text())['misses'],[])

    def test_oral_prompts(self):
        log = self.cli(STUDY/'tools/study.py',self.course(),'--oral',stdin='\nn\ny\ny\nq\n')
        self.assertIn('Limitation explained',log)
        self.assertIn('Follow-up',log)

    def test_bounded_citations(self):
        self.cli(RESEARCH/'tools/research.py','collect',RESEARCH/'examples/papers.json',
                 'library','--seed','seed')
        folder = self.root/'library'
        report = json.loads((folder/'reading-list.json').read_text())
        self.assertEqual(report['duplicates'],{'copy':'base'})
        self.assertEqual({p['id'] for p in report['papers']},{'base','seed','later'})
        self.assertEqual(report['papers'][0]['missing'],['unavailable'])
        bib = (folder/'references.bib').read_text()
        self.assertIn(r'\&',bib)
        self.assertEqual(bib.count('@misc'),1)

    def test_conflicting_doi(self):
        research = module(RESEARCH/'tools/research.py')
        with self.assertRaisesRegex(ValueError,'conflicting metadata'):
            research.collect([dict(id='a',title='First',doi='10.1000/ABC'),
                              dict(id='b',title='Other',doi='https://doi.org/10.1000/abc')],'a')

    def test_blind_comparison(self):
        self.cli(RESEARCH/'tools/research.py','blind',RESEARCH/'examples/ideas.json','blind')
        folder = self.root/'blind'
        self.assertNotIn('case0',(folder/'review.json').read_text())
        self.assertEqual(len(json.loads((folder/'private-key.json').read_text())),5)
        template = (folder/'scores-template.json').read_text()
        compare = module(RESEARCH/'tools/research.py').compare
        reviews = []
        for n in (2,4):
            review = dict(json.loads(template),reviewer=str(n))
            for score in review['items'].values():
                score.update(scores=dict.fromkeys(score['scores'],n),evidence='fixture',
                             weakness='bias',missing='replication')
            reviews.append(review)
        self.assertEqual(compare(reviews)[0]['criteria']['feasibility'],dict(mean=3,spread=2))
        reviews[1]['batch']='other'
        with self.assertRaisesRegex(ValueError,'same blind'):
            compare(reviews)

    def test_active_routes_and_aliases(self):
        route = module(ROUTE)
        names = {p.parent.name for p in SKILLS.glob('*/SKILL.md')}
        self.assertEqual({r[0] for r in route.RULES},names)
        for name in names:
            self.assertEqual(route.select('$'+name+' test')['skill'],name)
        aliases = json.loads((SKILLS/'demir-bot/references/legacy-routes.json').read_text())
        for name, row in aliases.items():
            choice = route.select('$'+name+' test')
            self.assertEqual(choice['skill'],row['skill'])
            self.assertIn(row['guide'],choice['prompt'])

    def test_intent_and_exclusions(self):
        select = module(ROUTE).select
        for task, expected in [('Quiz me on my notes','interactive-learning'),
                              ('Compare studies for a thesis','deep-research-and-idea-validation'),
                              ('Audit the chart labels','scientific-visualization'),
                              ('Make a recruiter demo','project-demonstrations'),
                              ('Draft a skill from a checkout','repository-to-skill'),
                              ('Check my submission against the rubric in the report. Choose the most suitable skill.',
                               'assignment-deliverables-checker'),
                              ('Turn this repository into a skill','repository-to-skill'),
                              ('Draft a skill for this repo','repository-to-skill'),
                              ('Which skill can help me with a report?',None),
                              ('Do not quiz me. Explain 2+2.',None),
                              ('Explain 2+2.',None),('$unknown quiz me',None)]:
            self.assertEqual(select(task)['skill'],expected,task)

    def test_launcher_is_opt_in(self):
        route = module(ROUTE)
        with patch.object(route.subprocess,'run') as call, patch('builtins.print'):
            with patch.object(sys,'argv',['route.py','Quiz me']):
                route.main()
            call.assert_not_called()
            with patch.object(sys,'argv',['route.py','--run','Quiz me']):
                route.main()
            self.assertIn('read-only',call.call_args.args[0])
            self.assertIn('$demir-bot-pilot:interactive-learning',call.call_args.kwargs['input'])
