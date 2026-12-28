"""Practice cited cards. Usage: study.py cards.json [--progress FILE] [--reset]"""
import argparse
import hashlib
import json
import os
import tempfile
from pathlib import Path


def load(course, progress=None):
    raw = course.read_bytes()
    cards = json.loads(raw)
    if not isinstance(cards, list) or not cards:
        raise ValueError('supply a nonempty card list')
    for card in cards:
        for key in ('question', 'answer', 'hint', 'source'):
            if not isinstance(card.get(key), str) or not card[key].strip():
                raise ValueError('missing ' + key)
    fresh = {'course': hashlib.sha256(raw).hexdigest(), 'position': 0, 'misses': []}
    state = fresh
    if progress is not None:
        if progress.is_symlink() or progress.resolve() == course.resolve():
            raise ValueError('choose a separate local progress file')
        if progress.exists():
            state = json.loads(progress.read_text())
            if (set(state) != set(fresh) or state['course'] != fresh['course']
                    or type(state['position']) is not int or not 0 <= state['position'] <= len(cards)
                    or not isinstance(state['misses'], list)
                    or any(type(i) is not int or not 0 <= i < state['position'] for i in state['misses'])):
                raise ValueError('progress does not match these cards')
    return cards, state


def save(state, path):
    if path is None:
        return
    with tempfile.NamedTemporaryFile(mode='w', dir=path.parent, delete=False) as out:
        json.dump(state, out)
    os.replace(out.name, path)


def practice(cards, state, path=None):
    start = state['position']
    queue = list(range(start, len(cards))) if start < len(cards) else list(state['misses'])
    if not queue:
        print('Complete. Reset to start again.')
    for i in queue:
        card = cards[i]
        print(card['question'])
        action = input('Answer aloud. Enter to reveal, h for hint, q to pause: ').strip()
        if action == 'h':
            print(card['hint'])
            action = input('Enter to reveal or q to pause: ').strip()
        if action == 'q':
            return
        print(card['answer'], '—', card['source'])
        known = input('Correct? [y/N] ').strip().lower() == 'y'
        if known and i in state['misses']:
            state['misses'].remove(i)
        elif not known and i not in state['misses']:
            state['misses'].append(i)
        state['position'] = max(i+1, state['position'])
        save(state, path)
    if state['misses']:
        print('Review remaining:', len(state['misses']))
        if path is None:
            print('Missed cards:', [i+1 for i in state['misses']])


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('cards', type=Path)
    cli.add_argument('--progress', type=Path)
    cli.add_argument('--reset', action='store_true')
    args = cli.parse_args()
    cards, state = load(args.cards, args.progress)
    if args.reset:
        if not args.progress:
            cli.error('reset requires --progress')
        state.update(position=0, misses=[])
        save(state, args.progress)
    else:
        practice(cards, state, args.progress)
