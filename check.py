"""Checks examples/*.json against the game's .txt tables: python3 check.py <excel folder>"""
import json, sys, os
from pathlib import Path
here = Path(__file__).parent
examples = [json.loads(p.read_text(encoding='utf8')) for p in sorted(here.glob('examples/*.json'))]
names = {f.lower(): f for f in os.listdir(sys.argv[1])}
bad = 0

def load(file):
    lines = open(os.path.join(sys.argv[1], names[file.lower() + '.txt']), encoding='latin1').read().splitlines()
    rows = [l.split('\t') for l in lines]
    return rows[0], rows[1:]

def fail(*a):
    global bad
    bad += 1
    print('BAD', *a)

for x in examples:
    if not (here / 'examples' / (x['id'] + '.json')).exists(): fail(x['id'], 'file name differs from id')
    for s in ('skill', 'work', 'effect', 'reach', 'risk'):
        if not 1 <= x['scores'].get(s, 0) <= 5: fail(x['id'], 'score', s)
    if not {'for', 'values_match', 'tested_in_game', 'note'} <= x.get('versions', {}).keys(): fail(x['id'], 'versions')
    for t in x['tables']:
        head, rows = load(t['file'])
        hit = [r for r in rows if r[head.index(t['key'])] == t['row'] and all(r[head.index(c)] == v for c, v in t.get('where', {}).items())]
        if len(hit) != (0 if t.get('new') else 1): fail(x['id'], t['file'], t['row'], 'rows found:', len(hit))
        if t.get('copy'):
            hit = [r for r in rows if r[head.index(t['key'])] == t['copy']]
            if len(hit) != 1: fail(x['id'], t['file'], t['copy'], 'rows to copy:', len(hit))
        for col, old, new in t['set']:
            if col not in head: fail(x['id'], t['file'], 'no column', col)
            elif hit and hit[0][head.index(col)] != old: fail(x['id'], col, 'is', hit[0][head.index(col)], 'not', old)
print(len(examples), 'examples,', bad, 'problems')
sys.exit(bad > 0)
