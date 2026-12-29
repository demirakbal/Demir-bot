"""Draft an inactive skill from literal argparse declarations in a Git commit."""
import argparse
import ast
import hashlib
import json
from pathlib import Path
import re
import subprocess


def git(repo, *args):
    return subprocess.check_output(
        ['git', '--no-replace-objects', '-C', str(repo), *args], text=True, timeout=15)


def candidates(repo, revision):
    return [p for p in git(repo, 'ls-tree', '-r', '--name-only', revision).splitlines()
            if re.fullmatch(r'(?:[A-Za-z0-9_][\w.-]*/)*[A-Za-z0-9_][\w.-]*\.py', p)
            and not set(p.split('/')) & {'private', 'vendor', 'node_modules', 'tests', 'venv'}]


def literal(node):
    if isinstance(node, ast.Constant) and type(node.value) in (str, int, float, bool):
        return node.value
    raise ValueError('dynamic argument metadata needs review')


def inspect_cli(repo, revision, path):
    key = revision+':'+path
    if int(git(repo, 'cat-file', '-s', key)) > 512000:
        raise ValueError('source too large for automatic inspection')
    if not git(repo, 'ls-tree', revision, '--', path).startswith(('100644 ', '100755 ')):
        raise ValueError('select a regular source file')
    source = git(repo, 'cat-file', 'blob', key)
    tree = ast.parse(source)
    calls = [node for node in ast.walk(tree) if isinstance(node, ast.Call)]
    constructors = [node for node in calls if
                    getattr(node.func, 'attr', getattr(node.func, 'id', '')) == 'ArgumentParser']
    if not constructors:
        return None
    if len(constructors) != 1 or any(getattr(x.func,'attr','') == 'add_subparsers' for x in calls):
        raise ValueError('multiple parsers or subcommands need manual review')
    assignments = [n for n in ast.walk(tree) if isinstance(n, ast.Assign)
                   and n.value is constructors[0] and len(n.targets)==1 and isinstance(n.targets[0],ast.Name)]
    if len(assignments)!=1:
        raise ValueError('select a parser assigned to a single variable')
    parser_name=assignments[0].targets[0].id
    options, required, imports = {}, [], set()
    seen=set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imports.update(n.name.split('.')[0] for n in node.names)
        if isinstance(node, ast.ImportFrom) and node.module:
            imports.add(node.module.split('.')[0])
    for call in sorted(calls, key=lambda x:x.lineno):
        if getattr(call.func, 'attr', '') != 'add_argument':
            continue
        flags = [literal(x) for x in call.args]
        if not flags or not all(isinstance(s,str) and re.fullmatch(r'-{1,2}[A-Za-z][\w-]*',s) for s in flags):
            raise ValueError('positional or dynamic argument needs review')
        if not isinstance(call.func.value,ast.Name) or call.func.value.id!=parser_name:
            raise ValueError('unrelated or grouped option needs review')
        if seen.intersection(flags) or len(set(flags))!=len(flags):
            raise ValueError('duplicate flag')
        seen.update(flags)
        params = {kv.arg:kv.value for kv in call.keywords}
        if None in params or 'nargs' in params:
            raise ValueError('dynamic or variable argument list needs review')
        name = max(flags, key=len)
        if re.search(r'password|token|key|secret|credential', ' '.join(flags), re.I):
            raise ValueError('sensitive option needs manual review')
        action = literal(params['action']) if 'action' in params else 'store'
        mandatory = literal(params['required']) if 'required' in params else False
        if not isinstance(mandatory,bool) or action not in ('store','store_true','store_false'):
            raise ValueError('nonstandard option needs review')
        choices = []
        if 'choices' in params:
            raw = params['choices']
            if not isinstance(raw, (ast.List,ast.Tuple)) or not raw.elts:
                raise ValueError('dynamic choices need review')
            choices = [str(literal(v)) for v in raw.elts]
            if not all(re.fullmatch(r'[A-Za-z0-9_][\w.-]{0,40}', v) for v in choices):
                raise ValueError('nonliteral example needs review')
        if name in options:
            raise ValueError('duplicate option')
        options[name] = dict(line=call.lineno, choices=choices, action=action, required=mandatory)
        if mandatory:
            if not choices and action=='store':
                raise ValueError('supply a reviewed value for '+name)
            required.append(name)
    if not options:
        raise ValueError('no supported options')
    def token(key):
        row = options[key]
        return key+'='+row['choices'][0] if row['choices'] else key
    base = ['python3', path]+[token(n) for n in required]
    examples = [' '.join(base+[token(n)]) for n,v in options.items()
                if not v['required'] and v['choices']]
    if not examples:
        examples = [' '.join(base)]
    return dict(revision=revision, file=path, parser_line=constructors[0].lineno,
                imports=sorted(imports), options=options, examples=examples)


def analyze(repo, path=None):
    head = git(repo, 'rev-parse', '--verify', 'HEAD').strip()
    files = candidates(repo, head)
    if path:
        if path not in files:
            raise ValueError('select a tracked Python file')
        files = [path]
    if len(files)>150:
        raise ValueError('use --entry in a larger repository')
    matches = [cli for f in files if (cli:=inspect_cli(repo,head,f))]
    if len(matches)!=1:
        raise ValueError('select exactly one argparse entry with --entry')
    return matches[0]


def generate(repo, target, name, entry=None):
    if not re.fullmatch(r'[a-z][a-z0-9]*(?:-[a-z0-9]+)*', name) or len(name)>64:
        raise ValueError('choose a short kebab-case name')
    data = analyze(repo, entry)
    rev, path = data['revision'], data['file']
    licenses = [p for p in git(repo,'ls-tree','--name-only',rev).splitlines()
                if re.fullmatch(r'(?i)licen[cs]e(?:\.\w+)?', p)]
    lines = ['---','name: '+name,
             'description: "Prepare and check commands for '+path+' at the reviewed revision."',
             '---','','# '+name.replace('-',' ').title(),'',
             f'Use only for {path} at {rev}. Check HEAD first. On mismatch stop for review.',
             'Prepare a command for the requested job. Do not execute it or install dependencies.',
             'Only use the listed options. Ask for missing values. Report unsupported flags.','',
             '## Options','']
    for flag, row in data['options'].items():
        values = ', '.join(row['choices']) or ('value requires review' if row['action']=='store' else 'switch')
        kind = 'required' if row['required'] else 'optional'
        lines.append(f"- {flag} ({kind}, {values}) from {path} line {row['line']}.")
    lines += ['', '## Candidate invocations', '', '~~~sh', *data['examples'], '~~~',
              '', 'Return the command and source location. Reject undeclared arguments.']
    note = [f'# Adoption review for {name}', '', 'Status remains inactive pending human review.',
            f"Source {path} at {rev}, parser line {data['parser_line']}.",
            'Imports for review include '+(', '.join(data['imports']) or 'none detected')+'.',
            'License evidence to review includes '+(', '.join(licenses) or 'no root license found')+'.',
            'Check rights, command semantics, values, runtime requirements, network transfers, costs and permissions.',
            'No repository code was run. Rebuild and compare the contract after changes.',
            'For recovery keep the previous reviewed guide and discard this inactive draft.']
    data['name'] = name
    data['draft_sha256'] = hashlib.sha256(('\n'.join(lines)+'\n').encode()).hexdigest()
    target.mkdir(mode=0o700)
    for filename, text in [('SKILL.md.draft','\n'.join(lines)),('adoption.md','\n'.join(note)),
                           ('generated.json',json.dumps(data,indent=2))]:
        (target/filename).write_text(text+'\n',encoding='utf-8')
    return data


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('repository',type=Path)
    cli.add_argument('output',type=Path)
    cli.add_argument('--name',required=True)
    cli.add_argument('--entry')
    args=cli.parse_args()
    print(json.dumps(generate(args.repository,args.output,args.name,args.entry),indent=2))
