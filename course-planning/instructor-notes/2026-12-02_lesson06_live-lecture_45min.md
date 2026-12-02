# Instructor notes — Lesson 06: Corpus Analysis with Python and Pandas

**Course:** DE0823 Digital Discourse Studies (legacy ETH713)  
**Teaching date:** 2026-12-02  
**Technical week:** 06 (Moodle Topic 14)  
**Format:** 45-minute live Colab demonstration or recording, supported by the interactive web page  
**Materials version:** Lesson 6 Version 3

## Preparation and resources

- [Open Corpus_Analysis_2026.ipynb in Google Colab](https://colab.research.google.com/github/ValRCS/Digital_Discourse_ETH713_Fall_2020/blob/main/analysis/Corpus_Analysis_2026.ipynb)
- [Interactive Lesson 6 — Corpus Analysis](https://valrcs.github.io/Digital_Discourse_ETH713_Fall_2020/lessons/06-corpus-analysis/index.html)
- [Notebook source](../../analysis/Corpus_Analysis_2026.ipynb)
- [Version 3 implementation and verification notes](../2026-12-02_lesson06_v3_implementation.md)

Before recording:

- [ ] Confirm the live interactive page displays Version 3.
- [ ] Open the notebook in Colab and execute Runtime → Run all once in a fresh runtime.
- [ ] Confirm tables, both plots, exports and final reproducibility assertions.
- [ ] Restart the runtime before the cell-by-cell demonstration.
- [ ] Prepare browser tabs for corpus filtering, normalization, KWIC and comparison; keep optional deep dives collapsed.

## 45-minute running order

Aim for roughly 37 minutes in Colab and 8 minutes on the interactive site. Timings are instructor estimates, not measured rehearsal times. Run the notebook cells in order even when skipping verbal explanations.

| Elapsed time | Duration | Topic | Main resource / demonstration |
| --- | ---: | --- | --- |
| 00:00–03:00 | 3 min | Introduction and research question | Interactive page overview; notebook introduction |
| 03:00–08:00 | 5 min | JSON loading and Pandas fundamentals | Colab §1 |
| 08:00–12:00 | 4 min | Metadata, filtering and grouping | Colab §2; corpus explorer |
| 12:00–17:00 | 5 min | Text preprocessing and tokenization | Colab §3; preprocessing lab if useful |
| 17:00–23:00 | 6 min | Word frequencies and normalization | Colab §4; frequency lab |
| 23:00–28:00 | 5 min | Concordances and KWIC | Colab §5; KWIC lab |
| 28:00–34:00 | 6 min | N-grams and co-occurrences | Colab §6 |
| 34:00–40:00 | 6 min | Comparing subcorpora | Colab §7; comparison lab |
| 40:00–43:00 | 3 min | Interpretation and research limitations | Colab §8 |
| 43:00–45:00 | 2 min | Exports and conclusion | Colab §9; independent exercises |
| **Total** | **45 min** | | |

## Instructor walkthrough

### 00:00–03:00 — Introduction: from text to evidence

Open the interactive page and introduce the objectives. Connect Week 3 (processing text), Week 4 (JSON and APIs), and Week 5 (web scraping) to systematic analysis of collections of documents.

**Research question:** How do two fictional publications differ in lexical emphasis and possible framing of climate-related issues?

The shared corpus contains 24 invented documents (12 English and 12 Latvian), not empirical media data. Today's goal is a complete computational research workflow, not a series of unrelated programming operations.

### 03:00–08:00 — Loading the corpus and Pandas

Execute notebook §1 imports, loader and DataFrame construction. Briefly mention the automatic verified embedded fallback; do not explain all hashing and exception handling.

```python
df = pd.json_normalize(records)
df.head(3)
df.shape
df.info()
```

Explain rows (documents), columns (variables), Series, nested metadata, and the difference between JSON text, Python records and a DataFrame. Only the text field enters token counts.

### 08:00–12:00 — Metadata and subcorpora

Execute §2 filtering and grouping. Show the Boolean mask and grouping by two variables.

```python
df[df["language"] == "en"]
df.groupby(["language", "metadata.source"]).size()
```

There are six documents per language/source combination. Briefly change year or language in the [corpus explorer](https://valrcs.github.io/Digital_Discourse_ETH713_Fall_2020/lessons/06-corpus-analysis/index.html#corpus). Metadata lets researchers refine questions without modifying the source texts. Balance is not evidence of representativeness.

### 12:00–17:00 — Preprocessing

Compare naive splitting with the notebook tokenizer:

```python
text = "Climate policy. Climate action!"
text.lower().split()
tokenize(text)
```

The latter produces four tokens and three types, without punctuation. Execute the tokenizer definition and the derived-column cell:

```python
df["tokens"] = df["text"].apply(tokenize)
df["token_count"] = df["tokens"].apply(len)
```

Explain `.apply()` as applying a function to each Series element. Distinguish tokens, types, lowercasing, stop-word removal and lemmatization. Mention Latvian forms *klimats, klimata, klimatam, klimatā*. Use the [preprocessing lab](https://valrcs.github.io/Digital_Discourse_ETH713_Fall_2020/lessons/06-corpus-analysis/index.html#preprocessing) only if it helps.

### 17:00–23:00 — Frequencies and normalization

Reuse Counter from Week 3, convert counts to a DataFrame, and display the frequency chart. Explain document frequency separately from occurrence count.

**Normalized frequency = occurrences / total tokens × 1,000.**

In the [frequency laboratory](https://valrcs.github.io/Digital_Discourse_ETH713_Fall_2020/lessons/06-corpus-analysis/index.html#frequency), compare 80/10,000 (8 per 1,000) against 200/50,000 (4 per 1,000). Higher absolute count does not imply higher normalized frequency. A zero denominator is undefined.

### 23:00–28:00 — Concordances / KWIC

Execute §5 function definition and display:

```python
kwic_df = corpus_concordance(df_en, keyword="climate", window=4)
display(kwic_df)
```

Read examples such as climate action, climate justice, climate policy and risk, and climate regulation affects costs. Preserve document metadata and inspect full texts where necessary. Change the search word or window in the [KWIC laboratory](https://valrcs.github.io/Digital_Discourse_ETH713_Fall_2020/lessons/06-corpus-analysis/index.html#concordance).

**Key message:** frequency identifies where to investigate; context helps explain what the pattern means.

### 28:00–34:00 — N-grams and co-occurrences

Allow approximately three minutes each. Execute §6 functions and examples.

```python
corpus_ngrams(df_en, n=2)
corpus_ngrams(df_en, n=3)
corpus_cooccurrences(df_en, keyword="climate", window=3)
```

N-grams are adjacent sequences; co-occurrences are nearby tokens within a specified window. Neither should cross document boundaries. N-grams have an explicit optional sentence-boundary policy; overlapping co-occurrence windows can count a token repeatedly. Raw contextual frequency is not statistical association strength.

Optional links: [N-grams](https://valrcs.github.io/Digital_Discourse_ETH713_Fall_2020/lessons/06-corpus-analysis/index.html#ngrams) and [Collocations](https://valrcs.github.io/Digital_Discourse_ETH713_Fall_2020/lessons/06-corpus-analysis/index.html#collocations). Leave PMI and logDice for independent study.

### 34:00–40:00 — Comparing subcorpora

Execute §7 source comparison and grouped chart.

```python
keywords = ["climate", "policy", "investment", "growth", "energy"]
comparison_df = compare_sources(df_en, keywords)
```

| Exact token | Environmental: count / tokens | Environmental per 1,000 | Business: count / tokens | Business per 1,000 |
| --- | ---: | ---: | ---: | ---: |
| climate (English) | 8/57 | 140.35 | 4/64 | 62.50 |
| klimata (Latvian) | 7/53 | 132.08 | 4/60 | 66.67 |

Use the [comparison laboratory](https://valrcs.github.io/Digital_Discourse_ETH713_Fall_2020/lessons/06-corpus-analysis/index.html#comparison) to reinforce the result. Inspect the lexical prominence of economic vocabulary in the fictional Business bulletin. Run the Latvian comparison if time permits; discuss surface forms versus lemmas and separate language denominators.

### 40:00–43:00 — Interpretation

Return to the research question. Distinguish observation (eight occurrences), measurement (140.35 per 1,000), interpretation (possible thematic emphasis), and critical evaluation (context, sampling, genre, representativeness). Counts alone do not prove framing.

Connect computational evidence with Dr. Tatjana Menise's theoretical and critical discourse analysis component. The tiny synthetic corpus supports no inference about actual publications. Use concordances, full documents and counterexamples in actual research.

### 43:00–45:00 — Exports and conclusion

Execute §9 and final assertions; show the Colab Files panel:

```text
week06_results/
├── word_frequencies.csv
├── concordances.csv
├── bigrams.csv
├── cooccurrences.csv
├── source_comparison.csv
└── analysis_manifest.json
```

Explain that the manifest records data provenance, fingerprint, selection and analytical parameters. Show the independent exercises and connect the workflow to the course project.

## Contingency if running behind

| Reduce verbal explanation or live exploration of | Approximate saving |
| --- | ---: |
| Loader implementation internals | 2 min |
| Pandas descriptive statistics | 1–2 min |
| Stop-word example | 1 min |
| Additional trigram exploration | 1 min |
| Full Latvian demonstration | 2 min |
| Detailed manifest explanation | 1 min |

Preserve normalization, KWIC, comparative analysis and interpretation. Do not skip function-definition cells needed later; execute them without extended explanation. Optional exercises and deep dives remain available for independent study.

## Central narrative

Acquire → Organize → Prepare → Measure → Contextualize → Compare → Interpret → Reproduce.

The notebook is the primary teaching script; the web page supplies visual explanations and selected interactive demonstrations. The original notebook's longer suggested timing remains unchanged. This note provides a compressed 45-minute instructor schedule only, not a change to the syllabus or student-facing materials.
