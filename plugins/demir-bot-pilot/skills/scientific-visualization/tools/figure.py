"""Render audited proportions. Usage: figure.py counts.json NEW.svg"""
import json
import sys
import textwrap
from html import escape
from pathlib import Path


def render(data):
    totals = {}
    for group, hits, size in data['rows']:
        if not group.strip() or len(group) > 24 or type(size) != int or type(hits) != int or not 0 <= hits <= size or size == 0:
            raise ValueError('invalid label or counts')
        row = totals.setdefault(group, [0, 0])
        row[0] += hits
        row[1] += size
    if not totals or totals != data['reviewed_counts']:
        raise ValueError('check groups, labels and denominators against reviewed counts')
    title = data['measure']
    if not title.strip() or len(title) > 55:
        raise ValueError('provide a short measure')
    lines = textwrap.wrap(data['source'], 76)
    if not lines:
        raise ValueError('source required')
    height = 114 + len(totals)*54 + 20*len(lines)
    def text(x, y, value, size=16):
        return f'<text x="{x}" y="{y}" font-size="{size}">{escape(value)}</text>'
    elements = [f'<svg xmlns="http://www.w3.org/2000/svg" width="880" height="{height}" role="img" font-family="monospace" fill="#122638">',
                '<title>' + escape(title) + '</title>', '<rect width="100%" height="100%" fill="white"/>',
                text(20, 32, title, 22), text(270, 66, '0%'), text(600, 66, '100%')]
    labels = []
    for i, (group, (hits, size)) in enumerate(totals.items()):
        y = 82 + 54*i
        label = f'{hits/size:.1%} ({hits}/{size})'
        if len(label) > 21:
            raise ValueError('counts too wide for this template')
        labels.append(group + ' ' + label)
        elements.extend([text(20, y+20, group), f'<rect x="270" y="{y}" width="360" height="26" fill="#e1e9ee"/>',
                         f'<rect x="270" y="{y}" width="{360*hits/size:.4f}" height="26" fill="#126861"/>',
                         text(650, y+20, label)])
    elements.insert(2, '<desc>' + escape('. '.join(labels)) + '</desc>')
    elements.extend(text(20, height-22-20*i, line, 14) for i, line in enumerate(reversed(lines)))
    return '\n'.join(elements + ['</svg>'])


if __name__ == '__main__':
    svg = render(json.loads(Path(sys.argv[1]).read_text()))
    with Path(sys.argv[2]).open('x', encoding='utf-8') as out:
        out.write(svg)
