"""Compare a 10 m suggestion with the same answers at 20 m. Synthetic cases only.
Run with Python and Shapely. Reads bundled OSM geometry without changing other tests.
"""
import csv
import json
import math
from collections import Counter
from pathlib import Path

from shapely.geometry import LineString, Point

HERE = Path(__file__).resolve().parent


def xy(lon, lat):
    return (float(lon) - 77.623) * 108380, (float(lat) - 12.918) * 111195


def load():
    features = json.loads((HERE.parent / 'Silk_Board.geojson').read_text(encoding='utf8'))['features']
    lines, attrs = {}, {}
    for feature in features:
        tags = feature['properties']
        if 'osm_way' not in tags:
            continue
        key = str(tags['osm_way'])
        lines[key] = LineString([xy(*p) for p in feature['geometry']['coordinates']])
        level = 'bridge' if tags.get('bridge') == 'yes' else (
            'ground' if 'bridge' not in tags and 'tunnel' not in tags else '')
        attrs[key] = level, tags.get('name', '').casefold().strip()
    return lines, attrs


def usable(ids, k, attrs):
    return 2 <= len({attrs[i][k] for i in ids} - {''}) <= 4


def keep(ids, k, answer, attrs):
    return [i for i in ids if not answer or not attrs[i][k] or attrs[i][k] == answer]


def order(ids, attrs):
    # Same guarded order as Red_Team. Never use the intended target to pick a prompt.
    if usable(ids, 1, attrs):
        changes = []
        for i in ids:
            sizes = [len(keep(ids, k, attrs[i][k], attrs)) if usable(ids, k, attrs)
                     else len(ids) for k in (0, 1)]
            changes.append(sizes[1] - sizes[0])
        if max(changes) <= 0 and min(changes) < 0:
            return [1, 0]
    return [0, 1]


def trial(near, wide, target, attrs, mode):
    remaining, alternatives = near, wide
    replies = []
    for k in order(near, attrs):
        if not usable(remaining, k, attrs):
            continue
        answer = attrs[target][k]
        if mode == 'unknown name' and k == 1:
            answer = ''
        if mode == 'reverse level' and k == 0:
            answer = {'bridge': 'ground', 'ground': 'bridge', '': ''}[answer]
        # A value that was never available on the smaller list is not a new reply.
        if answer not in {attrs[i][k] for i in remaining}:
            answer = ''
        replies.append((k, answer))
        remaining = keep(remaining, k, answer, attrs)
        alternatives = keep(alternatives, k, answer, attrs)
    assert set(remaining) <= set(alternatives)
    def score(ids):
        return 'open' if len(ids) != 1 else 'exact' if ids[0] == target else 'wrong'
    # A wider check may suppress a lone match but cannot make a new suggestion.
    before = score(remaining)
    after = before if len(remaining) == len(alternatives) == 1 else 'open'
    return before, after, len(replies)


def main():
    lines, attrs = load()
    with (HERE.parent / 'Crossings.csv').open(encoding='utf-8-sig') as inp:
        pairs = list(csv.DictReader(inp))
    totals = []
    for shift in (8, 18, 25):
        counts = {mode: Counter() for mode in ('ideal', 'unknown name', 'reverse level')}
        for pair in pairs:
            x, y = xy(pair['Longitude'], pair['Latitude'])
            local = {i: line for i, line in lines.items() if line.distance(Point(x, y)) <= shift + 20.1}
            for angle in range(0, 360, 45):
                a = math.radians(angle)
                pin = Point(x + shift * math.cos(a), y + shift * math.sin(a))
                distances = {i: line.distance(pin) for i, line in local.items()}
                near, wide = [[i for i, d in distances.items() if d <= r] for r in (10, 20)]
                for target in (pair['OSM A'], pair['OSM B']):
                    for mode, c in counts.items():
                        before, after, prompts = trial(near, wide, target, attrs, mode)
                        c['before ' + before] += 1
                        c['after ' + after] += 1
                        c['prompts'] += prompts
        for mode, c in counts.items():
            row = [shift, mode, c['prompts']] + [c[step + ' ' + label] for step in ('before', 'after')
                                                for label in ('exact', 'wrong', 'open')]
            assert sum(row[3:6]) == sum(row[6:]) == 720
            if mode == 'ideal' and shift in (8, 18):
                assert row[2:6] == {8: [765, 433, 0, 287], 18: [406, 157, 215, 348]}[shift]
            totals.append(row)
            print(row)
    with (HERE / 'Radius_Check.csv').open('w', newline='', encoding='utf8') as out:
        writer = csv.writer(out)
        writer.writerow(['shift_m', 'answer_condition', 'prompts_each_strategy', 'initial_exact',
                         'initial_wrong', 'initial_open', 'retained_exact', 'retained_wrong', 'final_open'])
        writer.writerows(totals)


if __name__ == '__main__':
    main()
