"""Score reviewed JSON traces locally. Usage: score.py RUN.json [CANDIDATE.json]."""
import argparse
import json
from pathlib import Path
from statistics import mean


def require(condition, message):
    if not condition:
        raise ValueError(message)


def summary(run):
    for key in ('document', 'parser', 'chunker', 'retriever', 'model', 'prompt'):
        require(run['versions'].get(key), 'missing version: ' + key)
    k = run['k']
    require(type(k) is int and k > 0 and run['cases'], 'positive k and cases required')
    rows, ranks, support, routing, abstention = {}, [], [], [], []
    for case in run['cases']:
        key, gold = case['id'], case['expected']
        require(key and key not in rows, 'duplicate or empty case id')
        require(gold is None or isinstance(gold, str) and gold, 'expected page or null')
        observed = case['retrieved'][:k]
        require(isinstance(observed, list) and all(isinstance(p, str) for p in observed),
                'retrieved must contain page IDs')
        issues, rank = [], None
        answered, judgment = case['answered'], case['supported']
        require(type(answered) is bool and (judgment is None or type(judgment) is bool),
                'invalid review label')
        if gold is None:
            abstention.append(int(not answered))
            if answered:
                issues.append('failed to abstain')
        else:
            rank = observed.index(gold) + 1 if gold in observed else 0
            ranks.append(rank)
            if gold not in run['parsed']:
                issues.append('missing from parsed corpus')
            elif not rank:
                issues.append('retrieval miss')
            if not answered:
                issues.append('unanswered')
        if answered:
            cited = case.get('citation')
            if not cited or cited not in observed or cited != gold:
                issues.append('citation error')
            if judgment is None:
                issues.append('support unreviewed')
            else:
                support.append(int(judgment))
                if not judgment:
                    issues.append('unsupported answer')
        if case.get('expected_route'):
            if not case.get('actual_route'):
                issues.append('routing unobserved')
            else:
                routing.append(int(case['expected_route'] == case['actual_route']))
                if not routing[-1]:
                    issues.append('wrong route')
        rows[key] = dict(rank=rank, issues=issues)
    def metric(xs):
        return dict(n=len(xs), value=round(mean(xs), 5) if xs else None)
    return dict(versions=run['versions'], k=k, cases=rows,
                hit=metric([int(i > 0) for i in ranks]),
                mrr=metric([1/i if i else 0 for i in ranks]),
                support=metric(support), routing=metric(routing), abstention=metric(abstention))


def compare(before, after):
    def labels(run):
        return {x['id']: (x['question'], x['expected'], x.get('expected_route'))
                for x in run['cases']}
    require(labels(before) == labels(after) and before['k'] == after['k'], 'different cases or k')
    a, b = summary(before), summary(after)
    return dict(before=a, after=b, changes={key: [v, b['cases'][key]]
                for key, v in a['cases'].items() if v != b['cases'][key]})


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('run', type=Path)
    cli.add_argument('candidate', type=Path, nargs='?')
    args = cli.parse_args()
    base = json.loads(args.run.read_text())
    output = compare(base, json.loads(args.candidate.read_text())) if args.candidate else summary(base)
    print(json.dumps(output, indent=2))
