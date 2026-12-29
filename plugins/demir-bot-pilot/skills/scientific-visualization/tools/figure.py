"""Plot reviewed counts as bars, dots or an ordered line with optional Wilson intervals."""
import argparse
from html import escape
import json
from math import sqrt
from pathlib import Path
import textwrap
from xml.etree import ElementTree as ET


def wilson(hits, n):
    z = 1.959963984540054
    p = hits / n
    center = p + z*z/(2*n)
    radius = z * sqrt((p*(1-p)+z*z/(4*n))/n)
    scale = 1 + z*z/n
    return max(0,(center-radius)/scale), min(1,(center+radius)/scale)


def label(value, limit):
    if (not isinstance(value, str) or not value.strip() or len(value)>limit
            or any(not c.isprintable() for c in value)):
        raise ValueError('invalid or oversized figure text')
    return escape(value)


def aggregate(data):
    totals = {}
    for group, hits, size in data['rows']:
        label(group,24)
        if type(size)!=int or type(hits)!=int or not 0<=hits<=size or not 0<size<=999999:
            raise ValueError('invalid counts')
        pair = totals.setdefault(group,[0,0])
        pair[0] += hits
        pair[1] += size
    if not totals or totals!=data['reviewed_counts'] or any(n>999999 for _,n in totals.values()):
        raise ValueError('check groups, labels and denominators against reviewed counts')
    return totals


def render(data):
    totals = aggregate(data)
    kind = data.get('chart','bar')
    interval = data.get('interval','none')
    if kind not in ('bar','dot','line') or interval not in ('none','wilson95'):
        raise ValueError('unknown chart or interval')
    if interval!='none' and data.get('independent_binomial') is not True:
        raise ValueError('Wilson intervals require confirmed independent binomial observations')
    order = data.get('order',list(totals))
    if len(order)!=len(totals) or set(order)!=set(totals):
        raise ValueError('supply each group exactly once')
    if kind=='line' and ('order' not in data or len(order)<2):
        raise ValueError('a line requires at least two explicitly ordered groups')
    title = label(data['measure'],55)
    label(data['source'],400)
    source = textwrap.wrap(data['source'],86)
    height = 153 + len(order)*62 + len(source)*20
    def text(x,y,s,size=15,fill='#143147',anchor='start'):
        return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{fill}">{s}</text>'
    note = '95% Wilson intervals · Independent binomial observations' if interval!='none' else 'Descriptive proportions · No uncertainty intervals'
    labels, points, marks = [], [], []
    def scale(p):
        return round(280+400*p,3)
    for i,group in enumerate(order):
        hits,n = totals[group]
        y,x = 128+62*i,scale(hits/n)
        value = f'{hits/n:.1%} ({hits}/{n})'
        group = escape(group)
        points.append(f'{x},{y}')
        marks.append(text(24,y+5,group))
        if kind=='bar':
            marks.append(f'<rect x="280" y="{y-11}" width="{x-280:.3f}" height="22" rx="2" fill="#08716a"/>')
        detail = ''
        if interval=='wilson95':
            lo,hi = wilson(hits,n)
            a,b = scale(lo),scale(hi)
            detail = f'{lo:.1%} – {hi:.1%}'
            marks += [f'<path d="M {a} {y} H {b} M {a} {y-6} v12 M {b} {y-6} v12" stroke="{c}" stroke-width="{w}"/>' for c,w in [('#ffffff',5),('#132f46',2)]]
            marks.append(text(710,y+21,detail,13))
        marks.extend([f'<circle cx="{x}" cy="{y}" r="6" fill="#074f50" stroke="white" stroke-width="2"/>',
                      text(710,y+3,value)])
        labels.append(f'{group} {value} {detail}'.strip())
    image = [f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="{height}" viewBox="0 0 960 {height}" role="img" aria-labelledby="title description" font-family="monospace">',
             f'<title id="title">{title}</title>', '<desc id="description">'+'. '.join(labels)+'</desc>',
             '<rect width="100%" height="100%" fill="white"/>',text(24,34,title,22),text(24,60,note,14)]
    for tick in range(0,101,25):
        x=scale(tick/100)
        image += [text(x,94,str(tick)+'%',14,anchor='middle'),
                  f'<path d="M {x} 104 v{len(order)*62}" stroke="#cddbe0" stroke-dasharray="3 4"/>']
    if kind=='line':
        image.append('<polyline points="'+' '.join(points)+'" fill="none" stroke="#08716a" stroke-width="3"/>')
    image.extend(marks)
    image.extend(text(24,132+62*len(order)+20*i,escape(s),14) for i,s in enumerate(source))
    return '\n'.join(image+['</svg>'])


def audit(data, path):
    # Compare parsed export with a regenerated reference, including axes and viewBox.
    def signature(e):
        return (e.tag, sorted(e.attrib.items()),(e.text or '').strip(),(e.tail or '').strip(),
                tuple(signature(child) for child in e))
    actual=ET.parse(path).getroot()
    if signature(actual)!=signature(ET.fromstring(render(data))):
        raise ValueError('export differs from source counts, geometry, labels or canvas')
    return list(actual)[1].text


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('counts',type=Path)
    cli.add_argument('svg',type=Path)
    cli.add_argument('--check',action='store_true',help='Inspect an existing export')
    args=cli.parse_args()
    data=json.loads(args.counts.read_text())
    if not args.check:
        svg=render(data)
        with args.svg.open('x',encoding='utf-8') as out:
            out.write(svg)
    print(audit(data,args.svg))
