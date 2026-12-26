# Data dictionary

All CSV columns and JSON cell values are stored as strings. Empty strings represent missing or inapplicable source values. True/False and yes/no are literal source labels; do not use bool(string) in Python. Numeric-looking fields must be cast explicitly. Historical quality labels are source assertions. See methodology for joins and count definitions.

## `data/raw/responses.csv`
Grain: one saved answer per run and prompt. Rows: 32. JSON mirror: `data/raw/responses.json`.
| Column | Meaning / unit | Empty rows |
|---|---|---:|
| `run_id` | Historical batch identifier; all observations belong to one wave. | 0 |
| `prompt_id` | Question identifier P01–P32; join to responses within run_id. | 0 |
| `category` | Predefined buyer-question category. | 0 |
| `prompt` | Exact question text. | 0 |
| `timestamp_utc` | Recorded answer timestamp in ISO 8601 UTC. | 0 |
| `timestamp_lagos` | Same recorded timestamp with Lagos +01:00 offset. | 0 |
| `model` | Model identifier recorded in the source export. | 0 |
| `search_call_count` | Recorded web-search tool-call count for the answer. | 0 |
| `displayed_citation_count` | Displayed URL annotation occurrences for the answer. | 0 |
| `consulted_url_count` | Recorded search-discovered entry count; not confirmed page reads. | 0 |
| `answer` | Complete saved AI answer text; source assertions may be inaccurate. | 0 |
## `data/raw/citations.csv`
Grain: one displayed URL annotation per run, prompt and citation number. Rows: 182. JSON mirror: `data/raw/citations.json`.
| Column | Meaning / unit | Empty rows |
|---|---|---:|
| `run_id` | Historical batch identifier; all observations belong to one wave. | 0 |
| `prompt_id` | Question identifier P01–P32; join to responses within run_id. | 0 |
| `category` | Predefined buyer-question category. | 0 |
| `prompt` | Exact question text. | 0 |
| `timestamp_utc` | Recorded answer timestamp in ISO 8601 UTC. | 0 |
| `timestamp_lagos` | Same recorded timestamp with Lagos +01:00 offset. | 0 |
| `model` | Model identifier recorded in the source export. | 0 |
| `citation_number` | Citation occurrence ordinal within an answer. | 0 |
| `url` | Recorded source URL, preserving query strings. | 0 |
| `domain` | Host recorded for the source URL. | 0 |
| `title` | Recorded page or search-result title. | 8 |
| `start_index` | Source annotation start character offset in answer text. | 0 |
| `end_index` | Source annotation end character offset in answer text. | 0 |
## `data/raw/consulted_sources.csv`
Grain: one search-discovered entry per run, prompt and source number; repeated URLs retained. Rows: 1845. JSON mirror: `data/raw/consulted_sources.json`.
| Column | Meaning / unit | Empty rows |
|---|---|---:|
| `run_id` | Historical batch identifier; all observations belong to one wave. | 0 |
| `prompt_id` | Question identifier P01–P32; join to responses within run_id. | 0 |
| `category` | Predefined buyer-question category. | 0 |
| `prompt` | Exact question text. | 0 |
| `timestamp_utc` | Recorded answer timestamp in ISO 8601 UTC. | 0 |
| `timestamp_lagos` | Same recorded timestamp with Lagos +01:00 offset. | 0 |
| `model` | Model identifier recorded in the source export. | 0 |
| `source_number` | Search-entry ordinal within an answer. | 0 |
| `url` | Recorded source URL, preserving query strings. | 0 |
| `domain` | Host recorded for the source URL. | 0 |
| `title` | Recorded page or search-result title. | 1845 |
| `source_type` | Historical source type classification. | 0 |
| `search_action` | Recorded search action associated with the entry. | 0 |
## `data/processed/audited_recommendations.csv`
Grain: one analyst-screened exchange mention per run, prompt and exchange. Rows: 126. JSON mirror: `data/processed/audited_recommendations.json`.
| Column | Meaning / unit | Empty rows |
|---|---|---:|
| `run_id` | Historical batch identifier; all observations belong to one wave. | 0 |
| `prompt_id` | Question identifier P01–P32; join to responses within run_id. | 0 |
| `category` | Predefined buyer-question category. | 0 |
| `dex_name` | Screened exchange/protocol label. | 0 |
| `local_order` | Local order in the original label export, not necessarily an explicit recommendation rank. | 0 |
| `audit_role` | Screened role: explicit_shortlist_or_pick, capability_evidence_example, market_ranking_answer or comparison_or_infrastructure_only. | 0 |
| `substantive_feature` | True if substantive option, ranking or evidence example; broader than explicit picks. | 0 |
| `explicit_shortlist` | True for an actual trading pick or shortlist entry. | 0 |
| `evidence_quote` | Source answer excerpt supporting the analyst label. | 0 |
| `reason` | Source analyst explanation of label. | 0 |
| `note` | Historical interpretive note. | 93 |
| `original_label_needs_review` | Original label review flag retained from analyst screening. | 0 |
| `review_state` | Historical label review state, not a new release certification. | 0 |
## `data/processed/citations_annotated.csv`
Grain: one analyst-annotated displayed citation. Rows: 182. JSON mirror: `data/processed/citations_annotated.json`.
| Column | Meaning / unit | Empty rows |
|---|---|---:|
| `run_id` | Historical batch identifier; all observations belong to one wave. | 0 |
| `prompt_id` | Question identifier P01–P32; join to responses within run_id. | 0 |
| `category` | Predefined buyer-question category. | 0 |
| `citation_number` | Citation occurrence ordinal within an answer. | 0 |
| `citation_url` | Original displayed citation URL before normalization. | 0 |
| `normalized_url` | Historical canonicalization for deduplicating citation page URLs; not verified site canonical. | 0 |
| `domain` | Host recorded for the source URL. | 0 |
| `source_title` | Recorded title for the cited source. | 8 |
| `source_category` | Historical ownership/source class used for citation aggregation. | 0 |
| `source_owner_when_direct` | Exchange owner when the cited source is classified first-party; blank otherwise. | 58 |
| `page_type_candidate` | Provisional topic/function classification of cited page. | 0 |
| `claim_verified` | Claim-level verification state; pending means not source-by-claim verified. | 0 |
| `risk_note` | Historical source-quality warning. | 168 |
## `data/processed/http_page_audit.csv`
Grain: one sampled HTTP URL observation. Rows: 65. JSON mirror: `data/processed/http_page_audit.json`.
| Column | Meaning / unit | Empty rows |
|---|---|---:|
| `dex` | Exchange or protocol name recorded in the source. | 0 |
| `root` | Homepage/documentation root used in historical crawl sampling. | 0 |
| `url` | Recorded source URL, preserving query strings. | 0 |
| `depth` | Recorded crawl depth from seed. | 0 |
| `robots_status` | HTTP or descriptive result for the robots.txt probe. | 0 |
| `allowed_by_robots` | Historical audit-bot robots permission flag. | 0 |
| `http_status` | Recorded HTTP response status, possibly a descriptive failure. | 0 |
| `final_url` | Recorded final URL, subject to limited redirect handling. | 0 |
| `redirected` | Recorded redirect flag; unfollowed HTTP redirects can remain. | 0 |
| `content_type` | Recorded response MIME type. | 1 |
| `x_robots_tag` | Recorded HTTP X-Robots-Tag directive. | 64 |
| `title` | Recorded page or search-result title. | 15 |
| `h1` | Extracted first-level heading text. | 29 |
| `description` | Extracted HTML description metadata. | 29 |
| `canonical` | Extracted declared canonical URL; not externally validated. | 33 |
| `meta_robots` | Extracted page-level robots directives. | 41 |
| `jsonld_count` | Count of JSON-LD script blocks detected. | 15 |
| `source_html_visible_text_chars` | Count of visible text characters extracted from source HTML, without JS rendering. | 15 |
| `html_links_count` | Number of hyperlinks extracted from sampled source HTML. | 15 |
| `error` | Recorded retrieval/parsing error; blank does not alone establish success. | 65 |
## `data/processed/internal_link_edges.csv`
Grain: one hyperlink occurrence, repeated navigation retained. Rows: 2068. JSON mirror: `data/processed/internal_link_edges.json`.
| Column | Meaning / unit | Empty rows |
|---|---|---:|
| `dex` | Exchange or protocol name recorded in the source. | 0 |
| `source_page` | Page on which the hyperlink occurrence was observed. | 0 |
| `target_url` | Resolved hyperlink target. | 0 |
| `same_host` | Whether the source and target hosts match under historical crawler rules. | 0 |
## `data/processed/market_vs_chatgpt.csv`
Grain: one exchange with joined market and AI observations. Rows: 12. JSON mirror: `data/processed/market_vs_chatgpt.json`.
| Column | Meaning / unit | Empty rows |
|---|---|---:|
| `dex` | Exchange or protocol name recorded in the source. | 0 |
| `market_snapshot_date_utc` | Market snapshot date in UTC. | 0 |
| `ai_test_date` | Date of AI answer collection. | 0 |
| `reported_volume_30d_usd` | Reported 30-day perpetual volume in USD; source-defined snapshot coverage. | 0 |
| `open_interest_usd` | Reported outstanding perpetual open interest in USD at the snapshot. | 0 |
| `substantive_appearances_32` | Substantive answer appearances within 32 questions. | 0 |
| `explicit_shortlist_32` | Direct pick/shortlist count within 32 questions. | 0 |
| `first_party_citation_occurrences` | Displayed citation occurrences attributed to this venue’s owned sources. | 0 |
| `volume_rank_desc` | Descending source volume rank, with source tie rules retained. | 0 |
| `shortlist_rank_desc` | Descending source shortlist rank, with source tie rules retained. | 0 |
| `comparable_in_primary` | True for inclusion in the primary 11-venue market comparison; Drift False. | 0 |
| `source_url` | Public source supporting the row. | 0 |
| `data_quality_note` | Coverage, incentive, operator-boundary or other interpretation warning. | 0 |
## `data/processed/prompt4_campaign_timeline.csv`
Grain: one dated historical marketing/product event. Rows: 15. JSON mirror: `data/processed/prompt4_campaign_timeline.json`.
| Column | Meaning / unit | Empty rows |
|---|---|---:|
| `dex` | Exchange or protocol name recorded in the source. | 0 |
| `event_date` | Historical campaign/product event date as recorded. | 0 |
| `event_type` | Historical event category. | 0 |
| `proposed_marketing_mechanism` | Hypothesized marketing mechanism; not experimentally validated. | 0 |
| `verified_observation` | Statement recorded as supported in the original source register. | 0 |
| `source_id` | Campaign/context source identifier SRCxx, join to source register. | 0 |
| `source_url` | Public source supporting the row. | 0 |
| `direct_citation_in_chatgpt_sample` | Whether the event URL was a displayed citation in the saved sample. | 0 |
| `confidence` | Source researcher verification label; not a probability and not reverified at release. | 0 |
| `publication_limit` | Historical caveat on publishing or interpreting the observation. | 0 |
## `data/processed/prompt4_case_citation_inventory.csv`
Grain: one citation occurrence for the five selected case-study exchanges. Rows: 69. JSON mirror: `data/processed/prompt4_case_citation_inventory.json`.
| Column | Meaning / unit | Empty rows |
|---|---|---:|
| `dex` | Exchange or protocol name recorded in the source. | 0 |
| `prompt_id` | Question identifier P01–P32; join to responses within run_id. | 0 |
| `cited_url` | Displayed citation URL selected for the five-exchange inventory. | 0 |
| `page_category` | Historical topical category of cited page. | 0 |
| `citation_number` | Citation occurrence ordinal within an answer. | 0 |
| `direct_campaign_page` | Whether citation directly targets a campaign announcement. | 0 |
| `verification_status` | Historical evidence inspection state. | 0 |
## `data/processed/prompt4_market_ai_linkage.csv`
Grain: one selected exchange case study. Rows: 5. JSON mirror: `data/processed/prompt4_market_ai_linkage.json`.
| Column | Meaning / unit | Empty rows |
|---|---|---:|
| `dex` | Exchange or protocol name recorded in the source. | 0 |
| `chatgpt_sample_date` | Historical AI collection date. | 0 |
| `prompt_count` | Number of questions in the fixed sample. | 0 |
| `substantive_appearances` | Number of substantive answer appearances, broader than direct picks. | 0 |
| `explicit_picks_or_shortlists` | Number of explicit pick/shortlist rows for the exchange. | 0 |
| `first_party_citation_occurrences` | Displayed citation occurrences attributed to this venue’s owned sources. | 0 |
| `first_party_distinct_urls` | Distinct owned-source URLs under source table normalization. | 0 |
| `observed_top_first_party_url` | Most cited owned-source URL for the selected venue. | 0 |
| `observed_top_first_party_citation_count` | Citation occurrences for that top owned-source page. | 0 |
| `dated_marketing_events_verified` | Number of event rows marked verified historically for the venue. | 0 |
| `marketing_event_pages_directly_cited` | Number of reviewed event pages appearing as displayed citations. | 0 |
| `reported_30d_volume_usd` | Reported 30-day perpetual volume in USD for the case-study venue. | 0 |
| `volume_snapshot_date` | Historical market collection date. | 0 |
| `research_limit` | Source-recorded study interpretation limitation. | 0 |
## `data/processed/prompt4_response_language.csv`
Grain: one literal term search across 32 answers. Rows: 11. JSON mirror: `data/processed/prompt4_response_language.json`.
| Column | Meaning / unit | Empty rows |
|---|---|---:|
| `term` | Literal case-insensitive substring tested against saved answers. | 0 |
| `responses_mentioning` | Count of responses containing literal term, not inferred reasons. | 0 |
| `denominator` | Number of sampled responses used for the term count. | 0 |
| `prompt_ids` | Comma-separated list of prompt IDs matching the row condition. | 2 |
| `method` | Historical method text defining the row measurement. | 0 |
## `data/processed/prompt4_source_register.csv`
Grain: one historical campaign/context source. Rows: 18. JSON mirror: `data/processed/prompt4_source_register.json`.
| Column | Meaning / unit | Empty rows |
|---|---|---:|
| `source_id` | Campaign/context source identifier SRCxx, join to source register. | 0 |
| `exchange` | Exchange/protocol name attached to source. | 0 |
| `source_type` | Historical source type classification. | 0 |
| `publication_or_event_date` | Recorded source publication or event date. | 0 |
| `topic` | Subject covered by the registered source. | 0 |
| `url` | Recorded source URL, preserving query strings. | 0 |
| `verified_statement` | Statement marked supported by the original analyst; not release-day recertification. | 0 |
| `provenance` | Historical primary/independent source descriptor. | 0 |
| `directly_cited_in_32_responses` | Whether this registered URL was directly cited in the 32 saved answers. | 0 |
## `data/processed/robots_audit.csv`
Grain: one sampled homepage/documentation root policy. Rows: 23. JSON mirror: `data/processed/robots_audit.json`.
| Column | Meaning / unit | Empty rows |
|---|---|---:|
| `dex` | Exchange or protocol name recorded in the source. | 0 |
| `root` | Homepage/documentation root used in historical crawl sampling. | 0 |
| `seed` | Entry URL used to interpret root robots policy. | 0 |
| `robots_status` | HTTP or descriptive result for the robots.txt probe. | 0 |
| `our_audit_bot_allowed` | Historical parser conclusion for the audit bot at sampled seed. | 0 |
| `gptbot_allowed` | Historical robots parser conclusion for GPTBot at sampled seed. | 0 |
| `oai_searchbot_allowed` | Historical robots parser conclusion for OAI-SearchBot at sampled seed; not proof of indexing. | 0 |
| `sitemap_directives` | Sitemap directives found in robots.txt. | 7 |
## `data/processed/sitemaps_audit.csv`
Grain: one probed sitemap endpoint. Rows: 50. JSON mirror: `data/processed/sitemaps_audit.json`.
| Column | Meaning / unit | Empty rows |
|---|---|---:|
| `dex` | Exchange or protocol name recorded in the source. | 0 |
| `root` | Homepage/documentation root used in historical crawl sampling. | 0 |
| `sitemap_url` | Probed sitemap endpoint. | 0 |
| `http_status` | Recorded HTTP response status, possibly a descriptive failure. | 1 |
| `url_count` | Parsed sitemap loc count; may count child sitemaps rather than pages. | 30 |
| `first_200_urls` | Pipe-separated sample of up to 200 parsed sitemap locations. | 30 |
| `error` | Recorded retrieval/parsing error; blank does not alone establish success. | 49 |
## `data/processed/volume_snapshot_nov06.csv`
Grain: one exchange in the November 6 market snapshot. Rows: 12. JSON mirror: `data/processed/volume_snapshot_nov06.json`.
| Column | Meaning / unit | Empty rows |
|---|---|---:|
| `dex` | Exchange or protocol name recorded in the source. | 0 |
| `date_utc` | Historical snapshot date, UTC. | 0 |
| `reported_volume_30d_usd` | Reported 30-day perpetual volume in USD; source-defined snapshot coverage. | 0 |
| `open_interest_usd` | Reported outstanding perpetual open interest in USD at the snapshot. | 0 |
| `source_url` | Public source supporting the row. | 0 |
| `data_quality_note` | Coverage, incentive, operator-boundary or other interpretation warning. | 0 |
## `data/processed/prompt_summary.csv`
Grain: one original prompt summary. Rows: 32. JSON mirror: `data/processed/prompt_summary.json`.
| Column | Meaning / unit | Empty rows |
|---|---|---:|
| `prompt_id` | Question identifier P01–P32; join to responses within run_id. | 0 |
| `category` | Predefined buyer-question category. | 0 |
| `question` | Exact question text. | 0 |
| `model` | Model identifier recorded in the source export. | 0 |
| `timestamp_lagos` | Same recorded timestamp with Lagos +01:00 offset. | 0 |
| `displayed_citation_occurrences` | Displayed citation annotation count within the prompt. | 0 |
| `unique_normalized_citation_pages` | Distinct normalized citation URLs within prompt. | 0 |
| `search_discovered_entries` | Search-result entry count including repeated URLs. | 0 |
| `search_discovered_unique_urls` | Distinct search-discovered URL strings in prompt. | 0 |
| `substantive_venues` | Number of substantive venue labels in prompt. | 0 |
| `explicit_shortlist_venues` | Number of explicit shortlist venue labels in prompt. | 0 |
| `content_role_note` | Source explanation of page roles for the prompt. | 25 |
## `data/processed/dex_visibility_scorecard.csv`
Grain: one exchange scorecard row. Rows: 18. JSON mirror: `data/processed/dex_visibility_scorecard.json`.
| Column | Meaning / unit | Empty rows |
|---|---|---:|
| `dex` | Exchange or protocol name recorded in the source. | 0 |
| `substantive_answer_count` | Number of responses with a substantive venue feature. | 0 |
| `explicit_shortlist_count` | Number of explicit shortlist/pick rows. | 0 |
| `total_name_candidate_mentions` | Earlier name candidate total, not a recommendation measure. | 0 |
| `official_source_citation_occurrences` | Displayed citations attributed to venue-owned sources. | 0 |
| `distinct_prompts_citing_owned_sources` | Distinct questions displaying a venue-owned source citation. | 0 |
| `not_endorsed_comparison_or_context` | Name appearances screened as comparison/context rather than recommendation. | 0 |
| `note` | Historical interpretive note. | 0 |
## `data/processed/verified_page_inventory.csv`
Grain: one analyst-noted public page finding. Rows: 30. JSON mirror: `data/processed/verified_page_inventory.json`.
| Column | Meaning / unit | Empty rows |
|---|---|---:|
| `dex` | Exchange or protocol name recorded in the source. | 0 |
| `finding` | Historical analyst observation about a public page. | 0 |
| `content_category` | Topic/function of the sampled page. | 0 |
| `source_url` | Public source supporting the row. | 0 |
| `verification_level` | Historical evidence scope or verification label. | 0 |
| `claim_type` | Type of source assertion, as classified by analyst. | 0 |
## `data/processed/additional_operators.csv`
Grain: one market-operator mention flagged for boundary interpretation. Rows: 5. JSON mirror: `data/processed/additional_operators.json`.
| Column | Meaning / unit | Empty rows |
|---|---|---:|
| `prompt_id` | Question identifier P01–P32; join to responses within run_id. | 0 |
| `name` | Name of additional market operator or interface. | 0 |
| `type` | Operator/infrastructure relationship category. | 0 |
| `note` | Historical interpretive note. | 0 |
