"""Week 06: consolidated sequential examples. Python standard library only."""

# py-token
import unicodedata
from collections import Counter

def tokenize(text, lower=True):
    # NFC; maximal runs of Unicode letters, marks and numbers.
    result, current = [], []
    for char in unicodedata.normalize("NFC", text):
        if unicodedata.category(char)[0] in "LMN":
            current.append(char)
        elif current:
            result.append("".join(current))
            current = []
    if current:
        result.append("".join(current))
    return [t.lower() for t in result] if lower else result

tokens = tokenize("Rīga un Rīga. Klimata politika.")
print(Counter(tokens))

# py-norm
def normalized_frequency(count, total_tokens, base=1000):
    return count / total_tokens * base if total_tokens else None

print(normalized_frequency(80, 10_000))  # 8.0
print(normalized_frequency(200, 50_000)) # 4.0

# py-kw
def concordance(tokens, keyword, window=4):
    results = []
    for i, token in enumerate(tokens):
        if token.lower() == keyword.lower():
            left = tokens[max(0, i-window):i]
            right = tokens[i+1:i+1+window]
            results.append((left, token, right))
    return results

# Call independently for each document; reuse tokenize above.
print(concordance(tokenize("Climate policy and climate action", lower=False), "climate", 2))

# py-ng
def get_ngrams(tokens, n=2):
    return [tuple(tokens[i:i+n]) for i in range(len(tokens)-n+1)]

documents = ["Climate policy", "Climate action"]
counts = Counter(g for doc in documents
                 for g in get_ngrams(tokenize(doc), 2))
print(counts)

# py-co
def cooccurrences(tokens, keyword, window=3):
    counts = Counter()
    for i, token in enumerate(tokens):
        if token == keyword:
            counts.update(tokens[max(0, i-window):i])
            counts.update(tokens[i+1:i+1+window])
    return counts

counts = cooccurrences(tokenize("climate policy and climate action"), "climate", 2)
print(counts.most_common())

# py-cmp
# Reuse tokenize and normalized_frequency from earlier sections.
corpora = {
    "A": ["Climate policy supports climate action."],
    "B": ["Climate policy supports investment and economic growth."]
}
for label, documents in corpora.items():
    tokens = [t for doc in documents for t in tokenize(doc)]
    count = tokens.count("climate")
    print(label, len(tokens), count, normalized_frequency(count, len(tokens)))

# Version 3: work with the same corpus as the browser laboratories.
# Run this downloaded file alongside sample_media_corpus.json, or from the repository.
# Standard library only; the full Pandas workflow is in analysis/Corpus_Analysis_2026.ipynb.
if __name__ == "__main__":
    import json
    from pathlib import Path
    fixture_path = Path(__file__).with_name("sample_media_corpus.json")
    if fixture_path.is_file():
        records = json.loads(fixture_path.read_text(encoding="utf-8"))["records"]
        english = [d for d in records if d["language"] == "en"]
        for source in ("Environmental bulletin", "Business bulletin"):
            docs = [tokenize(d["text"]) for d in english if d["metadata"]["source"] == source]
            total = sum(map(len, docs))
            count = sum(t.count("climate") for t in docs)
            df_count = sum("climate" in t for t in docs)
            print(source, total, count, df_count, normalized_frequency(count, total))
    else:
        print("Download sample_media_corpus.json beside this script for the corpus example.")
