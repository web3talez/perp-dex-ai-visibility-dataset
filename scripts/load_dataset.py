"""Load the public dataset without network access or an API key."""
import csv, json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
with (ROOT/'data/raw/responses.csv').open(encoding='utf-8',newline='') as f:
    responses=list(csv.DictReader(f))
citations=json.loads((ROOT/'data/raw/citations.json').read_text())
print(f"{len(responses)} saved answers and {len(citations)} displayed citations")
print(responses[0]['prompt_id'], responses[0]['prompt'])
