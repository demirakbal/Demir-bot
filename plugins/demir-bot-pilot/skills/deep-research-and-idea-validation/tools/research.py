"""Explore a supplied citation collection and prepare a blind five-way comparison."""
import argparse
from collections import defaultdict, deque
import json
from pathlib import Path
import re
import secrets
from statistics import mean
import unicodedata

RUBRIC = {
    'novelty': '1 repeats prior work, 3 extends a method, 5 introduces a distinct question',
    'feasibility': '1 essential resources missing, 3 plausible pilot, 5 accessible and reproducible',
    'evidence': '1 unsupported, 3 partial support, 5 direct independently checkable support',
    'risk_control': '1 serious unresolved risks, 3 mitigation proposed, 5 mitigations supported'
}


def normalize(title):
    return ' '.join(re.findall(r'\w+',unicodedata.normalize('NFKC',title).casefold()))


def doi(value):
    clean=re.sub(r'^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)','',value.strip().lower())
    if clean and not re.fullmatch(r'10\.\d{4,9}/[-._;()/:a-z0-9]+',clean):
        raise ValueError('invalid DOI')
    return clean


def tex(value):
    special={'\\':r'\textbackslash{}','~':r'\textasciitilde{}','^':r'\textasciicircum{}'}
    return ''.join(special.get(c,'\\'+c if c in '#%&$_{}' else c) for c in ' '.join(value.split()))


def collect(records, seed, depth=1):
    if not 0<=depth<=5:
        raise ValueError('depth must be 0 to 5')
    ids, bydoi, titles, originals = {}, {}, defaultdict(set), {}
    # Process rows with identifiers first to avoid joining distinct papers on titles alone.
    for row in sorted(records,key=lambda r:not r.get('doi')):
        key=row['id']
        if not re.fullmatch(r'[A-Za-z0-9_-]+',key) or key in ids:
            raise ValueError('invalid or duplicate ID')
        title=normalize(row['title'])
        if not title or not isinstance(row.get('references',[]),list):
            raise ValueError('missing title or invalid references')
        code=doi(row.get('doi',''))
        if not code and len(titles[title])>1:
            raise ValueError('ambiguous title, supply a DOI')
        canonical=bydoi.get(code,key) if code else next(iter(titles[title]),key)
        if canonical in originals:
            prior=originals[canonical]
            if (normalize(prior['title'])!=title or
                    any(prior.get(k) and row.get(k) and prior[k]!=row[k] for k in ('year','authors'))):
                raise ValueError('conflicting metadata for '+canonical)
        else:
            originals[key]=row
        ids[key]=canonical
        titles[title].add(canonical)
        if code:
            bydoi[code]=canonical
    if seed not in ids:
        raise ValueError('missing seed')
    outgoing, incoming, missing=defaultdict(set),defaultdict(set),defaultdict(set)
    for row in records:
        a=ids[row['id']]
        for ref in row.get('references',[]):
            if ref not in ids:
                missing[a].add(ref)
            elif ids[ref]!=a:
                outgoing[a].add(ids[ref])
                incoming[ids[ref]].add(a)
    start=ids[seed]
    steps={start:0}
    todo=deque([start])
    while todo:
        node=todo.popleft()
        if steps[node]>=depth:
            continue
        for other in sorted(outgoing[node] | incoming[node]):
            if other not in steps:
                steps[other]=steps[node]+1
                todo.append(other)
    papers, entries=[],[]
    for key, distance in steps.items():
        row=originals[key]
        authors=row.get('authors')
        year=row.get('year')
        verified=(row.get('verified') is True and isinstance(row.get('source'),str)
                  and bool(row['source'].strip()) and type(year) is int and 1000<=year<=9999
                  and isinstance(authors,list) and bool(authors)
                  and all(isinstance(a,str) and a.strip() for a in authors))
        papers.append(dict(id=key,title=row['title'],distance=distance,
                           references=sorted(outgoing[key]),cited_by=sorted(incoming[key]),
                           missing=sorted(missing[key]),source=row.get('source'),exported=verified))
        if verified:
            fields={'title':row['title'],'author':' and '.join(authors),'year':str(year)}
            if row.get('doi'):
                fields['doi']=doi(row['doi'])
            entries.append('@misc{'+key+',\n'+',\n'.join('  '+k+' = {'+tex(v)+'}' for k,v in fields.items())+'\n}')
    return dict(seed=start,papers=papers,duplicates={k:v for k,v in ids.items() if k!=v}), '\n\n'.join(entries)


def blind(items, dest):
    if (len(items)!=5 or len({r['id'] for r in items})!=5 or
        sorted(r['kind'] for r in items)!=['idea']+['study']*4):
        raise ValueError('supply one idea and four distinct studies')
    order=list(items)
    secrets.SystemRandom().shuffle(order)
    key, packet={},{}
    for label,row in zip('ABCDE',order):
        text=row['anonymous_summary'].strip()
        if not text or re.search(r'https?://|@|10\.\d{4,9}/',text):
            raise ValueError('provide anonymized summaries without links or identifiers')
        key[label]=row['id']
        packet[label]=text
    if not all(map(normalize,packet.values())) or len(set(map(normalize,packet.values())))!=5:
        raise ValueError('duplicate or empty comparator')
    dest.mkdir(mode=0o700)
    batch=secrets.token_hex(16)
    save(dest/'review.json',dict(batch=batch,rubric=RUBRIC,items=packet))
    save(dest/'private-key.json',key)
    save(dest/'scores-template.json',dict(batch=batch,reviewer='',items={
        label:dict(scores=dict.fromkeys(RUBRIC),evidence='',weakness='',missing='')
        for label in packet}))


def compare(reviews):
    if not reviews or len({r['reviewer'].strip() for r in reviews})!=len(reviews):
        raise ValueError('supply distinct reviewers')
    if not reviews[0].get('batch') or len({r.get('batch') for r in reviews})!=1:
        raise ValueError('use score sheets from the same blind comparison')
    labels=set('ABCDE')
    for review in reviews:
        if not review['reviewer'].strip() or set(review['items'])!=labels:
            raise ValueError('incomplete review')
    result=[]
    for label in sorted(labels):
        votes=[r['items'][label] for r in reviews]
        for vote in votes:
            if (set(vote['scores'])!=set(RUBRIC) or
                not all(type(v) is int and 1<=v<=5 for v in vote['scores'].values()) or
                not all(vote[k].strip() for k in ('evidence','weakness','missing'))):
                raise ValueError('score 1–5 with evidence, weaknesses and missing evidence for '+label)
        breakdown={}
        for criterion in RUBRIC:
            values=[v['scores'][criterion] for v in votes]
            breakdown[criterion]=dict(mean=mean(values),spread=max(values)-min(values))
        result.append(dict(label=label,mean=mean(v['mean'] for v in breakdown.values()),
                           criteria=breakdown,reviews={r['reviewer']:r['items'][label] for r in reviews}))
    return sorted(result,key=lambda r:-r['mean'])


def save(path,data):
    with path.open('x',encoding='utf-8') as f:
        json.dump(data,f,ensure_ascii=False,indent=2)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    subs=parser.add_subparsers(dest='mode',required=True)
    for mode in ('collect','blind'):
        cmd=subs.add_parser(mode)
        cmd.add_argument('input',type=Path)
        cmd.add_argument('output',type=Path)
        if mode=='collect':
            cmd.add_argument('--seed',required=True)
            cmd.add_argument('--depth',type=int,default=1)
    cmd=subs.add_parser('compare')
    cmd.add_argument('reviews',nargs='+',type=Path)
    args=parser.parse_args()
    if args.mode=='compare':
        print(json.dumps(compare([json.loads(f.read_text()) for f in args.reviews]),indent=2))
    elif args.mode=='blind':
        blind(json.loads(args.input.read_text()),args.output)
    else:
        graph, bib=collect(json.loads(args.input.read_text()),args.seed,args.depth)
        args.output.mkdir(mode=0o700)
        save(args.output/'reading-list.json',graph)
        (args.output/'references.bib').write_text(bib+'\n',encoding='utf-8')


if __name__=='__main__':
    main()
