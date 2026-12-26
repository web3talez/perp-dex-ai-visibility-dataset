# Perp DEX AI Visibility Dataset

An open research dataset from [Web3talez](https://web3talez.com): how perpetual DEXs appeared in 32 AI search answers, which sources those answers cited, and how those observations compared with reported trading volume and sampled website accessibility.

**Version 1.0.0 · AI sample: 7 November 2026 · Market snapshot: 6 November 2026 · Released: 26 December 2026**

[Read the original research](https://web3talez.com/research/how-to-set-up-your-perp-dex-for-ai-visibility) · [Methodology](docs/methodology.md) · [Data dictionary](docs/data_dictionary.md) · [Limitations](docs/limitations.md) · [Quality checks](docs/quality_checks.md)

![Web3talez perp DEX AI visibility research](visualisations/repository-cover.png)

## What is included

| Evidence | Records | Where to start |
|---|---:|---|
| Independent questions and complete answer text | 32, across eight categories | `data/raw/responses.csv` |
| Displayed citation occurrences | 182 | `data/raw/citations.csv` |
| Unique citation pages after source normalization | 104 (111 distinct original URLs) | `data/processed/citations_annotated.csv` |
| Search-discovered entries | 1,845 | `data/raw/consulted_sources.csv` |
| Screened exchange mentions | 126, including 80 explicit picks/shortlists | `data/processed/audited_recommendations.csv` |
| Market snapshot | 12 venues; 11 in the primary comparison | `data/processed/market_vs_chatgpt.csv` |
| Sampled HTTP observations | 65 across 23 roots and 12 exchanges | `data/processed/http_page_audit.csv` |
| Hyperlink occurrences | 2,068; repeated links retained | `data/processed/internal_link_edges.csv` |
| Dated campaign observations | 15 across five exchanges | `data/processed/prompt4_campaign_timeline.csv` |

Every CSV has a matching JSON array. JSON cell values remain strings to preserve CSV content exactly; blank strings mean missing or inapplicable, not zero. See the data dictionary for types and units.

## What the study found

Hyperliquid appeared on 16 explicit shortlists, Lighter on 10 and dYdX on nine. Official exchange websites and documentation supplied 124 of the 182 displayed citation occurrences (68.1%). Recommendations changed with the question: specialist venues could appear for specific markets or trading needs.

These are different outcomes. A search result is not a displayed citation; a citation or factual mention is not necessarily a trading recommendation. This is one response per question from one date, not a measure of consumer ChatGPT recommendation probability or a causal test of what drives AI visibility.

## Use the data

Download the repository using **Code → Download ZIP**, unzip it, and open a CSV in your spreadsheet application. Researchers can run the included Python examples without an API key:

```sh
python3 scripts/load_dataset.py
python3 scripts/validate_dataset.py
python3 scripts/export_json.py
```

`validate_dataset.py` recomputes the headline counts, checks identifiers and joins, reconciles CSV/JSON pairs, and verifies file checksums. `export_json.py` regenerates the JSON mirrors. Existing charts and their adapted reproduction script are in `visualisations/` and `scripts/analysis_figures.py`:

```sh
python3 -m pip install -r scripts/requirements.txt
python3 scripts/analysis_figures.py
```

The collection runner and original API JSON envelopes are not distributed in this release. Full saved answer text, prompts, timestamps, citations and search entries are included. Rerunning today's model would be a new experiment, not an exact replay of the historical answers.

## Repository structure

```text
data/raw/          Saved answer, citation and search-entry tables
data/processed/    Analyst labels, annotations, joins and sampled audits
docs/              Method, every column, findings, limitations and provenance
scripts/           Loading, validation, JSON export and chart reproduction
visualisations/    Original research charts and Web3talez cover
notebooks/         Scope note; no original analysis notebook recovered
```

## Citation and reuse

Cite **Web3talez (2026), Perp DEX AI Visibility Dataset, version 1.0.0**, with [this repository](https://github.com/web3talez/perp-dex-ai-visibility-dataset) and the [original article](https://web3talez.com/research/how-to-set-up-your-perp-dex-for-ai-visibility). GitHub's citation menu uses `CITATION.cff`. No DOI has been assigned.

Web3talez's dataset compilation, annotations and documentation are released under **CC BY 4.0**. Scripts are under the **MIT License**; see [LICENSE](LICENSE) and [scripts/LICENSE](scripts/LICENSE). Third-party source material, brands and quotations retain their respective rights. The license does not grant rights Web3talez does not hold.

Historical market values and AI-generated statements are research evidence, not current product specifications or trading advice. [Report an error](https://github.com/web3talez/perp-dex-ai-visibility-dataset/issues) with the file, row identifier and supporting evidence.
