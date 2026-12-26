"""Recreate string-valued JSON arrays from the released CSVs, without changing CSVs."""
import csv, json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
for path in sorted((ROOT/'data').rglob('*.csv')):
    with path.open(encoding='utf-8',newline='') as f: rows=list(csv.DictReader(f))
    path.with_suffix('.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
    print(path.relative_to(ROOT),len(rows))
