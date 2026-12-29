"""Convert a local Markdown chapter to cited lessons and a practice deck."""
import argparse
import hashlib
import json
from pathlib import Path
import re


def sections(text):
    """Use explicit pages where supplied. Section anchors are never page guesses."""
    title = 'Course'
    current, body = None, []
    result = []
    page = ''
    for line in text.splitlines()+['## ']:
        if line.startswith('# ') and current is None and not result:
            title = line[2:].strip()
            continue
        if line.startswith('## '):
            if current is not None:
                if not any(body):
                    raise ValueError('empty section '+current)
                result.append((current, page, body))
            heading=line[3:].strip()
            marker=re.fullmatch(r'(?:page|p\.)\s*(\d+)\s*[:—-]\s*(.+)',heading,re.I)
            page, current = ('p. '+marker[1], marker[2]) if marker else ('',heading)
            body=[]
        elif line.strip():
            if not current:
                raise ValueError('place all lesson text under named ## section headings')
            body.append(line.strip())
    if not result or len({name.casefold() for name,_,_ in result})!=len(result):
        raise ValueError('supply unique level-two section headings with text')
    return title,result


def compile_course(source, output):
    raw=source.read_bytes()
    title, parts=sections(raw.decode('utf-8-sig'))
    index={name:i for i,(name,_,_) in enumerate(parts,1)}
    deck, nodes=[],[]
    lesson=['# '+title,'','Source fingerprint '+hashlib.sha256(raw).hexdigest(),'']
    for n,(name,page,lines) in enumerate(parts,1):
        ref=f'{source.name} · '+(page+' · ' if page else '')+f'§{n} {name}'
        deps=[]
        content=[]
        for line in lines:
            if line.startswith('Requires:'):
                deps.extend(v.strip() for v in line[9:].split(','))
            else:
                content.append(line)
        if not content or any(dep not in index or index[dep]>=n for dep in deps):
            raise ValueError('supply lesson text and put prerequisites before '+name)
        sentences=re.split(r'(?<=[.!?])\s+', ' '.join(content))
        fact=sentences[0]
        if len(fact)<8:
            raise ValueError('insufficient source text for '+name)
        example=next((v for v in content if v.lower().startswith(('example:', 'worked example:'))),None)
        if not example and len(sentences)>1:
            example=sentences[1]
        concept=re.sub(r'^\d+[.)]\s*','',name)
        question='Explain '+concept+' in your own words. Which source statement supports it?'
        hint='Start with '+(' and '.join(deps) if deps else 'the definition in '+name)+'.'
        words=re.findall(r'\b[^\W\d_]{5,}\b',fact)
        target=max(words,key=len,default='')
        cards=[dict(question=question,answer=fact,hint=hint,source=ref,concept=name)]
        if target:
            cloze=re.sub(r'\b'+re.escape(target)+r'\b','____',fact,flags=re.I)
            cards.append(dict(question='Complete the excerpt. '+cloze,answer=target,
                              hint=f'{len(target)} letters, starts with {target[0]}.',source=ref,concept=name))
        deck.extend(cards)
        lesson += [f'## {n}. {name}', '',ref,'',fact,'',
                   ('Source example' if example and 'example:' in example.lower() else 'Source excerpt') if example else
                   'No example supplied. Ask for a worked example before drawing conclusions.',
                   example or '', '', '### Source notes', '', *content, '', '### Practice','',question,'',hint,'',
                   '### Oral defence','','Explain an assumption behind this statement. How could you test it? '
                   'Name a limitation and distinguish your inference from the source.', '',
                   'Check your explanation against this evidence. '+fact+' ('+ref+')','']
        nodes.append(dict(concept=name,requires=deps,source=ref))
    outline=['# Concept map','']
    for node in nodes:
        links=', '.join(node['requires']) or 'no stated prerequisites'
        outline.append(f"- {node['concept']} ({node['source']}) — {links}")
    quiz=['# Mixed revision','']
    mixed=deck[::2]+list(reversed(deck[1::2]))
    for i,c in enumerate(mixed,1):
        quiz.append(f"{i}. {c['question']}")
    quiz.extend(['','## Answer key',''])
    quiz.extend(f"{i}. {c['answer']} ({c['source']})" for i,c in enumerate(mixed,1))
    output.mkdir(mode=0o700)
    for name,value in [('lessons.md',lesson),('map.md',outline),('revision.md',quiz)]:
        (output/name).write_text('\n'.join(value)+'\n',encoding='utf-8')
    for name,value in [('cards.json',deck),('concepts.json',nodes)]:
        (output/name).write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    return len(deck)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('chapter',type=Path)
    cli.add_argument('output',type=Path)
    args=cli.parse_args()
    print(compile_course(args.chapter,args.output),'cards')
