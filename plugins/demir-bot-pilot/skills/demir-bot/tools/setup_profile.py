"""Optional offline Demir Bot setup. Only an explicit save writes a topic."""
import argparse
import os
from pathlib import Path
import re
import sys

from shared_memory import MemoryProblem, line, locked, private_dir, read_private, require, write_private

GUIDE = Path(__file__).resolve().parents[1] / 'references/setup.md'
TOPICS = ('background', 'communication', 'coding', 'email', 'linkedin', 'memory', 'testing')
FILES = {'background': 'facts.md', 'email': 'tones/email.md', 'linkedin': 'tones/linkedin.md'}


def questions():
    """Use the chat guide's numbered tables as the only question bank."""
    sections = re.split(r'^## (\d[ab]?)\. (.+)$', GUIDE.read_text(encoding='utf-8'), flags=re.M)
    result = {}
    for key, number, name, table in zip(TOPICS, sections[1::3], sections[2::3], sections[3::3], strict=True):
        rows = [row.strip('|').split('|') for row in table.splitlines() if row.startswith('|')][2:]
        fields = {}
        for question, a, b, c in rows:
            fields[f'- [{name}] {question.strip()} '] = (a.strip(), b.strip(), c.strip())
        require(fields, 'Missing survey questions')
        result[key] = (number, name, fields)
    return result


def profile_root():
    home = Path(os.environ.get('CODEX_HOME') or Path.home() / '.codex')
    return Path(os.environ.get('DEMIR_BOT_PROFILE_DIR') or home / 'demir-bot-private')


def check_folder(folder):
    require(folder.is_absolute() and folder.resolve() == folder,
            'Use an absolute private directory without links')
    for parent in (folder, *folder.parents):
        require(not os.path.lexists(parent / '.git') and not (parent / '.codex-plugin').exists(),
                'Keep profiles outside Git and plugins')
    if folder.exists():
        private_dir(folder)


def snapshot(root, path):
    check_folder(root)
    if path.parent != root:
        check_folder(path.parent)
    if not os.path.lexists(path):
        return ''
    return read_private(path, newline='')


def save(root, path, original, changes):
    check_folder(root)
    root.mkdir(mode=0o700, parents=True, exist_ok=True)
    with locked(root):
        require(snapshot(root, path) == original, 'Profile changed during review. Start again.')
        path.parent.mkdir(mode=0o700, exist_ok=True)
        private_dir(path.parent)
        updated = original
        newline = '\r\n' if '\r\n' in original else '\n'
        for field, (previous, answer) in changes.items():
            if previous is not None:
                updated = re.sub('^' + re.escape(field + previous) + r'(?=\r?$)',
                                 lambda _: field + answer, updated, count=1, flags=re.M)
            else:
                if updated and not updated.endswith('\n'):
                    updated += newline
                updated += field + answer + newline
        write_private(path, updated.encode())
        require(snapshot(root, path) == updated, 'Could not verify the saved profile')


def ask(field, options, previous):
    print('\n' + field.split('] ', 1)[1].strip())
    if previous is not None:
        print('Current:', previous)
    print('   '.join(f'{letter}) {option}' for letter, option in zip('ABC', options)))
    while True:
        response = input('> ').strip()
        choice = response.casefold()
        if choice in ('', 'skip', 'back', 'next', 'stop'):
            return choice or 'skip'
        if re.fullmatch(r'[abc](?:[,+ /]+[abc])*', choice):
            letters = dict.fromkeys(re.findall('[abc]', choice))
            response = ', '.join(options['abc'.index(i)] for i in letters)
        try:
            line(response, 240)
            return response
        except MemoryProblem as exc:
            print(exc)


def suggestions(activity, fallback):
    """Offer examples only. Never infer or approve an answer from a keyword."""
    contexts = (
        (r'study|studying|university|lectures?|homework|coursework|exams?',
         ('Hints first', 'Worked solutions', 'Quiz me')),
        (r'coding|code|programming|software|debugging|development',
         ('Minimal patch', 'Explanation of the bug', 'Implementation plan')),
        (r'jobs?|internships?|applications?|cv',
         ('Role shortlist', 'Tailored application', 'Interview practice')),
        (r'research|papers?|literature',
         ('Source comparison', 'Evidence summary', 'Open questions')),
        (r'writing|emails?|linkedin|drafts?',
         ('Ready-to-edit draft', 'Outline', 'Feedback on my wording')),
        (r'planning|travel|organizing|scheduling',
         ('Checklist', 'Schedule', 'Options within my budget')),
    )
    matches = [options for pattern, options in contexts
               if re.search(r'\b(?:' + pattern + r')\b', activity, re.I)]
    if not matches:
        return fallback
    if len(matches) == 1:
        return matches[0]
    return tuple([group[0] for group in matches[:2]] + ['Different approaches by task'])


def survey(root, key, topic, resume):
    number, title, fields = topic
    path = root / FILES.get(key, 'preferences.md')
    original = snapshot(root, path)
    require('\r' not in original.replace('\r\n', ''), 'Use LF or CRLF line endings')
    rows = original.replace('\r\n', '\n').split('\n')
    prompts = []
    saved = {}
    for field in fields:
        values = [row[len(field):] for row in rows if row.startswith(field)]
        require(len(values) <= 1, 'Duplicate setup field. Review your profile first.')
        if values:
            line(values[0], 240)
            saved[field] = values[0]
            if resume:
                continue
        prompts.append((field, values[0] if values else None))
    if not prompts:
        return
    print(f'\n{number}. {title}')
    changes = {}
    index = 0
    while True:
        if index < len(prompts):
            field, old = prompts[index]
            options = fields[field]
            if key == 'background' and field == list(fields)[1]:
                first = next(iter(fields))
                activity = changes[first][1] if first in changes else saved.get(first, '')
                if activity:
                    print('For', activity, '— give a separate answer per task if useful.')
                    options = suggestions(activity, options)
            answer = ask(field, options, old)
            if answer == 'stop':
                raise EOFError
            if answer == 'next':
                return
            if answer == 'back':
                index = max(0, index - 1)
                continue
            changes.pop(field, None)
            if answer != 'skip' and answer != old:
                changes[field] = (old, answer)
            index += 1
            continue
        if not changes:
            print('No changes.')
            return
        print('\nProposed changes to', path)
        for field, (old, new) in changes.items():
            print(field + (f'{old} → ' if old else '') + new)
        decision = input('Type save, edit, stop or Enter to discard this section: ').strip().lower()
        if decision == 'stop':
            raise EOFError
        if decision == 'edit':
            index = len(prompts) - 1
            continue
        if decision == 'save':
            save(root, path, original, changes)
            print('Saved and verified.')
        else:
            print('Discarded.')
        return


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--profile', type=Path, default=profile_root())
    parser.add_argument('--section', choices=(*TOPICS, 'tone', 'all'))
    parser.add_argument('--resume', action='store_true', help='Only ask unanswered questions')
    args = parser.parse_args()
    topics = questions()
    choices = {number: key for key, (number, _, _) in topics.items()}
    choices['4'] = 'tone'
    selected = args.section or ('all' if args.resume else None)
    if not selected:
        print('Demir Bot setup. Start with 1 to personalise by task or pick a topic.')
        for number, name, _ in topics.values():
            print(f'{number}. {name}')
        print('4 for both writing styles')
        selected = input('Choose a number, all, resume or Enter to skip: ').strip().lower()
        if selected in ('', 'skip', 'stop'):
            return
        if selected == 'resume':
            selected, args.resume = 'all', True
        selected = choices.get(selected, selected)
        require(selected in (*TOPICS, 'tone', 'all'), 'Choose a listed topic')
    print('Use A, B, C, A+B or your own answer. Leave out secrets.')
    print('Enter to skip, back to revisit, next to discard this topic, stop to exit.')
    print('Preferences never enable actions or grant permission.')
    for key, topic in topics.items():
        if selected in ('all', key) or (selected == 'tone' and key in ('email', 'linkedin')):
            survey(args.profile.expanduser(), key, topic, args.resume)
    print('Setup finished. Run with --resume for any unanswered questions.')


if __name__ == '__main__':
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print('\nStopped. Any unsaved answers were discarded.')
    except MemoryProblem as exc:
        sys.exit(str(exc))
    except (OSError, UnicodeError, RuntimeError):
        sys.exit('Could not access a private profile. Check the directory and permissions.')
