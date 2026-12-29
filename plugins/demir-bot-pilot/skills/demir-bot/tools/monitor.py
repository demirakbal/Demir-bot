"""Opt-in local maintenance. Each tick makes at most one bounded observation."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import plistlib
import signal
import subprocess
import sys
import time

import installation_doctor as doctor
import shared_memory as private
import status_dashboard as dashboard
import upstream_fingerprint as upstream
from shared_memory import require

FILE = 'monitor.json'
ADVICE = {
    'drift': 'Compare the selected installation with its source before reinstalling.',
    'manifest': 'Review the two plugin manifests for a version or identity mismatch.',
    'source': 'Review the selected plugin source changes.',
    'upstream': 'Review the selected local file changes before adopting them.',
    'index': 'The supplied index snapshot differs from the selected source.',
    'old_index': 'Refresh the dated index evidence before relying on it.',
    'providers': 'Review the supplied provider summary. No live account was checked.',
    'stale': 'One or more supplied provider observations are past the freshness limit.',
    'failed': 'Check access, input formats, limits and paths before resuming.',
    'interrupted': 'Inspect the interrupted check before resuming.',
    'recovered': 'Observation succeeded again. Check any remaining warnings.',
    'cleared': 'A previously observed warning cleared.',
}


def fingerprint(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


def location(value):
    path = Path(value)
    require(path.is_absolute() and path.resolve() == path, 'Use resolved absolute paths')
    return path


def config(args, now):
    c = vars(args).copy()
    for name in ('action', 'state'):
        del c[name]
    end = datetime.fromisoformat(c['until'].replace('Z', '+00:00'))
    require(end.tzinfo and end.timestamp() > now, 'Choose a future expiry with a timezone')
    c['until'] = int(end.timestamp())
    require(1 <= c['max_runs'] <= 200 and 1 <= c['interval_minutes'] <= 43200
            and 1 <= c['timeout_seconds'] <= min(300, c['interval_minutes'] * 60),
            'Check the run count, interval and timeout')
    require(c['source'] or c['upstream_root'] or c['providers'], 'Select a resource')
    require(not (c['installed'] or c['qmd_evidence']) or c['source'], 'Select the source too')
    require(bool(c['upstream_root']) == bool(c['file']), 'Select an upstream root and files')
    require(len(set(c['file'])) == len(c['file']) <= 100, 'Select up to 100 unique files')
    require(not c['mac_notify'] or sys.platform == 'darwin', 'Banners require macOS')
    if c['providers'] or c['qmd_evidence']:
        require(c['stale_days'] and 1 <= c['stale_days'] <= 3650, 'Specify evidence freshness')
    for key in ('source', 'installed', 'upstream_root', 'providers', 'qmd_evidence'):
        if c[key]:
            selected = location(c[key])
            if key in ('source', 'installed'):
                require(selected not in (Path.home(), Path('/')), 'Select a plugin root')
            require(selected != args.state and args.state not in selected.parents
                    and selected not in args.state.parents, 'Use separate monitoring storage')
    for name in c['file']:
        path = Path(name)
        require(not path.is_absolute() and path.parts and '..' not in path.parts
                and str(path) == name, 'Use contained, relative upstream paths')
        target = Path(c['upstream_root']) / path
        require(target != args.state and args.state not in target.parents,
                'Keep state separate from upstream inputs')
    require(not c['source'] or c['source'] != c['installed'], 'Choose distinct plugin roots')
    require(len(json.dumps(c)) <= 16384, 'Selection too large')
    return c


def plugin(root):
    path = location(root)
    manifest = path / '.codex-plugin' / 'plugin.json'
    require(not manifest.parent.is_symlink() and not manifest.is_symlink()
            and manifest.is_file(), 'Select a plugin directory')
    return doctor.inspect_tree(path)


def observe(c, now):
    """No file contents, provider names or absolute paths in the event stream."""
    result = {}
    if c['source']:
        source, files = plugin(c['source'])
        mismatch = source['portable_identity'] == 'differs'
        if c['installed']:
            installed, other = plugin(c['installed'])
            mismatch |= installed['portable_identity'] == 'differs'
            diff = doctor.compare_trees(files, other)
            changed = {name: [files.get(name), other.get(name)]
                       for names in diff.values() for name in names}
            result['drift'] = fingerprint(changed) if changed else None
        else:
            result['source'] = source['snapshot']
        result['manifest'] = mismatch
        if c['qmd_evidence']:
            row = doctor.index_evidence(location(c['qmd_evidence']), source['snapshot'])
            stale = now - datetime.fromisoformat(row['indexed_at']).timestamp() > c['stale_days'] * 86400
            result['index'] = not row['supplied_snapshot_matches']
            result['old_index'] = stale
    if c['upstream_root']:
        result['upstream'] = fingerprint(upstream.snapshot(location(c['upstream_root']), c['file']))
    if c['providers']:
        rows = dashboard.load_evidence(location(c['providers']),
                                       datetime.fromtimestamp(now, timezone.utc), c['stale_days'])
        result['stale'] = any(row['freshness'] == 'stale' for row in rows)
        for row in rows:
            del row['observed_at']
        result['providers'] = fingerprint(sorted(rows, key=lambda row: row['name']))
    return result


def transitions(before, after):
    changes = []
    for key in ('drift', 'manifest', 'index', 'old_index'):
        if before.get(key) != after.get(key):
            if after.get(key):
                changes.append(key)
            elif before.get(key):
                changes.append('cleared')
    for key in ('source', 'upstream', 'providers'):
        if key in before and before[key] != after[key]:
            changes.append(key)
    if after.get('stale') and not before.get('stale'):
        changes.append('stale')
    return sorted(set(changes))


def save(file, state):
    private.write_private(file, (json.dumps(state, sort_keys=True) + '\n').encode())


def read(file):
    state = json.loads(private.read_private(file), object_pairs_hook=private.unique)
    require(state['schema'] == 1 and fingerprint(state['config']) == state['scope'],
            'Changed configuration. Prepare a separate baseline')
    return state


def status(state, now):
    if state['mode'] == 'disabled':
        return 'disabled'
    if now >= state['config']['until']:
        return 'expired'
    if state['runs'] >= state['config']['max_runs']:
        return 'exhausted'
    return state['mode']


def event(state, now, changes):
    entry = dict(id=f"{state['scope'][:16]}-{state['runs']}", at=now,
                 changes=changes, banner='off')
    state['pending'].append(entry)
    return entry


def explain(entry):
    return dict(entry, advice=[ADVICE[k] for k in entry['changes']])


def notify(file, state, entry):
    # The private inbox is authoritative. A banner is best effort, never replayed.
    if state['config']['mac_notify']:
        entry['banner'] = 'unconfirmed'
        save(file, state)
        try:
            subprocess.run(['/usr/bin/osascript', '-e',
                            'display notification "Review the local maintenance inbox." with title "Demir Bot"'],
                           timeout=5, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except (OSError, subprocess.SubprocessError):
            return
        entry['banner'] = 'submitted'
        save(file, state)


def timeout(signum, frame):
    raise TimeoutError


def bounded_observation(config, now):
    remaining = config['until'] - time.time()
    if remaining <= 0:
        raise TimeoutError
    previous = signal.signal(signal.SIGALRM, timeout)
    try:
        signal.setitimer(signal.ITIMER_REAL, min(config['timeout_seconds'], remaining))
        return observe(config, now)
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, previous)


def tick(file, state, now):
    if status(state, now) != 'enabled' or now < state['next_at']:
        return None
    c = state['config']
    state.update(runs=state['runs'] + 1, mode='checking', last_attempt=now,
                 next_at=now + 60 * c['interval_minutes'])
    save(file, state)
    try:
        fresh = bounded_observation(c, now)
    except (OSError, ValueError, TypeError, RecursionError, RuntimeError, OverflowError):
        changes = [] if state['failed'] else ['failed']
        state.update(mode='blocked', failed=True)
    else:
        changes = transitions(state['baseline'], fresh)
        if state['failed']:
            changes.append('recovered')
        state.update(mode='enabled', failed=False, baseline=fresh, last_success=now)
    entry = event(state, now, changes) if changes else None
    save(file, state)
    if entry:
        if int(time.time()) < c['until']:
            notify(file, state, entry)
        return explain(entry)


def launch_agent(folder, state):
    label = 'local.demir-bot.maintenance.' + state['scope'][:16]
    arguments = [sys.executable, '-EB', str(Path(__file__).resolve()),
                 '--state', str(folder), 'tick']
    return plistlib.dumps(dict(Label=label, ProgramArguments=arguments,
                               StartInterval=state['config']['interval_minutes'] * 60,
                               ProcessType='Background')).decode()


def run(args):
    file = args.state / FILE
    action = args.action
    with private.locked(args.state):
        now = int(time.time())
        if action == 'prepare':
            require(not os.path.lexists(file), 'Existing monitor. Review its status first')
            c = config(args, now)
            state = dict(schema=1, config=c, scope=fingerprint(c), mode='prepared', runs=0,
                         next_at=0, baseline={}, failed=False, pending=[], last_success=None)
            save(file, state)
        state = read(file)
        if state['mode'] == 'checking':
            # The prior owner lost its lock before committing its result.
            state.update(mode='blocked', failed=True)
            event(state, now, ['interrupted'])
            save(file, state)
        if action == 'tick':
            return tick(file, state, now)
        if action == 'launchd':
            return launch_agent(args.state, state)
        if action == 'events':
            return [explain(item) for item in state['pending']]
        if action == 'ack':
            pending = [item for item in state['pending'] if item['id'] != args.event_id]
            require(len(pending) < len(state['pending']), 'Unknown event')
            state['pending'] = pending
        if action in ('enable', 'resume', 'pause', 'disable'):
            allowed = {'enable': ('prepared',), 'resume': ('paused', 'blocked'),
                       'pause': ('enabled',), 'disable': ('enabled', 'paused', 'prepared', 'blocked')}
            current = state['mode'] if action == 'disable' else status(state, now)
            require(current in allowed[action], 'Transition unavailable. Check status and limits')
            state['mode'] = dict(enable='enabled', resume='enabled',
                                 pause='paused', disable='disabled')[action]
        if action not in ('status', 'prepare'):
            save(file, state)
        return dict(state=status(state, now), scope=state['scope'][:16], runs=state['runs'],
                    max_runs=state['config']['max_runs'], last_success=state['last_success'],
                    until=state['config']['until'], pending=len(state['pending']),
                    failed=state['failed'], next_at=state['next_at'])


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument('--state', type=Path, required=True)
    commands = parser.add_subparsers(dest='action', required=True)
    setup = commands.add_parser('prepare', allow_abbrev=False)
    for name in ('source', 'installed', 'providers', 'qmd-evidence', 'upstream-root'):
        setup.add_argument('--' + name)
    setup.add_argument('--file', action='append', default=[])
    setup.add_argument('--stale-days', type=int)
    setup.add_argument('--mac-notify', action='store_true')
    setup.add_argument('--until', required=True)
    for name in ('interval-minutes', 'timeout-seconds', 'max-runs'):
        setup.add_argument('--' + name, type=int, required=True)
    for name in ('status', 'tick', 'events', 'launchd'):
        commands.add_parser(name)
    commands.add_parser('ack').add_argument('event_id')
    for name in ('enable', 'pause', 'resume', 'disable'):
        commands.add_parser(name, allow_abbrev=False).add_argument('--confirm', action='store_true', required=True)
    try:
        result = run(parser.parse_args())
        if result is not None:
            print(result if isinstance(result, str) else json.dumps(result))
    except private.MemoryProblem as error:
        parser.exit(2, f'Monitor unavailable. {error}\n')
    except (ValueError, KeyError, TypeError, OSError, RecursionError, RuntimeError, OverflowError):
        parser.exit(2, 'Monitor unavailable. Check private state, paths and settings.\n')


if __name__ == '__main__':
    main()
