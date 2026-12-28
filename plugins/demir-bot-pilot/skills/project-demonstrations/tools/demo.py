"""Generate an offline, printable retrieval walkthrough. Usage: demo.py NEW_DIRECTORY"""
import importlib.util
import json
import shutil
import sys
from pathlib import Path


def build(dest):
    root = Path(__file__).resolve().parents[2] / 'ai-rag-evaluation'
    spec = importlib.util.spec_from_file_location('scorer', root/'tools/score.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    data = root/'examples/cases.json'
    run = json.loads(data.read_text())
    report = module.summary(run)
    a, b = report['cases']['A'], report['cases']['B']
    pct = report['hit']['value']
    phrase = f"Top-{run['k']} hit rate: {pct:.0%} across {report['hit']['n']} answerable questions."
    stages = [
        ('Input', 'cases.json', 'Three synthetic questions include two with known pages and one with no answer. Look at A and its expected page p2.'),
        ('Ranking', 'score.py', f"A finds p2 at rank {a['rank']}. For B, p3 is present but below the cutoff. The scorer records a retrieval miss."),
        ('Result', 'report.json', phrase + ' The third case correctly abstains. The labels were supplied in advance. No live model or student data is involved.')]
    dest.mkdir()
    shutil.copyfile(data, dest/'cases.json')
    shutil.copyfile(root/'tools/score.py', dest/'score.py')
    (dest/'report.json').write_text(json.dumps(report, indent=2))
    (dest/'README.md').write_text('# A retrieval failure you can reproduce\n\n'+phrase+
        ' Run `python3 score.py cases.json` and compare with [report.json](report.json). '
        'These are reviewed synthetic traces. [Open the map](index.html).\n')
    nav, sections, script = [], [], []
    for i, (name, path, text) in enumerate(stages):
        nav.append(f'<a href="#step{i}">{name}</a>')
        sections.append(f'<section id="step{i}"><h2>{i+1}. {name}</h2><p>{text}</p><a href="{path}">{path}</a></section>')
        script.append(f'{15*i}–{15*(i+1)} s | {name}\n{text}')
    (dest/'walkthrough.txt').write_text('\n\n'.join(script))
    page = """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Inside a retrieval miss</title><style>
body{margin:2rem auto;max-width:42rem;padding:0 1rem;color:#172734;background:#fff;font:1rem/1.5 system-ui}
nav,section{padding:1rem;border-bottom:1px solid #bacbd5}a{color:#00645e}h2,p{margin:0 0 .45rem}
a:focus-visible,section:target{outline:3px solid #983600}h1{line-height:1.15}
@media print{body{font-size:10pt;margin:0}section{break-inside:avoid}nav{display:none}}
</style><main><h1>Inside a retrieval miss</h1><p>Recorded rankings · Synthetic data · Local Python scorer</p>
<nav aria-label="Data flow">""" + ' → '.join(nav) + '</nav>' + ''.join(sections)
    page += '<p><a href="walkthrough.txt">45-second script</a> · Print for a one-page handout</p></main></html>'
    (dest/'index.html').write_text(page)


if __name__ == '__main__':
    build(Path(sys.argv[1]))
