# Limitations

- One batch on one date; 32 prompts and one response per prompt. No repeated-wave estimate, randomized control, causal attribution, or general population probability.
- API responses with web search are not direct measurements of consumer ChatGPT, Gemini, Perplexity or Google AI Overviews. Model and search behavior may change.
- Full answers may contain errors or outdated fees, market descriptions and third-party assertions. Fourteen citation annotations explicitly call for enhanced verification; all 182 claim-level annotations remain pending source-by-claim inspection. Dataset publication does not certify cited claims.
- A URL surfacing in search does not prove reading or use. Citations, mentions, substantive examples and actual shortlists must be counted separately. Repeated URLs are intentional citation occurrences.
- Source ownership and normalization are analyst classifications. A normalized URL is not proof that two pages had identical content.
- Reported trading volume is sensitive to incentives, adapters, venue selection and protocol/operator overlap. The snapshot precedes AI collection by one day. Drift is retained but excluded from the primary 11-venue comparison.
- Sampled HTTP results are historical retriever observations, including errors and unfollowed redirects. They cannot establish current site health, complete site coverage, JavaScript rendering, index status or what OpenAI fetched. Missing values and failed checks are not healthy zeroes.
- 2,068 link occurrences include repeated links; they reduce to 1,149 distinct (DEX, source page, target URL) tuples. Counts of these grains differ intentionally.
- Historical campaign/source verification labels are inherited from the source. No causal marketing effect was measured. Literal term matches are not identified recommendation reasons.
- The source workbook's Website Audit tab retains earlier NOT RUN statuses, while later technical tabs document completed sampling. The early Combined Research metrics file lists only two no-recommendation prompts; the screened explicit-shortlist definition gives ten. This release uses the later detailed tables and explicit definitions.
- Original API JSON envelopes, complete collection code/settings, seed, every HTTP response body and a validated original notebook are not included. The released tables support reproduction of counts and figures, not exact historical API replay or a full recrawl.
- CSV fields and JSON mirrors use strings, including numeric and Boolean-looking values. Empty strings mean missing/inapplicable. Cast explicitly; do not convert blanks to zero automatically.
