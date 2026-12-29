"""Manage one private Demir Bot memory file. No network or account access."""
import argparse
from contextlib import contextmanager
from datetime import datetime, timezone
import fcntl
import json
import os
from pathlib import Path
import re
import stat
import sys
import tempfile
import uuid

SLUG = r'[a-z0-9]+(?:-[a-z0-9]+)*'
LIMIT = 128 * 1024
SECRET = re.compile(
    r'(?i)-----BEGIN .*PRIVATE KEY|(?:password|api[_ -]?key|token|secret)\s*[:=]'
    r'|bearer\s+\S+|(?:sk-|gh[pousr]_|github_pat_)[a-zA-Z0-9_-]{12,}'
    r'|://[^/\s]+:[^/\s]+@'
)


class MemoryProblem(ValueError):
    """Only these fixed messages are safe to display."""


def require(ok, message='Invalid memory file'):
    if not ok:
        raise MemoryProblem(message)


def filename(scope):
    require(len(scope) <= 64 and re.fullmatch('personal|project-' + SLUG, scope),
            'Use personal or project-<lowercase-slug>')
    return f'demir-bot-memory--{scope}.json'


def unique(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs), 'Duplicate JSON field')
    return result


def line(value, limit):
    require(isinstance(value, str) and 0 < len(value) <= limit and value == value.strip()
            and value.isprintable() and not SECRET.search(value),
            'Use a short, single line without secrets')


def validate(data, scope):
    require(type(data) is dict and data.keys() == {'format', 'scope', 'id', 'revision', 'notes'})
    require(data['scope'] == scope and data['format'] == 'demir-memory-v1', 'Wrong scope or format')
    require(type(data['revision']) is int and data['revision'] >= 0)
    require(isinstance(data['id'], str) and re.fullmatch('[a-f0-9]{32}', data['id']))
    require(type(data['notes']) is dict and len(data['notes']) <= 100)
    for key, note in data['notes'].items():
        require(len(key) <= 64 and re.fullmatch(SLUG, key), 'Invalid note key')
        require(type(note) is dict and note.keys() == {'text', 'source', 'updated'})
        line(note['text'], 500)
        line(note['source'], 120)
        line(note['updated'], 20)
        datetime.strptime(note['updated'], '%Y-%m-%dT%H:%M:%SZ')


def private_dir(folder):
    require(folder.is_absolute() and folder.resolve() == folder,
            'Use an absolute, resolved private directory')
    require(not any((p / '.git').exists() or (p / '.git').is_symlink()
                    for p in (folder, *folder.parents)), 'Keep memory outside Git')
    info = folder.stat()
    require(stat.S_ISDIR(info.st_mode) and info.st_uid == os.getuid()
            and not info.st_mode & 0o077, 'Use a private directory you own (mode 700)')


def read_private(path, *, newline=None):
    info = path.lstat()
    require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1 and info.st_uid == os.getuid()
            and not info.st_mode & 0o077, 'Expected a private regular file (mode 600)')
    require(info.st_size <= LIMIT, 'Memory file too large')
    with path.open(encoding='utf-8', newline=newline) as source:
        return source.read()


def load(path, scope):
    data = json.loads(read_private(path), object_pairs_hook=unique)
    validate(data, scope)
    return data


def encode(data):
    validate(data, data['scope'])
    raw = (json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True) + '\n').encode()
    require(len(raw) <= LIMIT, 'Memory file too large')
    return raw


def write(path, data):
    write_private(path, encode(data))


def write_private(path, raw):
    require(len(raw) <= LIMIT, 'Memory file too large')
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
        name = Path(tmp.name)
        try:
            tmp.write(raw)
            tmp.flush()
            os.fsync(tmp.fileno())
            tmp.close()
            os.replace(name, path)
        finally:
            name.unlink(missing_ok=True)


@contextmanager
def locked(folder):
    private_dir(folder)
    # Serialize cooperating processes on the same filesystem, including first use.
    with os.fdopen(os.open(folder / '.memory.lock', os.O_CREAT | os.O_RDWR | os.O_NOFOLLOW,
                           0o600), 'r+b') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        yield


def perform(args):
    folder = args.directory
    path = folder / filename(args.scope)
    with locked(folder):
        if args.action == 'init':
            require(not os.path.lexists(path), 'Already exists. Read the current file first')
            data = dict(format='demir-memory-v1', id=uuid.uuid4().hex,
                        scope=args.scope, revision=0, notes={})
            write(path, data)
        data = load(path, args.scope)
        notes = data['notes']
        if args.action in ('put', 'forget'):
            require(args.expect == f"{data['id']}:{data['revision']}",
                    'Stale or different store. Read again and resolve the conflict')
            if args.action == 'put':
                value = sys.stdin.read(502).removesuffix('\n')
                now = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
                notes[args.key] = dict(text=value, source=args.source, updated=now)
            else:
                require(args.key in notes, 'Unknown note')
                del notes[args.key]
            data['revision'] += 1
            write(path, data)
            require(data == load(path, args.scope), 'Readback mismatch')
        result = dict(scope=args.scope, version=f"{data['id']}:{data['revision']}")
        if args.action == 'list':
            result['keys'] = sorted(notes)
        if args.action == 'get':
            require(args.key in notes, 'Unknown note')
            result['note'] = notes[args.key]
        return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--directory', type=Path, required=True)
    parser.add_argument('--scope', required=True)
    actions = parser.add_subparsers(dest='action', required=True)
    for action in ('init', 'list', 'get', 'put', 'forget'):
        command = actions.add_parser(action)
        if action in ('get', 'put', 'forget'):
            command.add_argument('key')
        if action == 'put':
            command.add_argument('--source', required=True, help='Short non-sensitive source label')
        if action in ('put', 'forget'):
            command.add_argument('--expect', required=True, help='Store ID:revision from list or get')
        if action in ('init', 'put', 'forget'):
            command.add_argument('--confirm', action='store_true', required=True)
    try:
        print(json.dumps(perform(parser.parse_args()), ensure_ascii=False))
    except MemoryProblem as error:
        parser.exit(1, f'Memory unavailable. {error}\n')
    except (ValueError, OSError, RecursionError, RuntimeError):
        parser.exit(1, 'Memory unavailable. Check the file, date, path and permissions.\n')


if __name__ == '__main__':
    main()
