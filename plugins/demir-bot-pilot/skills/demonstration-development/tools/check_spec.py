"""Validate a demo-derived state flow. Usage: check_spec.py flow.json"""
import json
import math
import sys
from pathlib import Path


def validate(spec):
    ids, seen = set(), set()
    for item in spec['requirements']:
        key = item['id']
        if not key or key in ids:
            raise ValueError('missing or duplicate ID')
        ids.add(key)
        segment = spec['segments'][item['source']]
        a, b = segment['range']
        if not (math.isfinite(a) and math.isfinite(b) and 0 <= a < b):
            raise ValueError(key + ': invalid time range')
        if segment['kind'] != 'desired' and not item.get('approved_exception'):
            raise ValueError(key + ': unsupported inference')
        for field in ('from', 'action', 'success', 'failure', 'alternative'):
            if not isinstance(item.get(field), str) or not item[field].strip():
                raise ValueError(key + ': missing ' + field)
        transition = item['from'], item['action']
        if transition in seen:
            raise ValueError(key + ': ambiguous transition')
        seen.add(transition)
    if not ids:
        raise ValueError('empty specification')
    return sorted(ids)


if __name__ == '__main__':
    print(json.dumps(validate(json.loads(Path(sys.argv[1]).read_text()))))
