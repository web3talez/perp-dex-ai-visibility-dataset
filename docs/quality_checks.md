# Release quality checks

Checks are reproducible with `python3 scripts/validate_dataset.py`. Validation covers the released tables, not truth of every source claim or a new API experiment.

- Reconciled 32 unique run/prompt keys, eight categories with four questions each, 182 citations, 111 exact URL strings, 104 historical normalized pages, 1,845 search entries and 126 screened labels.
- Reconciled citation/search totals against every response row; checked unique citation, search-entry and exchange-label keys; all child prompt/run keys resolve to responses.
- Recomputed 80 explicit picks across 22 prompts, 124 first-party citations, 12 market rows with 11 primary-comparison flags, 65 HTTP observations and 23 robots roots.
- Preserved all 2,068 hyperlink occurrences, including repeated navigation; distinct exchange/source/target tuples total 1,149.
- Overlapping response, citation, annotated citation and screened recommendation exports match byte for byte across the Final and Combined source archives.
- Every published CSV is exactly mirrored as a string-valued JSON array. Every data column is listed with meaning, grain and empty-cell count in the dictionary. File checksums are in SHA256SUMS.
- Scanned released text for credential patterns and private paths/contact fields; reviewed research annotations and omitted editorial planning files. Removed API response IDs and raw-file references from response tables. Original source archives, workbook, drafts and private operational files are not shipped.

Known differences: the older Combined metrics summary identified only two no-recommendation answers; detailed explicit-shortlist labels identify ten. The workbook preserves earlier NOT RUN notes alongside later completed technical sampling. These are documented rather than represented as new verification. Source claims and historical confidence labels remain subject to the limitations file.

## Security sanitization — 2026-12-26

Removed the query string from one third-party Substack S3 presigned URL in both consulted-source formats. Its URL validity window ended on 28 May 2026 at 05:20:52 UTC. The source host and object path remain; no rows or research observations were removed. Validation now rejects AWS access key identifiers and signed credential/token/signature query parameters in released data.
