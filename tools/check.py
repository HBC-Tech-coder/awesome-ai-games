"""Check local metadata, navigation and link visibility without contacting sites."""
import csv
import json
import re
from collections import Counter
from pathlib import Path

root = Path(__file__).resolve().parents[1]
catalog = json.loads((root / 'data/catalog.json').read_text(encoding='utf-8'))
items = catalog['items']
entries = [(i['id'], l) for i in items for l in i['links']]
assert len({i['id'] for i in items}) == len(items)
assert all(i['section'] in catalog['groups'] and i['links'] for i in items)
assert all(l['url'].startswith('https://') for _,l in entries)
with (root / 'data/links.csv').open(encoding='utf-8-sig', newline='') as f:
    rows = list(csv.DictReader(f))
assert not any(v.lstrip()[:1] in ('=', '+', '-', '@', '＝', '＋', '－', '＠') for row in rows for v in row.values())
assert Counter((r['id'],r['type'],r['status'],r['url']) for r in rows) == Counter(
    (eid,l['type'],l['status'],l['url']) for eid,l in entries)
urls = {l['url'] for _,l in entries}
excluded = {l['url'] for _,l in entries if l['type']=='file' or l['status'] not in {'responded','listed'}}
linked = set()
for file in [root/'README.md',root/'CONTRIBUTING.md',root/'data/README.md',*(root/'lists').glob('*.md')]:
    body = file.read_text(encoding='utf-8')
    for url in re.findall(r'\]\(([^)]+)\)',body):
        if url.startswith('https://'):
            linked.add(url)
            continue
        path, _, anchor = url.partition('#')
        target = (file.parent/path).resolve() if path else file
        assert root in target.parents and target.is_file(), url
        if anchor:
            assert f'id="{anchor}"' in target.read_text(encoding='utf-8'), url
assert not linked.intersection(excluded)
assert not (urls - excluded - linked)
expected = {'https://ourart.ai/arcade/#/collection/'+i['id'] for i in items}
assert expected <= linked
print('OK',len(items),'entries,',len(rows),'links,',len(urls),'unique URLs')
