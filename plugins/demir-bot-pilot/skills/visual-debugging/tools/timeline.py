"""Find the first observed mismatch. Usage: timeline.py events.json"""
import json
import math
import sys
from pathlib import Path


def report(trace):
    previous, first, steps = -1, None, []
    for event in trace['events']:
        t = event['seconds']
        if type(t) not in (int, float) or not math.isfinite(t) or t < 0 or t <= previous:
            raise ValueError('require increasing source timestamps')
        if first is None:
            steps.append(event['action'])
            if event['observed'] != event['expected']:
                first = dict(previous_seconds=None if previous < 0 else previous,
                             first_visible_seconds=t, expected=event['expected'],
                             observed=event['observed'], steps=steps)
        previous = t
    return dict(build=trace['build'], device=trace['device'], start=trace['start'],
                mismatch=first, cause='unknown', independently_reproduced=False)


if __name__ == '__main__':
    print(json.dumps(report(json.loads(Path(sys.argv[1]).read_text())), indent=2))
