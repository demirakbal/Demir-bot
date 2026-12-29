"""Suggest a scoped preference or manage an explicitly authorized local proposal."""
import argparse
from datetime import datetime, timedelta, timezone
import hashlib
import json
from pathlib import Path
import re
import sys

import shared_memory as memory
from shared_memory import MemoryProblem, line, require

ID = r'P-[0-9]{8}-[0-9]{3}'
FIELDS = {'schema_version', 'id', 'revision', 'state', 'created_at', 'updated_at',
          'scope', 'owner', 'origin', 'storage_approval_ref', 'adoption_approval',
          'review_after', 'retain_until', 'supersedes', 'key', 'base'}
SECTIONS = ('Problem', 'Proposed change', 'Evidence', 'Trade-offs', 'Decision', 'Application')
OPEN = ('proposed', 'postponed')


def slug(value):
    require(isinstance(value, str) and len(value) <= 64 and re.fullmatch(memory.SLUG, value),
            'Use a short lowercase label')


def suggestion():
    """Only minimized, user-attributed observations selected in this conversation."""
    raw = sys.stdin.read(4097)
    require(len(raw) <= 4096, 'Provide a summary, not a transcript')
    data = json.loads(raw, object_pairs_hook=memory.unique)
    require(type(data) is dict and data.keys() == {'key', 'text', 'signal', 'evidence'})
    slug(data['key'])
    line(data['text'], 500)
    refs = data['evidence']
    require(type(refs) is list and 1 <= len(refs) <= 4)
    for ref in refs:
        slug(ref)
    if data['signal'] == 'correction':
        if len(set(refs)) < 2:
            return None
    elif data['signal'] != 'future-preference':
        return None
    return dict(data, evidence=list(dict.fromkeys(refs)))


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


def render(meta, body):
    # A restricted YAML subset. Never evaluate arbitrary YAML tags or Markdown.
    fields = [k + ': ' + json.dumps(v, ensure_ascii=False) for k, v in meta.items()]
    sections = ['## ' + k + '\n' + body[k] for k in SECTIONS]
    return '---\n' + '\n'.join(fields) + '\n---\n\n' + '\n\n'.join(sections) + '\n'


def parse(path, scope):
    raw = memory.read_private(path)
    front, *parts = raw.strip().split('\n\n')
    require(front.startswith('---\n') and front.endswith('\n---'))
    entries = [row.split(': ', 1) for row in front.splitlines()[1:-1]]
    meta = memory.unique([(k, json.loads(v, object_pairs_hook=memory.unique)) for k, v in entries])
    require(meta.keys() == FIELDS and meta['schema_version'] == 1)
    require(meta['id'] == path.stem and meta['scope'] == scope, 'Wrong proposal or scope')
    require(type(meta['revision']) is int and meta['revision'] > 0)
    slug(meta['key'])
    require(meta['owner'] == memory.filename(scope))
    require(meta['state'] in (*OPEN, 'applied', 'rejected', 'reverted', 'applying', 'reverting'))
    sections = [part.split('\n', 1) for part in parts]
    body = memory.unique([(k.removeprefix('## '), v) for k, v in sections])
    require(tuple(body) == SECTIONS)
    for value in body.values():
        line(value, 500)
    require(raw == render(meta, body), 'Unrecognized proposal format')
    return meta, body


def persist(path, meta, body):
    memory.write_private(path, render(meta, body).encode())
    require(parse(path, meta['scope']) == (meta, body), 'Proposal readback failed')


def target(args):
    return memory.load(args.directory / memory.filename(args.scope), args.scope)


def applied_note(data, key):
    # Allow unrelated edits during rollback, never a different store or edited note.
    return digest([data['id'], data['scope'], key, data['notes'].get(key)])


def prepare(args, now, old=None):
    item = suggestion()
    if not item:
        return {'state': 'no-proposal'}
    slug(args.storage_ref)
    data = target(args)
    key = item['key']
    require(key not in data['notes'], 'Existing note. Review it through shared memory')
    if old is None:
        prefix = now.strftime('P-%Y%m%d-')
        for n in range(1, 1000):
            path = args.queue / f'{prefix}{n:03}.md'
            if not path.exists() and not path.is_symlink():
                break
        else:
            raise MemoryProblem('No available ID')
        meta = dict(schema_version=1, id=path.stem, revision=1, created_at=now.isoformat(),
                    scope=args.scope, owner=memory.filename(args.scope), key=key,
                    review_after=(now + timedelta(days=30)).isoformat(),
                    retain_until=(now + timedelta(days=90)).isoformat(), supersedes=None)
    else:
        path, meta = old
        require(meta['state'] in OPEN and meta['key'] == key, 'Cannot retarget a proposal')
        meta['revision'] += 1
        meta['supersedes'] = meta['revision'] - 1
    meta.update(state='proposed', updated_at=now.isoformat(), base=digest(data),
                storage_approval_ref=args.storage_ref, origin=item['signal'], adoption_approval=None)
    body = dict(zip(SECTIONS, ['Possible recurring preference for ' + key, item['text'],
                               ', '.join(item['evidence']), 'May be specific to this task.',
                               'Awaiting approval.', 'No change.']))
    persist(path, meta, body)
    return preview(meta, body, now)


def preview(meta, body, now):
    result = dict(id=meta['id'], revision=meta['revision'], scope=meta['scope'],
                  state=meta['state'], key=meta['key'], retain_until=meta['retain_until'])
    if now >= datetime.fromisoformat(meta['retain_until']):
        return dict(result, expired=True, deletion_due=True)
    if meta['state'] != 'rejected':
        result.update(change=body['Proposed change'], evidence=body['Evidence'],
                      review_due=now >= datetime.fromisoformat(meta['review_after']),
                      review=digest([meta, body]))
    return result


def decide(args, now):
    require(re.fullmatch(ID, args.id), 'Invalid proposal ID')
    path = args.queue / (args.id + '.md')
    meta, body = parse(path, args.scope)
    info = preview(meta, body, now)
    if args.action == 'review':
        return info
    require(not info.get('expired'), 'Expired. Review retention before deletion')
    require(args.expect == info.get('review'), 'Review the current proposal again')
    if args.action == 'revise':
        return prepare(args, now, (path, meta))
    slug(args.decision_ref)
    if args.action in ('reject', 'postpone'):
        require(meta['state'] in OPEN, 'Proposal is closed')
        if args.action == 'reject':
            meta.update(state='rejected', retain_until=(now + timedelta(days=90)).isoformat(),
                        base=None, origin=None, storage_approval_ref=None)
            body = dict.fromkeys(SECTIONS, 'Removed.')
        else:
            meta['state'] = 'postponed'
        body['Decision'] = meta['state'] + ' ' + args.decision_ref
    else:
        require(args.confirm, 'Explicit decision required')
        undo = args.action == 'undo'
        expected = 'applied' if undo else 'proposed'
        require(meta['state'] == expected, 'Review the current state before changing memory')
        data = target(args)
        key = meta['key']
        current = applied_note(data, key) if undo else digest(data)
        require(current == meta['base'], 'Memory changed. Review before proceeding')
        source = f"learning-{meta['id']}-r{meta['revision']}"
        if undo:
            note = data['notes'].get(key)
            require(note and note['source'] == source and note['text'] == body['Proposed change'],
                    'Original note changed')
            del data['notes'][key]
        else:
            require(key not in data['notes'], 'Cannot replace an existing note')
            data['notes'][key] = dict(text=body['Proposed change'], source=source,
                                      updated=now.strftime('%Y-%m-%dT%H:%M:%SZ'))
            meta['adoption_approval'] = args.decision_ref
        data['revision'] += 1
        memory.encode(data)
        # Fail closed if interrupted between the two files. Never silently replay.
        meta.update(state='reverting' if undo else 'applying', updated_at=now.isoformat())
        body['Decision'] = args.action + ' ' + args.decision_ref + ' ' + args.expect
        persist(path, meta, body)
        memory.write(args.directory / meta['owner'], data)
        require(target(args) == data, 'Check memory after interrupted update')
        meta.update(state='reverted' if undo else 'applied', base=applied_note(data, key),
                    retain_until=(now + timedelta(days=90)).isoformat())
        body['Application'] = f"{meta['state']} {key} at revision {data['revision']}. Behavior unverified."
    meta['updated_at'] = now.isoformat()
    persist(path, meta, body)
    return preview(meta, body, now)


def run(args):
    memory.filename(args.scope)
    if args.action == 'suggest':
        item = suggestion()
        if not item:
            return {'state': 'no-proposal'}
        return dict(item, scope=args.scope, state='suggested', saved=False)
    if args.action in ('save', 'revise', 'apply', 'undo'):
        memory.private_dir(args.directory)
        memory.private_dir(args.queue)
        require(not args.directory.samefile(args.queue), 'Keep proposals separate from active memory')
        first, second = sorted((args.directory, args.queue))
        with memory.locked(first), memory.locked(second):
            now = datetime.now(timezone.utc).replace(microsecond=0)
            return prepare(args, now) if args.action == 'save' else decide(args, now)
    with memory.locked(args.queue):
        return decide(args, datetime.now(timezone.utc).replace(microsecond=0))


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument('--scope', required=True)
    actions = parser.add_subparsers(dest='action', required=True)
    for action in ('suggest', 'save', 'review', 'revise', 'postpone', 'reject', 'apply', 'undo'):
        cmd = actions.add_parser(action, allow_abbrev=False)
        if action != 'suggest':
            cmd.add_argument('--queue', type=Path, required=True)
        if action in ('save', 'revise', 'apply', 'undo'):
            cmd.add_argument('--directory', type=Path, required=True)
        if action not in ('suggest', 'save'):
            cmd.add_argument('id')
        if action not in ('suggest', 'review', 'save'):
            cmd.add_argument('--expect', required=True, help='Current review fingerprint')
        if action in ('save', 'revise'):
            cmd.add_argument('--storage-ref', required=True)
        elif action != 'suggest' and action != 'review':
            cmd.add_argument('--decision-ref', required=True)
        if action in ('apply', 'undo'):
            cmd.add_argument('--confirm', action='store_true', required=True)
    try:
        print(json.dumps(run(parser.parse_args()), ensure_ascii=False))
    except MemoryProblem as error:
        parser.exit(1, f'Learning unavailable. {error}\n')
    except (ValueError, KeyError, TypeError, OSError, RecursionError, RuntimeError):
        parser.exit(1, 'Learning unavailable. Check the proposal, permissions and memory file.\n')


if __name__ == '__main__':
    main()
