# AI programming discourse — acquisition pilot

This is an executable pilot and analysis scaffold, not the finished empirical project. See [research design](research_design.md). The existing 8/10 synthetic notebook is unchanged.

## Run locally

From this directory, install `python -m pip install -r requirements.txt`; run `python -m unittest -v test_pipeline`. For the live feasibility pilot (network required):

```bash
python hn_pipeline.py pilot --cache private_data/cache --output private_data/pilot_aggregate.json --budget 200
```

The notebook defaults to invented edge cases; set MODE to pilot explicitly to collect a private local sample or local to reanalyze it. The CLI pilot produces aggregates without retaining a separate corpus file; API cache is private. A separate discovery command supports the broader research design:

```bash
python hn_pipeline.py discover --cache private_data/cache --output private_data/candidates.json --budget 500
```

Review candidates before full collection; pass explicit decisions to `select`. Full corpus acquisition and independent screening are not yet completed. No automatic claims about framing, stance or human/LLM agreement. First-page pilot selection (minimum ten indexed comments after initial pilot), capped breadth-first retrieval, no language screening, no reference annotations. API results may change; review source terms and ethics, do not publish raw records or identifiers by default.

GitHub Actions runs offline checks and a bounded real API pilot, exporting only aggregate JSON. A successful CI job alone does not establish API reachability: inspect coverage, request errors, nonzero cohorts and audit. No raw cache is uploaded. No credentials are required.

## Files
- [Notebook](AI_Programming_Discourse_HackerNews_2026.ipynb)
- [Pipeline](hn_pipeline.py)
- [Tests](test_pipeline.py)
- [Research design](research_design.md)

- [First actual pilot results and protocol correction](pilot_2026-12-16.md)

## Screened empirical workflow (implementation, not a completed study)

Use a private workspace (the default `private_data/` is gitignored). Review API/source terms and institutional ethics before proceeding. The discovery and traversal budgets are explicit and may leave gaps. Do not ignore them.

```bash
python hn_pipeline.py discover --cache private_data/cache --output private_data/candidates.json --budget 500
python full_study.py story-review
# Complete private_data/story_review.csv (include/exclude; reasons for exclusions).
python full_study.py collect --budget 2000 --max-items 500
# Inspect collected.json audit; complete comment_review.csv for language/relevance.
python full_study.py analyze
```

If discovery or traversal is incomplete, inspect the audit and only use `--allow-incomplete` when explicitly accepting the resulting limits; never present the result as complete. The selection cap (40 per thread) is applied **after** comment review. The analysis refuses empty cohorts. Run `python -m unittest -v test_full_study` for offline regression checks. The notebook's `full_local` mode reads the screened private snapshot; review outputs before sharing.
