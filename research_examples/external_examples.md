# External research notebook exemplars

Curated for DE0823 Week 08 on 16 December 2026. Source structure and selected Markdown were inspected; the complete external pipelines were not executed. These examples illustrate different levels of work and are not formal grading standards.

## 1. Unboxing Letterboxd — MSc Digital Humanities, KU Leuven

Student project · intermediate · 100 cells (60 Markdown).

- [Notebook](https://github.com/chahna-ahuja/letterboxd_project/blob/main/scripts/unboxing_letterboxd_project.ipynb) · [Repository](https://github.com/chahna-ahuja/letterboxd_project)
- Research focus: Film-platform reviews, genre and audience interpretation, including representations of the female gaze.
- Methods: Pandas, missingness and duplicate checks, anonymization, exploratory plots, review vocabulary and collocations.
- What to learn: Observe the research question → code → output → written interpretation pattern, and the explicit conclusion and limitations. A particularly useful model for academic notebook writing.
- Limitations: Examine whether the data selection and language evidence support claims about audience perception; missing reviews and platform selection matter.

## 2. Discourse in Spanish flu coverage — NewsEye

Research-project teaching notebook · intermediate · 22 cells (13 Markdown).

- [Notebook](https://github.com/NewsEye/NLP-Notebooks-Newspaper-Collections/blob/master/Discourse-in-Spanish-flu-coverage_Notebook.ipynb) · [Repository](https://github.com/NewsEye/NLP-Notebooks-Newspaper-Collections)
- Research focus: Changing representations of Spanish flu in historical newspapers.
- Methods: Chronological frequency analysis, preprocessing, lemmatization, n-grams, topic modelling and original-text browsing.
- What to learn: Return to source passages to interpret temporal patterns; particularly relevant to historical Latvian newspapers.
- Limitations: Guided tutorial rather than finished research report; historical dependencies and data access may require adaptation.

## 3. Finding Frames in Parliament — MSc research project

Advanced multi-notebook research pipeline · final embedding notebook 131 cells.

- [Notebook](https://github.com/bendennes/hansard-nlp/blob/main/6_embed_cluster.ipynb) · [Repository](https://github.com/bendennes/hansard-nlp)
- Research focus: Identifying candidate frames in UK House of Commons parliamentary speeches.
- Methods: Data preparation, lemmatization, LDA topic modelling, transformer embeddings, dimensionality reduction and clustering.
- What to learn: Decompose a complex research question into documented computational stages; distinguish topics, clusters and interpretive frames.
- Limitations: Computationally demanding historical environment; cluster membership is not proof of a discourse frame.

## 4. Parliamentary Speech Analysis — CLARIN / ParlaCAP

Institutional research tutorials · intermediate–advanced · Tutorial 4: 25 cells (16 Markdown).

- [Notebook](https://github.com/clarinsi/ParlaCAP-Analysis-Tutorials/blob/main/notebook_python/Tutorial%204%20-%20Sentiment%20x%20Topics%20over%20Time.ipynb) · [Repository](https://github.com/clarinsi/ParlaCAP-Analysis-Tutorials)
- Research focus: Comparison of European parliamentary topics and sentiment over time.
- Methods: API acquisition, corpus metadata, topic and sentiment distributions, cross-country comparison and temporal plots.
- What to learn: Read figure interpretations and the conclusion; link quantitative patterns to political and historical context.
- Limitations: Full dataset is large; start with filtered data. Sentiment scores are not automatically comparable across languages or domains.

## 5. Computational frame analysis revisited — 2025 research preprint

Advanced academic replication project · multiple notebooks.

- [Notebook](https://github.com/sharajk/computational-framing/blob/main/Framing/LLM/metrics.ipynb) · [Repository](https://github.com/sharajk/computational-framing) · [Preprint](https://arxiv.org/abs/2511.17746)
- Research focus: Media framing of the 2022 US mpox epidemic using computational classifiers and LLMs.
- Methods: Web scraping, deduplication, codebook development, model comparisons, reference annotations and error analysis.
- What to learn: Study the complete acquisition-to-evaluation pipeline and scholarly paper together; evaluate LLM outputs against independent human annotations.
- Limitations: Not a single narrative notebook; some stages require API credentials, compute or restricted data. Read the paper for substantive interpretation.
- Related notebooks: [Acquisition notebook](https://github.com/sharajk/computational-framing/blob/main/Dataset/Raw/webscrape_articles.ipynb) · [Cleaning notebook](https://github.com/sharajk/computational-framing/blob/main/Dataset/Pre-processing/dedup_boiler.ipynb) · [LLM framing notebook](https://github.com/sharajk/computational-framing/blob/main/Framing/LLM/framing_claude.ipynb)

No verified former RTU student submissions are included; add only with confirmed provenance and permission.
