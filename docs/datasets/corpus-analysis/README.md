# Synthetic media corpus

Created 2026-11-25 for DE0823. CC0 1.0 dedication. 24 invented short documents, 12 English and 12 Latvian, two fictional publications, two years, three genres. Six records per language/source pair; three per year. Not actual media discourse evidence or translations. The corpus is canonical here. Analyse one language at a time. No lemmatization is performed.

## Version 3 companion (2026-12-02)

[Open Corpus Analysis with Python and Pandas in Colab](https://colab.research.google.com/github/ValRCS/Digital_Discourse_ETH713_Fall_2020/blob/main/analysis/Corpus_Analysis_2026.ipynb). The notebook loads the canonical fixture and verifies it against an embedded snapshot. The downloadable standard-library script retains the original examples and adds a corpus-wide source comparison when the JSON file is next to it. Run the full notebook for Pandas tables, plots, exports and a Latvian example. Core analysis counts the text field only, with NFC and Unicode letter/mark/number tokenization, lowercase exact-token matching, no stop-word removal and rates per 1,000 tokens. The browser and notebook use document boundaries and explicit optional sentence boundaries for n-grams.
