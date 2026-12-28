"""Joins examples/*.json and rules.json into examples.json for index.html: python3 build.py"""
import json
from pathlib import Path
here = Path(__file__).parent
read = lambda p: json.loads(p.read_text(encoding='utf8'))
examples = sorted((read(p) for p in here.glob('examples/*.json')), key=lambda x: (sum(x['scores'].values()), x['id']))
out = {'rules': read(here / 'rules.json'), 'examples': examples}
(here / 'examples.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf8')
print(len(examples), 'examples')
