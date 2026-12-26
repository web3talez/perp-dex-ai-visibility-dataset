# Methodology

## Original collection

The published study describes 32 independent unbranded buyer questions, four in each of eight predefined categories: general discovery; volume and liquidity; fees and execution; market coverage; collateral and funding; trust and safety; newer exchanges and specialized use; and decision-making comparisons. The saved rows record OpenAI API model `gpt-6.1-sol`, web search, and one response per question on 7 November 2026. UTC and Lagos (+01:00) timestamps are preserved. This was not a direct consumer ChatGPT interface test. The model name is retained exactly as recorded; this release did not rerun the API or independently establish the historical backend model identity.

`responses` is one row per prompt/run. `citations` is one row per displayed URL annotation, including repeated URLs. `consulted_sources` is the original filename for search-discovered entries; it does not establish that a page was read, accepted or used. Do not join all three detail tables directly and then sum counts, because multiple citations and search entries per answer multiply rows.

## Labels and source annotations

The source analyst screened 126 exchange labels into four roles: explicit shortlist/pick, capability evidence example, market ranking answer, and comparison/infrastructure only. There are 80 explicit shortlist rows across 22 answers. Substantive features include 114 rows; they are broader than recommendations. `local_order` is the source label's local position, not a globally comparable recommendation rank. Keep market operators and parent infrastructure distinct.

The source annotation table groups citation domains by source class and owner. It retains original and normalized URLs. The historical normalizer lowercased hosts, removed leading `www.`, stripped trailing slashes and fragments, and removed `utm_*`, `ref`, `source`, `fbclid`, and `gclid` query parameters, then sorted the remaining parameters. This release preserves those normalized values rather than silently changing the equivalence rule. Source ownership does not validate the source's claims: claim-level verification is still marked pending where recorded.

## Joined evidence

The 6 November 2026 DefiLlama snapshot contains reported 30-day perpetual volume and open interest in USD for 12 venues. Eleven are marked comparable in the primary analysis. Drift remains in the data but is excluded from that comparison because adapter coverage was uncertain. Market and AI collection dates differ by one day. Preserve protocol/operator boundaries and source quality notes.

The later technical audit contains 23 homepage/documentation roots, 65 HTTP observations, 50 successful HTML observations and 2,068 hyperlink occurrences. It is shallow source-HTML sampling, not browser JavaScript rendering or OpenAI indexing telemetry. Some redirects were not followed. Sitemap counts can refer to child sitemap documents instead of pages. Marketing tables document 15 historical events across five venues and an 18-row source register; they do not establish causality.

## Release preparation on 26 December 2026

We downloaded the Prompt4 workbook plus Final Research and Combined Research archives linked in the publishing chat. Overlapping response, citation, annotation and screened recommendation CSVs match byte for byte across the two archives. Primary published CSVs come from those archives; the workbook was used to reconcile counts and later audit context. The original source archives and workbook remain outside the release because they contain editorial planning material and older unreconciled statuses.

All released table values are preserved except removal of `api_response_id` and `raw_file` from the response export. Those operational identifiers are unnecessary for reuse; the referenced raw API files are not shipped. No observations, dates, market numbers or recommendations were newly generated for this release. JSON mirrors are newly prepared format conversions. `docs/provenance.json` records each original member's checksum and removed fields. SHA256SUMS records checksums of release files.

Sources: [original published study](https://web3talez.com/research/how-to-set-up-your-perp-dex-for-ai-visibility); the original archive member names in `provenance.json`. Historical quality labels are retained as source annotations, not recertified as current facts.
