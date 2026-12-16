"""Run both notebooks from a fresh namespace; compare default evidence with Week 06 fixture."""
import json, os, tempfile, math
from pathlib import Path
import nbformat
import matplotlib
matplotlib.use("Agg")
ROOT = Path(__file__).resolve().parents[1]
def run(name):
    nb = nbformat.read(ROOT / name, as_version=4)
    nbformat.validate(nb)
    ns = {}
    for i, cell in enumerate(nb.cells):
        if cell.cell_type == "code":
            exec(compile(cell.source, f"{name}:{i}", "exec"), ns)
    return ns
cwd = Path.cwd()
with tempfile.TemporaryDirectory() as tmp:
    try:
        os.chdir(tmp)
        ns = run("Digital_Discourse_Final_Project_2026.ipynb")
        actual = json.loads((ROOT / "docs/datasets/corpus-analysis/sample_media_corpus.json").read_text(encoding="utf-8"))
        assert ns["fixture"] == actual
        expected = json.loads((ROOT / "docs/datasets/final-project/expected_results.json").read_text(encoding="utf-8"))
        for g in expected["groups"]:
            row = ns["summary"].loc[g["source"]]
            assert row["documents"] == g["documents"]
            assert row["total_tokens"] == g["tokens"]
            assert row["term_hits"] == g["count"]
            assert math.isclose(row["rate_per_1000"], g["per1000"])
        assert len(ns["kwic"]) == expected["hit_count"]
        assert Path("week08_outputs/manifest.json").is_file()
        assert Path("week08_outputs/term_rates.csv").is_file()
        template = run("Digital_Discourse_Project_Template_2026.ipynb")
        assert len(template["df"]) == 2
    finally:
        os.chdir(cwd)
print("Week 08 worked example and template passed.")
