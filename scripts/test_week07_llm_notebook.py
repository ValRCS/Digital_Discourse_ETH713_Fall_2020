"""Execute the offline notebook; requires pandas and nbformat."""
import json
import os
import tempfile
from pathlib import Path
from unittest.mock import patch
import nbformat

ROOT = Path(__file__).resolve().parents[1]
def main():
    nb = nbformat.read(ROOT / "OpenAI" / "LLM_Discourse_Analysis_2026.ipynb", as_version=4)
    nbformat.validate(nb)
    namespace = {"display": lambda *args: None}
    previous = Path.cwd()
    with tempfile.TemporaryDirectory() as tmp:
        try:
            os.chdir(tmp)
            with patch("socket.socket.connect", side_effect=AssertionError("Offline notebook attempted network access")):
                for i, cell in enumerate(nb.cells):
                    if cell.cell_type == "code":
                        exec(compile(cell.source, f"cell-{i}", "exec"), namespace)
            assert namespace["LIVE"] is False
            run = json.loads(Path("week07-annotation-run.json").read_text(encoding="utf-8"))
            assert run["metadata"]["mode"] == "offline_fixture"
            assert len(run["records"]) == 48
            assert Path("week07-comparison.csv").is_file()
            # Verify embedded snapshots match the canonical versioned fixtures.
            root = ROOT / "docs" / "datasets" / "sentiment-analysis"
            for var, name in [("corpus","sample_sentiment_corpus.json"),("schema","annotation_schema.json"),
                              ("templates","prompt_templates.json"),("fixtures","sample_llm_annotations.json"),
                              ("challenge","discourse_challenge_corpus.json")]:
                assert namespace[var] == json.loads((root / name).read_text(encoding="utf-8"))
        finally:
            os.chdir(previous)
    print("Week 07 notebook offline execution passed.")

if __name__ == "__main__":
    main()
