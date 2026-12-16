# Advanced empirical notebook — research design (planned)
 
**DE0823 Digital Discourse Studies · 16 December 2026**  
**Status:** design only; no data acquisition, empirical results, or model evaluation have been completed.  
**Proposed notebook:** `AI_Programming_Discourse_HackerNews_2026.ipynb`

## 1. Pedagogical purpose and relationship to the existing baseline

Keep the existing `Digital_Discourse_Final_Project_2026.ipynb` unchanged. The environmental responsibility demonstration is an approximate **8/10 (Very Good)** quality baseline for a project using supplied structured data with no substantial source acquisition or cleaning. It still performs basic data preparation and meaningful analysis. The advanced example illustrates independent acquisition, robust data handling, deeper interpretation and validation, not an automatic 9/10 or 10/10 grade. Follow Moodle/ORTUS for actual assessment rules.

## 2. Research questions and theoretical framing

**Working title:** From AI-assisted programming to autonomous agents: a computational discourse analysis of selected Hacker News discussions, 2024–2025.

**RQ1 (primary):** How does the framing of AI-assisted software development differ between selected 2024 and 2025 Hacker News thread cohorts?

- RQ2: Which terms and recurring expressions distinguish the periods, and how are they used in context?
- RQ3: How are productivity, reliability, professional expertise, economic consequences, autonomy and human oversight represented, and to whom is agency attributed?
- RQ4 (optional): How closely do rule-based or LLM-assisted annotations agree with an independently human-coded reference subset?

A directional expectation (not a result) is greater emphasis on agentic autonomy in the later cohort. Null, mixed and contradictory findings are legitimate. Define framing with Entman (1993, DOI 10.1111/j.1460-2466.1993.tb01304.x); draw on the humanities lectures for agency, evaluation, modality, genre, argumentation and online community discourse. Locate and cite relevant scholarship on AI programming and platform discourse before writing the literature review. Distinguish framing from topic, stance and polarity. Operationalize agency as explicit or implicit attribution of action; do not infer actual autonomy from rhetorical descriptions.

## 3. Acquisition pilot and sampling

- Sources: [Algolia HN Search API](https://hn.algolia.com/api) for discovery; [official HN API](https://github.com/HackerNews/API) for item retrieval and parent/child links.
- Pilot first: test query response schemas, pagination/coverage, item availability, HTML fields, deleted/dead flags, and practical rate/timeout behavior. Confirm terms, access and institutional ethics before collection. No assumption of permission to redistribute.
- Define thread cohorts by story creation timestamp (UTC): 2024-01-01 inclusive to 2025-01-01 exclusive; 2025-01-01 inclusive to 2026-01-01 exclusive. Analyze comments from the first 14 days after each story, allowing spillover across calendar years; label by **thread cohort** and retain actual comment timestamp. This avoids systematically truncating late-December threads.
- Candidate query family for the pilot: “AI coding”, “AI programming”, “coding assistant”, “Copilot”, “AI code generation”, “coding agent”. Use the same frozen query set, endpoint, inclusion rules and observation window for both cohorts. Query terms influence the resulting population; assess sensitivity to agent-specific terms and broad terms.
- Use date-bounded query windows, paginate, log returned counts, union and deduplicate story IDs. Where API page limits or result caps prevent full coverage, subdivide time windows, record unresolved truncation and do not claim a complete platform census.
- Screen titles and relevant thread context for substantive discussion of AI-assisted software development. Keep exclusion reason codes (irrelevant, non-English for chosen scope, duplicate, unavailable). Do not screen based on stance or whether a thread supports the hypothesis.
- Target 24 threads per year (6 per quarter), subject to pilot feasibility; select eligible stories using a fixed seed or stable hash within each stratum, not only top-ranked threads. Document actual strata counts, sampling probabilities where available, shortfalls and replacements. Exclude overlapping duplicate threads by ID; distinguish distinct discussions of the same URL.
- Traverse comments and replies via item IDs, using a visited set, bounded request budget, cache, timeout, capped exponential backoff and rate-conscious pacing. Preserve parent/thread relationships. Do not recover deleted content or bypass restrictions. Sample eligible comments deterministically after enumeration (up to 40 per thread; target <=1,920 comments). Log failures and incomplete threads; do not silently treat missing descendants as zero.
- Unit: comment for lexical/annotation analysis; thread for contextual interpretation and uncertainty. Scope: accessible, relevant, English-language comments in the selected cohorts, not all HN users or developers. Check language ambiguity and code-heavy/short comments; justify thresholds and audit a sample.

## 4. Data organization and acquisition issues

| Artifact | Contents |
|---|---|
| Local raw cache (not committed) | Retrieved JSON, status, timestamps, request parameters with no secrets |
| Local cleaned corpus (not committed by default) | Text and metadata, flags, parent IDs, derived token counts |
| Public manifest (reviewed) | Query rules, date windows, seed, counts, exclusions, versions, access instructions; IDs only if approved |
| Public aggregate outputs | Non-identifying tables/figures and methodology, subject to disclosure review |

Data dictionary: story_id, comment_id, parent_id, story_created_utc, comment_created_utc, cohort_year, thread_title (local), text_raw_html (local), text_clean (local), language, depth, is_deleted, is_dead, fetch_status, duplicate_group, has_code, has_quote, token_count, inclusion_status, exclusion_reason, annotation_source. Do not collect usernames or profiles when unnecessary. Keep raw and cleaned layers separate; do not commit raw comments, identifying titles/IDs, verbatim quotes, searchable concordances, API keys or identifiable annotation evidence by default. Assess whether data transfer to third-party model providers is permitted.

Demonstrate HTTP requests, `raise_for_status()`, JSON decoding, pagination, checkpoint/resume and structured error logging. Distinguish unavailable, empty, deleted, malformed and not fetched. Teach HTML parsing with BeautifulSoup on API comment HTML; an optional single permitted webpage comparison illustrates static scraping but is not essential and must honor access policies. No bypassing protections.

## 5. Cleaning and validation

1. Inspect JSON records and normalize into Pandas; retain stable IDs and original timestamps.
2. Validate schema, required fields and timestamps; account for unknown parent or story IDs, missing text, dead/deleted flags, empty comments.
3. Parse HTML with BeautifulSoup: preserve paragraph boundaries, decode entities once, detect blockquotes, inline code and preformatted code; compare examples before/after. Do not erase quoted text blindly: distinguish quoted material from the commenter’s own voice and report exclusions.
4. Normalize Unicode NFC and whitespace; preserve a display text with case/punctuation and a separate tokenized representation. Retain negation and pronouns for agency/modality; apply stopwords only for explicitly selected exploratory methods.
5. Deduplicate repeated IDs, flag exact text duplicates and near-duplicates; inspect whether genuine repetition should remain. Document URL/code handling and English-language decisions. Avoid stripping all punctuation/markup before discourse-sensitive analysis.
6. Produce a corpus-flow table from discovered stories through screened threads, fetched comments, exclusions and final sample, split by cohort and reason. Verify counts, ID uniqueness, parent links (where available), date windows, tokenization and denominators. Show actual problematic examples locally, using synthetic substitutes in public tests.

## 6. Analysis and reporting plan

| Question | Evidence and output | Interpretation/validation |
|---|---|---|
| RQ1 corpus context | Thread and comment counts by cohort/quarter, missingness, lengths, coverage | Identify unequal activity, sample differences, query bias |
| RQ2 lexical salience | Per-1,000-token rates, document prevalence, n-grams, collocations with explicit window/support | Compare pooled and thread-weighted patterns; inspect KWIC and original context |
| RQ3 frames and agency | Transparent codebook; manual subset; frame proportions and uncertainty | Close reading, ambiguity, counterexamples, actor/action distinction |
| RQ4 annotation validity | Per-label precision/recall/F1, confusion matrix for stance/agency, coverage and abstention | Error analysis, independent reference, no claims of population-wide model validity |

Planned figures: sampling flow, corpus composition, normalized vocabulary, thread-level rate distribution, frame prevalence with appropriate uncertainty, evaluation chart. Figure captions include units, denominators, cohort and selection. Use thread-level aggregation or thread-cluster bootstrap (if sufficient threads) rather than treating comments as independent. Compare results under alternative search terms, duplicate rules, tokenization, comment caps and quote/code inclusion. Treat exploratory findings as exploratory; avoid causal claims or equating keyword frequencies with ideology.

## 7. Manual and optional LLM annotation

Define multi-label frames: productivity, reliability, professional expertise, economic consequences, autonomy, human oversight, other/unclear. Provide inclusion/exclusion examples and ambiguous cases. Add target-specific stance (supportive, critical, mixed, neutral, unclear) and agency (human, AI, joint, other, unclear). Include short evidence spans locally and a review/abstention flag. Explain that explicit actor is not identical to inferred stakeholder.

Target 100–150 reference comments, sampled across cohorts/threads with a pilot calibration subset separate from evaluation. Human reference labels must be produced independently of model predictions; use a second coder or adjudication where feasible, and disclose single-coder limits. Do not call AI-generated labels human ground truth. If no independent reference is available, mark evaluation as pending, not completed.

Optional API execution is explicit opt-in, off by default. Only send permitted text, minimize identifying metadata, use a structured JSON schema, validate allowed labels and evidence spans, and log model/provider/version, prompt, parameters, date, errors, cost and abstentions. Evaluate on held-out comments with per-label support, precision, recall and F1, macro/micro metrics, coverage and qualitative error analysis; never tune on test labels. If model access is unavailable, skip live annotation; synthetic examples must be labelled and excluded from empirical results.

## 8. Proposed notebook chapters

| Chapter | Contents | Target cells |
|---|---|---:|
| 1 | Title, abstract (write after results), motivation | 5 |
| 2 | Literature and concepts | 5 |
| 3 | Research questions, scope, operationalization | 4 |
| 4 | API acquisition, search and pagination | 8 |
| 5 | Retrieval failures, HTML extraction and cleaning | 10 |
| 6 | JSON → Pandas, schema, exclusions and provenance | 7 |
| 7 | Exploratory statistics and figures | 8 |
| 8 | Frequencies, n-grams, collocations, KWIC | 10 |
| 9 | Agency, modality and close reading | 7 |
| 10 | Evaluation and stance | 5 |
| 11 | Codebook and optional LLM annotation | 8 |
| 12 | Human validation, uncertainty and error analysis | 6 |
| 13 | Discussion, conclusions and limitations | 6 |
| 14 | References, exports and reproducibility | 4 |

Approximately 93 cells; aim for 55–60% Markdown, not a rigid ratio. Use recurring Markdown question/method → Python → output → Markdown interpretation. Add collapsible deep dives for pagination, error handling, HTML, tokenization, statistics and LLM validation. Keep dependencies modest: requests, beautifulsoup4, pandas, matplotlib, optional scikit-learn and annotation client. Record tested versions. Avoid unnecessary paid APIs for the core analysis.

## 9. Execution modes and deliverables

- **Offline instructional smoke test:** small clearly synthetic fixtures exercising malformed JSON, deleted/duplicate comments, code/quotes and nested replies. No empirical claims.
- **Empirical analysis:** permitted local snapshot or documented retrieval code; default no paid APIs, explicit acquisition switch, cache and manifest. If raw redistribution is not authorized, a fresh empirical run requires retrieval or authorized local data; label this limitation clearly.
- **Optional live annotation:** only with permission and user credentials, no default external inference.
- Publish notebook, research design, references, dependency file, data dictionary, public-safe manifest, annotation codebook/schema, tests and reviewed aggregate results. Keep sensitive data/cache outside Git. Separate planned claims from measured results. Record hashes for permitted local inputs and version the retrieval/cleaning code.

## 10. Acceptance criteria and sequence

1. Pilot: prove real API retrieval and schema, review access/ethics and record sampling feasibility before freezing protocol.
2. Implement acquisition/cache with testable parsing and bounded retry behavior; preserve exclusion and missingness audit.
3. Verify sample composition, cleaning examples, exact count calculations, KWIC boundaries and denominator handling; write data-flow and provenance tables.
4. Run empirical analysis; populate figures, results, close reading and actual discussion/conclusions. Report null results and sensitivity analyses.
5. Build independent human reference and optionally evaluate LLM annotations; skip or clearly mark unresolved steps.
6. Validate notebook format and clean sequential execution in a tested environment; exercise offline fixtures in CI, check empirical run with actual permitted data; verify public artifacts contain no prohibited raw data or secrets. Link notebook only when complete.

No notebook or results are claimed by this design. If pilot coverage or access is unsuitable, revise the source/sampling protocol before proceeding, documenting the change.
