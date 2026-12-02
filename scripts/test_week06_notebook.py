"""Run the actual Week 06 notebook in a clean kernel and check browser parity.
Requires nbformat, nbclient, ipykernel, pandas and matplotlib.
Run: python scripts/test_week06_notebook.py
No network required: the test forces the documented fallback without changing committed cells.
"""
import json
import math
import tempfile
from pathlib import Path
import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "docs/datasets/corpus-analysis"
NOTEBOOK = ROOT / "analysis/Corpus_Analysis_2026.ipynb"

def main():
    nb = nbformat.read(NOTEBOOK, as_version=4)
    nbformat.validate(nb)
    fixture = json.loads((FIXTURE / "sample_media_corpus.json").read_text(encoding="utf-8"))
    expected = json.loads((FIXTURE / "expected_results.json").read_text(encoding="utf-8"))
    # Disable the network in the test runtime, then execute every original cell.
    setup = nbformat.v4.new_code_cell("import urllib.request\ndef unavailable(*args, **kwargs):\n    raise OSError('simulated offline runtime')\nurllib.request.urlopen = unavailable")
    nb.cells.insert(0, setup)
    checks = [
        "assert SNAPSHOT == " + repr(fixture),
        "expected = " + repr(expected),
        "for lang, query in [('en','climate'), ('lv','klimata')]:\n"
        "    part = select_docs(df, lang)\n"
        "    e = expected[lang]\n"
        "    assert int(part['token_count'].sum()) == e['tokens']\n"
        "    assert len(corpus_concordance(part, query)) == e['kwic']\n"
        "    assert corpus_ngrams(part, 2, False).values.tolist() == e['bigrams']\n"
        "    assert corpus_cooccurrences(part, query, 3).values.tolist() == e['neighbours']\n"
        "    compared = compare_sources(part, [query])\n"
        "    assert compared['count'].tolist() == e['comparison']['rows'][0]['counts']\n"
        "    assert compared['total_tokens'].tolist() == e['comparison']['totals']\n"
        "    assert all(math.isclose(a,b) for a,b in zip(compared['rate'], e['comparison']['rows'][0]['rates']))",
        "tiny = pd.DataFrame([{'id':'a','text':'A climate. Policy climate','metadata.source':'Environmental bulletin','metadata.year':2024},{'id':'b','text':'change now','metadata.source':'Business bulletin','metadata.year':2024}])",
        "tiny['tokens'] = tiny['text'].apply(tokenize)",
        "assert 'climate change' not in corpus_ngrams(tiny, 2, False)['ngram'].tolist()",
        "assert 'climate policy' not in corpus_ngrams(tiny, 2, True)['ngram'].tolist()",
        "assert 'climate policy' in corpus_ngrams(tiny, 2, False)['ngram'].tolist()",
        "assert corpus_concordance(tiny,'climate',1).iloc[-1]['right'] == ''",
        "assert data_origin == 'embedded snapshot'",
        "assert load_corpus(False)[0] == SNAPSHOT",
        "import io, urllib.request",
        "urlopen = lambda *a, **k: io.BytesIO(json.dumps(SNAPSHOT).encode('utf-8'))",
        "assert load_corpus(True)[1] == 'repository'",
        "urlopen = lambda *a, **k: io.BytesIO(b'{}')",
        "assert load_corpus(True)[1] == 'embedded snapshot'",
        "assert len(list(out.glob('*.csv'))) == 5",
        "assert json.loads((out/'analysis_manifest.json').read_text(encoding='utf-8'))['dataset_sha256'] == fingerprint(corpus)"
    ]
    nb.cells.append(nbformat.v4.new_code_cell("\n".join(checks)))
    with tempfile.TemporaryDirectory() as work:
        NotebookClient(nb, timeout=90, kernel_name="python3",
                       resources={"metadata": {"path": work}}).execute()
    print("Week 06 clean-kernel Run All, fallback, simulated remote and browser parity passed")

if __name__ == "__main__":
    main()
