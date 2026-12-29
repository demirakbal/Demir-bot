"""Verify a reviewed command contract. Usage: verify.py CHECKOUT CONTRACT.json"""
import argparse
import json
import re
import shlex
import subprocess
from pathlib import Path


def verify(repo, contract):
    def git(*args):
        return subprocess.check_output(['git', '--no-replace-objects', '-C', str(repo),
                                        *args], text=True)
    head = git('rev-parse', '--verify', 'HEAD').strip()
    if head != contract['revision']:
        raise ValueError('revision changed: review examples again')
    if 'parser_line' in contract:
        import importlib.util
        import tempfile
        spec=importlib.util.spec_from_file_location('generator',Path(__file__).with_name('generate.py'))
        generator=importlib.util.module_from_spec(spec)
        spec.loader.exec_module(generator)
        with tempfile.TemporaryDirectory() as tmp:
            expected=generator.generate(repo, Path(tmp)/'candidate', contract['name'], contract['file'])
        if expected != contract:
            raise ValueError('generated guide contract differs from source')
        return {'revision': head, 'examples': len(contract['examples']), 'status': 'needs human review'}
    if not contract.get('examples') or not contract.get('evidence'):
        raise ValueError('examples and evidence required')
    for command in contract['examples']:
        tokens = shlex.split(command)
        if not tokens or tokens[0] != contract['command']:
            raise ValueError('unexpected command')
        for token in tokens:
            name = token.split('=', 1)[0] if token.startswith('-') else token
            evidence = contract['evidence'].get(name)
            if not evidence:
                raise ValueError('unverified token: ' + name)
            path = evidence['file']
            if not re.fullmatch(r'[\w./-]+', path) or path.startswith('/') or '..' in path.split('/'):
                raise ValueError('expected tracked relative path')
            source = git('cat-file', 'blob', head + ':' + path)
            line = evidence['line']
            if line not in source.splitlines() or not re.search(
                    r'(?<![\w-])' + re.escape(name) + r'(?![\w-])', line):
                raise ValueError('source no longer supports ' + name)
            if '=' in token and token not in evidence.get('allowed', []):
                raise ValueError('unreviewed flag value')
    return {'revision': head, 'examples': len(contract['examples']), 'status': 'needs human review'}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('repository', type=Path)
    parser.add_argument('contract', type=Path)
    args = parser.parse_args()
    contract = json.loads(args.contract.read_text())
    result = verify(args.repository, contract)
    if 'parser_line' in contract:
        import hashlib
        draft = args.contract.with_name('SKILL.md.draft')
        if hashlib.sha256(draft.read_bytes()).hexdigest()!=contract['draft_sha256']:
            raise ValueError('draft differs from verified examples')
    print(json.dumps(result))
