"""Preview a local workflow, or send a routed request to read-only Codex."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
# Ordered by requested outcome. Pairs require both signals, in either order.
RULES = [
    ('execution-details', r'explain your actions|show execution details|review your last actions'),
    ('agent-configuration-review', r'agent config|skill triggers?|routing conflicts?|duplicate skills?|review .{0,30}hook'),
    ('repository-to-skill', r'skill\b', r'repo(?:s|sitory|sitories)?\b|parser\b|checkout\b|cli\b|revision\b'),
    ('project-demonstrations', r'showcase|recruiter demo|walkthrough script|show .{0,35}recruiter|portfolio demo'),
    ('interactive-learning', r'quiz me|flashcards?|interactive (?:oral |study )?lessons?|oral (?:exam|practice|lesson|defen[cs]e)|practice (?:my )?thesis|(?:chapter|book|notes).{0,60}(?:course|lessons?|quiz)'),
    ('scientific-visualization', r'chart|plot|bars?\b|figure|graph\b', r'research|[0-9]+%|percent|axes|axis|labels?|denominators?|intervals?|data rows|counts|proportions|rates|trend'),
    ('demonstration-development', r'demo|recording|walkthrough|video|clip', r'specify|specification|requirements|acceptance criteria|interaction we should build'),
    ('visual-debugging', r'bug report|timestamped repro|(?:recording|screenshot|clip|footage|tutorial|video).{0,170}(?:bug|error|fail|defect|missing|reproduc|regression|crash)|(?:bug|defect|fail|crash).{0,65}(?:recording|clip|screenshot)'),
    ('ai-rag-evaluation', r'retriev|rag\b|ranking|grounding|model regress|answer support|expected page', r'evaluat|audit|score|diagnos|benchmark|compar|failure|miss|generation problem|recall@|hit@|rank'),
    ('youtube-learning', r'youtube|youtu\.be|(?:explain|summari[sz]e|learn from).{0,40}(?:tutorial|video|clip)'),
    ('deep-research-and-idea-validation', r'bibtex|citation (?:chain|graph|snowball)|citing papers|research integrity|(?:anonymi[sz]|audit|compar|validat|evaluat|review|assess|investigat).{0,75}(?:studies|research|thesis|literature|claims|paper)|literature review'),
    ('assignment-deliverables-checker', r'(?:check|audit|review|compare).{0,65}(?:submission|deliverables|rubric|files against)'),
    ('assignment-planning-and-delivery', r'(?:plan|break down|complete|solve).{0,50}(?:assignment|lab\b|rubric|coursework)'),
    ('haskell-functional-programming', r'haskell|foldr\b|ghci\b|ghc\b'),
    ('swiftui-performance-and-concurrency', r'swiftui|mainactor|swift concurrency|taskgroup'),
    ('jurisdiction-specific-legal-feasibility', r'legal feasibility|jurisdiction|is .{1,55} legal\b'),
    ('privacy-review', r'privacy review|data retention|(?:audit|review|check).{0,40}(?:private data|personal data|privacy|pii\b)'),
    ('ml-training-specialist', r'fine[- ]?tun|train(?:ing)? (?:an? |the )?(?:model|llm|network)|training budget'),
    ('personal-writing', r'email|cover letter|résumé|resume\b.{0,40}(?:vacancy|job)|cv\b|vacancy|(?:write|draft|rewrite).{0,45}linkedin'),
    ('demir-linkedin', r'linkedin|buffer (?:post|queue)'),
    ('git-and-github-workflow', r'git(?:hub)?\b|pull request|merge conflict|ci (?:log|failure|timeout)'),
    ('release-readiness-and-observability', r'roll ?back|release readiness|deploy(?:ment)?|migration plan|monitoring plan'),
    ('frontend-quality-and-accessibility', r'keyboard navigation|accessibility|responsive layout|screen reader|focus order|frontend|front.end|wcag'),
    ('architecture-review', r'architecture review|system design|(?:review|compare|trace).{0,50}(?:architecture|service boundaries|data flow)'),
    ('documentation-and-adrs', r'readme|documentation|decision record|adr\b|architecture diagram'),
    ('requirements-and-traceability', r'traceability|trace .{0,45}requirement|acceptance criteria|conflicting requirements'),
    ('project-requirements-discovery', r'discovery interview|gather requirements|interview questions|clarify requirements|plan (?:a |the )?feature'),
    ('code-refactoring-refactor-clean', r'refactor|simplify .{0,40}(?:function|code)|remove duplication'),
    ('qa-and-test-evidence', r'run (?:the )?tests|write .{0,30}tests?|regression check|test (?:plan|evidence|coverage|suite)'),
    ('demir-bot', r'demir bot|implement .{0,60}feature|fix .{0,40}bug|coordinate .{0,70}workflows?')
]


SETUP = 'demir-bot/references/setup.md'


def setup_request(text):
    return re.match(
        r'^(?:(?:please|to|can you|could you) )?(?:(?:set up|setup|configure|personalize|personalise) '
        r'(?:(?:my )?demir bot(?=$|[.,!?]| (?:for me|preferences|profile|setup)\b)|'
        r'(?:my )?(?:email|linkedin) (?:tone|style|voice)\b|my (?:personal |writing )?preferences\b)'
        r'|(?:(?:start|resume|continue|run|open|take|edit|update|skip) (?:the |my )?)?'
        r'(?:demir bot (?:setup|onboarding|survey)|(?:email|linkedin) (?:tone |style )?survey)\b)',
        text.strip().casefold())


def select(prompt):
    if not prompt.strip():
        raise ValueError('Provide a task')
    aliases = json.loads((ROOT/'demir-bot/references/legacy-routes.json').read_text())
    explicit = re.match(r'^\s*(?:use\s+)?\$(?:demir-bot-pilot:)?([a-z0-9-]+)\b', prompt, re.I)
    guide = None
    if explicit:
        name = explicit[1].lower()
        if name in aliases:
            guide = aliases[name]['guide']
            name = aliases[name]['skill']
        if name not in {r[0] for r in RULES}:
            return dict(skill=None, reason='unrecognized shortcut', prompt=prompt)
        reason = 'legacy shortcut' if guide else 'explicit'
        body = prompt[explicit.end():].lstrip(' :,\n')
    else:
        text = ' '.join(prompt.casefold().split())[:3000]
        text = re.sub(r'\b(?:not|without|instead of|do not|don.t) (?:an? )?[^,.;]{1,70}(?=[,.;]|$)', ' ', text)
        memory_action = r'\b(?:set up|enable|save|remember|recall|read|load|resume|edit|update|correct|forget|remove|delete)\b'
        learning = (r'\b(?:enable|disable|start|stop|turn on|turn off) (?:automatic |approval-based )?'
                    r'learning\b(?=$|[.,!?]| (?:for|in|from|suggestions)\b)'
                    r'|\blearn from (?:my |this |these )?(?:feedback|corrections?)\b'
                    r'|\b(?:review|revise|postpone|reject|approve|undo|save|apply) (?:the |my )?'
                    r'(?:(?:learning|preference) proposal\b|p-\d{8}-\d{3}\b)')
        maintenance = (r'\b(?:demir bot |plugin )?(?:maintenance monitor(?:ing)?|automatic maintenance)\b'
                       r'|\b(?:monitor|watch|check for drift in)\b.{0,48}\b(?:demir bot|plugin installation|'
                       r'upstream files?|plugin drift)\b'
                       r'|\b(?:pause|resume|disable|enable|stop|review)\b.{0,35}\b(?:demir bot|plugin) monitor\b')
        if setup_request(text):
            name, guide = 'demir-bot', SETUP
        elif re.search(maintenance, text):
            name = 'demir-bot'
            guide = 'demir-bot/references/capability-maintenance.md'
        elif re.search(learning, text):
            name = 'demir-bot'
            guide = 'demir-bot/references/learning-proposals.md'
        elif re.search(memory_action + r'.{0,100}\bshared memory\b', text):
            name = 'demir-bot'
            guide = 'demir-bot/references/shared-memory.md'
        elif re.search(r'(?:schedule|publish|queue).{0,40}linkedin', text):
            name = 'demir-linkedin'
        else:
            name = next((key for key, *patterns in RULES
                         if all(re.search(r'\b(?:'+pattern+')', text) for pattern in patterns)), None)
        if not name:
            return dict(skill=None, reason='no match', prompt=prompt)
        reason, body = 'task match', prompt
    if explicit and name in ('demir-bot', 'personal-writing') and setup_request(body):
        guide = SETUP
    if not (ROOT/name/'SKILL.md').is_file() or (guide and not (ROOT/guide).is_file()):
        raise ValueError('Missing workflow file for '+name)
    note = ' Apply the guide '+guide+' within this workflow.' if guide else ''
    return dict(skill=name, reason=reason,
                prompt=f'Use $demir-bot-pilot:{name}.{note}\n\n{body}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('task', nargs='?', help='Default: read request from standard input')
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--json', action='store_true')
    mode.add_argument('--run', action='store_true', help='Send to local Codex CLI in read-only mode')
    args = parser.parse_args()
    task = args.task if args.task is not None else sys.stdin.read()
    choice = select(task)
    if args.run:
        print('Workflow:', choice['skill'] or 'general', file=sys.stderr)
        return subprocess.run(['codex', 'exec', '--sandbox', 'read-only', '--no-subagents',
                               '--web-search', 'disabled', '--ephemeral', '-'],
                              input=choice['prompt'], text=True).returncode
    print(json.dumps(choice, ensure_ascii=False) if args.json else choice['prompt'])
    return 0


if __name__ == '__main__':
    sys.exit(main())
