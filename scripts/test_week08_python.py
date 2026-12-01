"""Run Week 08 notebook code cells and cross-check the actual Week 06 fixture."""
import json, os, tempfile, csv
from pathlib import Path
from unittest.mock import patch
import builtins

ROOT = Path(__file__).resolve().parents[1]
nb = json.loads((ROOT / "Digital_Discourse_Final_Project_2026.ipynb").read_text(encoding="utf-8"))
cells = ["".join(c["source"]) for c in nb["cells"] if c["cell_type"] == "code"]
original_import = builtins.__import__
def offline_import(name, *args, **kwargs):
    if name.split(".")[0] in {"pandas", "matplotlib"}:
        raise ImportError("Optional dependency deliberately disabled")
    return original_import(name, *args, **kwargs)

cwd = Path.cwd()
with tempfile.TemporaryDirectory() as tmp:
    try:
        os.chdir(tmp)
        ns = {}
        with patch("builtins.__import__", side_effect=offline_import):
            for source in cells:
                exec(compile(source, "<week08-notebook>", "exec"), ns)
        assert [x["count"] for x in ns["results"]] == [2, 1]
        assert Path("week08_outputs/manifest.json").is_file()
        with Path("week08_outputs/term_rates.csv").open(encoding="utf-8") as f:
            assert len(list(csv.DictReader(f))) == 2
        expected = json.loads((ROOT / "docs/datasets/final-project/expected_results.json").read_text(encoding="utf-8"))
        fixture = json.loads((ROOT / "docs/datasets/corpus-analysis/sample_media_corpus.json").read_text(encoding="utf-8"))
        ns["selected"] = [r for r in fixture["records"] if r["language"] == "en"]
        exec(compile(cells[3], "<week08-analysis>", "exec"), ns)
        assert ns["results"] == expected["groups"]
        assert len(ns["hits"]) == expected["hit_count"]
        ns["selected"] = []
        exec(compile(cells[3], "<week08-empty>", "exec"), ns)
        assert ns["results"] == [] and ns["hits"] == []
    finally:
        os.chdir(cwd)
print("Week 08 notebook and Python parity checks passed.")
