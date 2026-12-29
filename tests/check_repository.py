"""Offline checks for a Git checkout. Never contact providers or print matched secrets."""
from html.parser import HTMLParser
from pathlib import Path
import os
import re
import runpy
import subprocess
from urllib.parse import unquote, urlsplit

from markdown_it import MarkdownIt

from structural import HERE, ROOT as PLUGIN, anchors, read_json

REPO = HERE.parent
SKILLS = PLUGIN / 'skills'
MARKDOWN = MarkdownIt('commonmark').enable('table')
PRIVATE_NAMES = {'.env', '.qmd', '.firecrawl', 'private', 'demir-bot-private', 'backups',
                 'auth.json', 'credentials.json', 'id_rsa', 'id_ed25519'}
PRIVATE_SUFFIXES = {'.key', '.pem', '.p12', '.pfx', '.db', '.sqlite', '.sqlite3', '.log'}
SENSITIVE = re.compile(
    rb'-----BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY-----'
    rb'|(?:gh[pousr]_|github_pat_|sk-(?:proj-)?|AIza)[A-Za-z0-9_-]{30,}'
    rb'|(?:/Users/|/home/)[\w.-]+/'
)


def tracked_files():
    raw = subprocess.check_output(['git', 'ls-files', '-z', '--', '.'], cwd=REPO)
    return {Path(os.fsdecode(path)) for path in raw.split(b'\0') if path}


def check_privacy(files):
    problems = []
    for path in sorted(files):
        name = path.name.lower()
        private = (PRIVATE_NAMES.intersection(part.lower() for part in path.parts)
                   or (name.startswith('.env.') and name != '.env.example')
                   or path.suffix.lower() in PRIVATE_SUFFIXES or '.sqlite-' in name)
        file = REPO / path
        if private or file.is_symlink() or not file.is_file():
            problems.append(f'Excluded path or non-regular file: {str(path)!r}')
        elif SENSITIVE.search(file.read_bytes()):
            problems.append(f'Possible credential or home path in {str(path)!r} (match redacted)')
    return problems


class Document(HTMLParser):
    def __init__(self, path):
        super().__init__()
        text = (REPO / path).read_text(encoding='utf-8')
        self.ids = set()
        self.links = []
        if path.suffix == '.md':
            self.ids.update(anchors(text))
            text = MARKDOWN.render(text)
        self.feed(text)
        self.close()

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if values.get('id'):
            self.ids.add(values['id'])
        for attr in ('href', 'src', 'poster'):
            if values.get(attr):
                self.links.append(values[attr])


def check_links(files):
    docs = {p: Document(p) for p in sorted(files) if p.suffix in {'.md', '.html'}}
    targets = files | {parent for p in files for parent in p.parents}
    errors = []
    count = 0
    for path, doc in docs.items():
        for link in doc.links:
            url = urlsplit(link)
            if url.scheme or url.netloc:
                continue
            count += 1
            target = Path(os.path.normpath(path.parent / unquote(url.path))) if url.path else path
            if target not in targets:
                errors.append(f'{path}: missing target {target}')
            elif url.fragment and target in docs and unquote(url.fragment) not in docs[target].ids:
                errors.append(f'{path}: missing heading or ID in {target} (#{url.fragment})')
    print(f'Checked {count} internal links in {len(docs)} documents.')
    return errors


def check_skills():
    errors = []
    codex = read_json(PLUGIN / '.codex-plugin/plugin.json')
    portable = read_json(PLUGIN / 'plugin.json')
    if any(codex[k] != portable[k] for k in ('name', 'version', 'description')):
        errors.append('Plugin manifests disagree on name, version or description.')
    if codex['interface'] != portable['extensions']['com.openai']['interface']:
        errors.append('Plugin interfaces disagree.')
    for field in ('logo', 'composerIcon'):
        icon = (PLUGIN / codex['interface'][field]).resolve()
        if not icon.is_relative_to(PLUGIN) or not icon.is_file():
            errors.append(f'Missing or out-of-package artwork: {field}')

    audit = runpy.run_path(str(SKILLS / 'agent-configuration-review/tools/catalogue.py'))['audit']
    errors.extend(audit(SKILLS)['issues'])
    select = runpy.run_path(str(SKILLS / 'demir-bot/tools/route.py'))['select']
    catalogue = (REPO / 'docs/skills.md').read_text(encoding='utf-8')
    examples = re.findall(r'^\| .*?/skills/([^/]+)/SKILL\.md\) \| (.+?) \|$', catalogue, re.M)
    expected = set(read_json(HERE / 'inventory.json')['skills']) - {'demir-bot'}
    if sorted(skill for skill, _ in examples) != sorted(expected):
        errors.append('docs/skills.md needs exactly one example per specialist.')
    for skill, prompt in examples:
        choice = select(prompt)['skill']
        if choice != skill:
            errors.append(f'Catalogue example for {skill} selected {choice}.')
    print(f'Checked both manifests and {len(examples)} offline specialist routes.')
    return errors


if __name__ == '__main__':
    files = tracked_files()
    issues = check_privacy(files)
    if not issues:
        print(f'Checked {len(files)} tracked files for private paths and credential patterns.')
        issues = check_links(files) + check_skills()
    for issue in issues:
        print(f'ERROR: {issue}')
    raise SystemExit(1 if issues else 0)
