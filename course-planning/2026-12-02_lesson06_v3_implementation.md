# Lesson 06 Version 3 — implementation notes
Date: 2026-12-02 (Riga)
 
- Teaching focus: Corpus Analysis with Python and Pandas; aligns Moodle Topic 14 with technical Week 06.
- New notebook: `analysis/Corpus_Analysis_2026.ipynb` (56-minute recording walkthrough, no credentials).
- Canonical JSON unchanged; embedded snapshot is checked against canonical JSON content at runtime. Historical notebooks and JavaScript labs remain unchanged.
- Page: Pandas bridge, expanded collapsible examples and links to the notebook; homepage updated.
- Tests: `python scripts/test_week06_notebook.py` (clean kernel, offline and simulated remote, expected browser fixture parity), existing Week 06 JS and Python tests, and `python scripts/check_docs.py`.
- Actual Google Colab execution must be verified in Colab before recording; the test uses Jupyter/IPython rather than Colab. No Moodle edits are part of this commit.

## Verification performed before publication

- All 25 executable cell sources were reconstructed locally and matched the staged notebook's per-cell FNV-1a checksums. Executed sequentially in a fresh Jupyter kernel (Pandas 2.2.3); 2.68 seconds excluding runtime provisioning. Both plots, five CSV files and JSON manifest produced.
- Offline fallback and simulated matching/changed remote data tested. The canonical snapshot was embedded directly from repository JSON. Actual remote download and Google Colab runtime were not exercised in the isolated local environment.
- Both English and Latvian token totals, KWIC counts, source counts and complete ranked bigram/co-occurrence tables matched the repository browser fixtures (table checksums).
- Existing Week 06 model and simulated UI regression assertions passed using a JavaScript harness with mocked Node filesystem/assertion interfaces; model and UI files unchanged.
- Static changed-page ID, fragment and copy-target checks passed; all 15 existing deep dives retained. Full repository-wide link checker was not run because the execution environment could not clone the repository. No actual browser rendering or Pages deployment check performed.
