"""Audit descriptions without invoking skills. Usage: catalogue.py [SKILLS_ROOT]"""
import itertools
import json
import re
import sys
from pathlib import Path


def audit(root):
    descriptions, issues = {}, []
    for path in sorted(root.glob('*/SKILL.md')):
        data = path.read_text().split('---', 2)
        if len(data) != 3 or data[0].strip():
            raise ValueError('missing YAML in ' + path.parent.name)
        fields = dict(re.findall(r'^(name|description):[ \t]*(.+)$', data[1], re.M))
        name = fields['name'].strip('"\' ')
        desc = fields['description'].strip('"\' ')
        if name in descriptions or name != path.parent.name:
            issues.append('duplicate or mismatched name: ' + name)
        if len(desc) > 280:
            issues.append('review long trigger: ' + name)
        descriptions[name] = desc
    def words(value):
        return set(re.findall('[a-z]{4,}', value.lower()))
    for a, b in itertools.combinations(descriptions, 2):
        x, y = words(descriptions[a]), words(descriptions[b])
        if descriptions[a] == descriptions[b] or (x and y and len(x & y)/len(x | y) >= .45):
            issues.append('review overlap: ' + a + ' / ' + b)
    if not descriptions:
        raise ValueError('no skills')
    total = sum(len(v.encode()) for v in descriptions.values())
    return dict(count=len(descriptions), description_bytes=total, approximate_tokens=(total+3)//4,
                estimate='4 bytes per token heuristic, not usage', issues=issues)


if __name__ == '__main__':
    root = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[2]
    print(json.dumps(audit(root), indent=2))
