"""Check Week 06 V5 website/notebook alignment and worked examples."""
from collections import Counter
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from test_week06_python import tokenize

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "docs/lessons/06-corpus-analysis/index.html"
NOTEBOOK = ROOT / "analysis/Corpus_Analysis_2026.ipynb"
FIXTURE = ROOT / "docs/datasets/corpus-analysis/sample_media_corpus.json"

class ResearchTables(HTMLParser):
    def __init__(self):
        super().__init__()
        self.method = None
        self.tables = {}
        self.table = None
        self.row = None
        self.cell = None
        self.depth = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "div":
            if a.get("data-method"):
                self.method = a["data-method"]
                self.depth = 1
                self.tables[self.method] = []
            elif self.method:
                self.depth += 1
        if not self.method:
            return
        if tag == "table":
            self.table = []
        elif tag == "tr" and self.table is not None:
            self.row = []
        elif tag in ("td", "th") and self.row is not None:
            self.cell = []

    def handle_data(self, data):
        if self.cell is not None:
            self.cell.append(data)

    def handle_endtag(self, tag):
        if not self.method:
            return
        if tag in ("td", "th") and self.cell is not None:
            self.row.append("".join(self.cell).strip())
            self.cell = None
        elif tag == "tr" and self.row is not None:
            self.table.append(self.row)
            self.row = None
        elif tag == "table" and self.table is not None:
            self.tables[self.method].append(self.table)
            self.table = None
        elif tag == "div":
            self.depth -= 1
            if not self.depth:
                self.method = None

def main():
    html = PAGE.read_text(encoding="utf-8")
    notebook = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
    cells = {c["id"]: c for c in notebook["cells"]}
    mapping = {"frequency": ("w6-017", "4. Word frequencies"),
               "concordance": ("w6-024", "5. Concordances"),
               "ngrams": ("w6-027", "6.1 N-grams"),
               "collocations": ("w6-030", "6.2 Collocations and co-occurrence")}
    p = ResearchTables()
    p.feed(html)
    assert set(p.tables) == set(mapping)
    assert html.count('class="w6-companion"') == 4
    for method, (cell_id, heading) in mapping.items():
        cell = cells[cell_id]
        source = "".join(cell["source"])
        assert cell["metadata"]["id"] == cell_id
        assert heading in source
        assert "Why this matters in discourse analysis" in source
        assert "Research question:" in source and "Interpretation:" in source
        assert "index.html#" + method in source
        assert "#scrollTo=" + cell_id in html
        # The two representations must agree exactly on every table data row.
        for table in p.tables[method]:
            for row in table:
                assert "| " + " | ".join(row) + " |" in source, (method, row)
    records = json.loads(FIXTURE.read_text(encoding="utf-8"))["records"]
    en = [d for d in records if d["language"] == "en"]
    sources = ["Environmental bulletin", "Business bulletin"]
    parts = [[d for d in en if d["metadata"]["source"] == s] for s in sources]
    counts = [Counter(t for d in part for t in tokenize(d["text"])) for part in parts]
    for word, a, b in p.tables["frequency"][0][1:]:
        assert [int(a), int(b)] == [c[word] for c in counts]
    for s, hits, total, rate in p.tables["frequency"][1][1:]:
        c = counts[sources.index(s)]
        assert int(hits) == c["climate"] and int(total) == sum(c.values())
        assert rate == f"{1000*c['climate']/sum(c.values()):.2f}"
    # Match the exact case-preserving token windows from the original documents.
    import unicodedata
    def original_tokens(text):
        out, buf = [], []
        for char in unicodedata.normalize("NFC", text):
            if unicodedata.category(char)[0] in "LMN":
                buf.append(char)
            elif buf:
                out.append("".join(buf))
                buf = []
        if buf:
            out.append("".join(buf))
        return out
    for doc_id, source, left, keyword, right in p.tables["concordance"][0][1:]:
        doc = next(d for d in en if d["id"] == doc_id)
        assert doc["metadata"]["source"] == source
        t = original_tokens(doc["text"])
        assert any(w == keyword and w.lower() == "climate"
                   and (" ".join(t[max(0,i-4):i]) or "—") == left
                   and (" ".join(t[i+1:i+5]) or "—") == right
                   for i,w in enumerate(t))
    bigrams = Counter()
    for doc in en:
        for segment in re.split(r"[.!?]+", doc["text"]):
            t = tokenize(segment)
            bigrams.update(" ".join(t[i:i+2]) for i in range(len(t)-1))
    for phrase, count in p.tables["ngrams"][0][1:]:
        assert bigrams[phrase] == int(count)
    neighbours = []
    for part in parts:
        counts = Counter()
        for doc in part:
            t = tokenize(doc["text"])
            for i, word in enumerate(t):
                if word == "climate":
                    counts.update(t[max(0,i-3):i])
                    counts.update(t[i+1:i+4])
        neighbours.append(counts)
    for word, a, b in p.tables["collocations"][0][1:]:
        assert [int(a), int(b)] == [c[word] for c in neighbours]
    assert html.count('data-lesson-target=') == 36
    assert html.count('class="panel w6-lab"') == 7
    assert html.count('<fieldset data-quiz') == 12
    assert html.count('id="export-') == 6
    print("Week 06 V5 pedagogical alignment and numerical examples passed")

if __name__ == "__main__":
    main()
