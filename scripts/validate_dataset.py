"""Validate released values and joins offline; no historical API calls are rerun."""
import csv, json, hashlib, collections, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def read(name):
    with (ROOT/name).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
r=read('data/raw/responses.csv');c=read('data/raw/citations.csv');s=read('data/raw/consulted_sources.csv')
a=read('data/processed/citations_annotated.csv');m=read('data/processed/audited_recommendations.csv')
h=read('data/processed/http_page_audit.csv');v=read('data/processed/market_vs_chatgpt.csv')
e=read('data/processed/internal_link_edges.csv')
assert len(r)==32 and len({(x['run_id'],x['prompt_id']) for x in r})==32
assert len({x['category'] for x in r})==8
assert all(n==4 for n in collections.Counter(x['category'] for x in r).values())
parents={(x['run_id'],x['prompt_id']) for x in r}
for rows in [c,s,m,a]: assert all((x['run_id'],x['prompt_id']) in parents for x in rows)
assert len(c)==len(a)==182 and len(s)==1845 and len(m)==126
assert len({(x['run_id'],x['prompt_id'],x['citation_number']) for x in c})==len(c)
assert len({(x['run_id'],x['prompt_id'],x['source_number']) for x in s})==len(s)
assert len({(x['run_id'],x['prompt_id'],x['dex_name']) for x in m})==len(m)
assert len({x['url'] for x in c})==111 and len({x['normalized_url'] for x in a})==104
assert sum(x['source_category']=='First-party website or docs' for x in a)==124
assert sum(x['explicit_shortlist']=='True' for x in m)==80
assert len({x['prompt_id'] for x in m if x['explicit_shortlist']=='True'})==22
assert len(v)==12 and sum(x['comparable_in_primary']=='True' for x in v)==11
assert len(h)==65 and len(e)==2068
assert len({(x['dex'],x['source_page'],x['target_url']) for x in e})==1149
assert len(read('data/processed/robots_audit.csv'))==23
for x in r:
    key=(x['run_id'],x['prompt_id'])
    assert int(x['displayed_citation_count'])==sum((y['run_id'],y['prompt_id'])==key for y in c)
    assert int(x['consulted_url_count'])==sum((y['run_id'],y['prompt_id'])==key for y in s)
for p in (ROOT/'data').rglob('*.csv'):
    rows=read(str(p.relative_to(ROOT)))
    assert rows==json.loads(p.with_suffix('.json').read_text()),p
credential_pattern=re.compile(r'(?:ASIA|AKIA)[A-Z0-9]{16}|X-Amz-(?:Credential|Security-Token|Signature)(?:=|%3D)', re.I)
for path in (ROOT/'data').rglob('*'):
    if path.is_file():
        assert not credential_pattern.search(path.read_text()), 'Credential material in '+str(path.relative_to(ROOT))
for line in (ROOT/'SHA256SUMS').read_text().splitlines():
    digest,path=line.split('  ',1)
    assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==digest,path
print('PASS: headline counts, prompt/citation/search keys, referential joins, per-answer count reconciliation, CSV/JSON equality and all manifest checksums.')
