# Revised live acquisition pilot — actual exploratory results

**Date:** 16 December 2026  
**Data provenance:** [GitHub Actions run 49803771174](https://github.com/ValRCS/Digital_Discourse_ETH713_Fall_2020/actions/runs/49803771174), retrieved 2026-12-16T13:08:08.771235+00:00. [Public-safe aggregate JSON](results/pilot_revised_2026-12-16.json). No raw comments, usernames, source IDs or arbitrary phrases are published here. The first pilot and its protocol correction are documented in [pilot_2026-12-16.md](pilot_2026-12-16.md).

## 1. Research purpose and acquisition

The revised pilot tests whether authentic data can support a modest comparison of AI-assisted programming discourse in 2024 and 2025. It uses the query "AI coding", Q1 and Q3 of each year, at least ten indexed comments per candidate, up to 50 first-page search hits per stratum, a mechanical title screen, and deterministic selection of one story per stratum. Official API retrieval is capped at 30 visited comment items per thread, then up to 20 eligible comments are sampled using a stable hash. Comments are restricted to the first 14 days after each story. This is a feasibility study of active discussions; it is not the final independently screened sample.

| Cohort | Reported search matches | Retrieved candidates | Visited comments | Eligible | Sampled | Pending frontier items |
|---|---:|---:|---:|---:|---:|---:|
| 2024 Q1 | 27 | 27 | 30 | 26 | 20 | 24 |
| 2024 Q3 | 23 | 23 | 30 | 28 | 20 | 29 |
| 2025 Q1 | 52 | 50 | 30 | 30 | 20 | 66 |
| 2025 Q3 | 110 | 50 | 20 | 18 | 18 | 0 |
| Total | 212 | 150 | 110 | 102 | 78 | 119 |

All 118 HTTP requests succeeded. Of 110 visited comments, eight were deleted/dead, 102 were eligible under the mechanical checks, and 78 were sampled. Three of four traversals were incomplete at the item cap. Pending frontier items are queued IDs, not the total number of omitted descendants; unseen subtrees may contain additional items. Two 2025 search windows also exceeded the first-page retrieval limit. Neither the 212 index-reported query hits nor the 150 retrieved candidates represent a census of HN.

## 2. Cleaned corpus

| Cohort | Threads | Comments | Tokens | Quote flags | Code flags | Exact duplicate text flags |
|---|---:|---:|---:|---:|---:|---:|
| 2024 | 2 | 40 | 4240 | 3 | 1 | 0 |
| 2025 | 2 | 38 | 4334 | 3 | 0 | 0 |

The corpus contains 8,574 tokens. Cleaning used BeautifulSoup, explicit code/blockquote removal, URL removal, NFC normalization, whitespace normalization and lowercase tokenization. Quote/code counts refer to sampled records with flags, not numbers of removed tokens. Plain-text quotations may remain. No independent language screening was performed.

## 3. Exploratory lexical analysis

Exact-token counts and pooled rates use all retained tokens as denominator. The thread-mean rate equally weights the two sampled threads within a cohort; neither estimator corrects for selection or incomplete retrieval.

| Term | 2024 count | 2024 per 1,000 | 2025 count | 2025 per 1,000 | 2024 thread mean | 2025 thread mean |
|---|---:|---:|---:|---:|---:|---:|
| ai | 32 | 7.55 | 17 | 3.92 | 7.09 | 4.38 |
| assistant | 0 | 0.00 | 1 | 0.23 | 0.00 | 0.26 |
| agent | 0 | 0.00 | 2 | 0.46 | 0.00 | 0.41 |
| agents | 1 | 0.24 | 1 | 0.23 | 0.22 | 0.20 |
| autonomous | 1 | 0.24 | 0 | 0.00 | 0.22 | 0.00 |
| autonomy | 4 | 0.94 | 0 | 0.00 | 0.98 | 0.00 |
| copilot | 5 | 1.18 | 2 | 0.46 | 1.10 | 0.41 |
| review | 0 | 0.00 | 6 | 1.38 | 0.00 | 1.41 |
| test | 0 | 0.00 | 3 | 0.69 | 0.00 | 0.67 |
| testing | 0 | 0.00 | 1 | 0.23 | 0.00 | 0.20 |
| trust | 3 | 0.71 | 0 | 0.00 | 0.66 | 0.00 |
| human | 5 | 1.18 | 5 | 1.15 | 1.10 | 1.32 |
| can | 27 | 6.37 | 19 | 4.38 | 6.22 | 4.31 |
| must | 0 | 0.00 | 1 | 0.23 | 0.00 | 0.20 |

In this tiny pilot, agent/agents together occur once in 2024 and three times in 2025 (0.24 vs 0.69 per 1,000 tokens). Conversely, autonomy/autonomous occur five times in 2024 and zero in 2025 (1.18 vs 0). Review is absent in the first cohort and occurs six times in the second (0 vs 1.38); test/testing occur zero and four times respectively (0 vs 0.92). The word AI is more frequent in the 2024 sample (7.55 vs 3.92). These patterns illustrate why a researcher should not equate any single term with a frame or presuppose a directional conclusion.

## 4. Interpretation and limits

The acquisition milestone is successful, and the cleaning and aggregate lexical analysis have been exercised on genuine API data. However, **no defensible conclusion about changing discourse frames or stance is possible** from four purposively selected threads, incomplete retrieval, unscreened language, and no independent coding. The different patterns for agent versus autonomy illustrate potential lexical substitution, topic composition or context effects; those explanations are hypotheses, not established results. The zero counts are zeros within this sample, not proof of absence from Hacker News.

A close-reading phase requires a permitted local snapshot and review of original passages and thread context. The CI runner's private cache was not uploaded; this public report cannot support actual KWIC interpretation, quote-based claims or annotation validation. No human or LLM annotation was performed. No F1 score or frame prevalence is reported.

## 5. Next protocol stage

The new reviewed workflow generates local story and comment review sheets, requires explicit inclusion/exclusion decisions, samples comments after review, refuses empty cohorts and requires acknowledgment of retrieval gaps. Use it to implement the frozen six-query, eight-quarter full design with documented access permissions, language review, and independent qualitative coding. Retain the pilot as a methodological example, not the final study. The full empirical corpus and substantive discourse interpretation remain outstanding.
