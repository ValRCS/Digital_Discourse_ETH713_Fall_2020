"""Execute the offline notebook in a clean directory, with external calls blocked."""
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
    # Verify the static, notebook-linked workflow diagram without network access.
    import xml.etree.ElementTree as ET
    asset = ROOT / "docs/assets/img/week07_llm_workflow.svg"
    diagram = ET.parse(asset).getroot()
    ns = {"s": "http://www.w3.org/2000/svg"}
    assert diagram.tag == "{http://www.w3.org/2000/svg}svg"
    assert [g.attrib["id"] for g in diagram.findall("s:g", ns)] == [f"stage-{i}" for i in range(1, 9)]
    assert len(diagram.findall("s:path", ns)) == 7
    overview = next(i for i, c in enumerate(nb.cells) if c.id == "week07-workflow-overview")
    assert nb.cells[overview].cell_type == "markdown"
    assert "https://raw.githubusercontent.com/ValRCS/Digital_Discourse_ETH713_Fall_2020/main/docs/assets/img/week07_llm_workflow.svg" in nb.cells[overview].source
    assert nb.cells[overview + 1].source.startswith("## 5. Technical aside")
    print("Week 07 workflow diagram XML, stages, link and notebook placement passed.")
    namespace = {"display": lambda *args: None}
    previous = Path.cwd()
    with tempfile.TemporaryDirectory() as tmp:
        try:
            os.chdir(tmp)
            with patch("socket.socket.connect", side_effect=AssertionError("Offline notebook attempted network access")), patch("getpass.getpass", side_effect=AssertionError("Offline notebook requested credentials")):
                for i, cell in enumerate(nb.cells):
                    if cell.cell_type == "code":
                        exec(compile(cell.source, f"cell-{i}", "exec"), namespace)
            for flag in ["RUN_LIVE_DEMO", "RUN_LIVE_STRUCTURED", "RUN_LIVE_BATCH", "RUN_LIVE_EMBEDDING"]:
                assert namespace[flag] is False
            assert namespace["plain_mode"] == namespace["structured_mode"] == "offline_fixture"
            assert namespace["validate_annotation"](namespace["annotation"], namespace["demo"]["text"]) == []
            assert len(namespace["mini_records"]) == 8
            assert {(r["language"],r["annotation"]["label"]) for r in namespace["mini_records"]} == {(l,c) for l in ["en","lv"] for c in namespace["LABELS"]}
            assert set(namespace["results"].loc[namespace["results"].language=="all","n"]) == {8}
            run = json.loads(Path("week07-annotation-run.json").read_text(encoding="utf-8"))
            assert run["metadata"]["mode"] == "offline_fixture"
            assert len(run["records"]) == len(run["metadata"]["planned_ids"]) == 8
            assert len(json.loads(Path("week07-full-simulation.json").read_text(encoding="utf-8"))["records"]) == 48
            assert Path("week07-comparison.csv").is_file() and Path("week07-annotation-table.csv").is_file()
            root = ROOT / "docs" / "datasets" / "sentiment-analysis"
            for var, name in [("corpus","sample_sentiment_corpus.json"),("schema","annotation_schema.json"),
                              ("templates","prompt_templates.json"),("fixtures","sample_llm_annotations.json"),
                              ("challenge","discourse_challenge_corpus.json")]:
                assert namespace[var] == json.loads((root / name).read_text(encoding="utf-8"))
            for language in ["en","lv"]:
                assert namespace["lexicons"][language] == json.loads((root / f"lexicon_{language}.json").read_text(encoding="utf-8"))["weights"]
            # Mock a real response without network or credentials.
            namespace["RUN_LIVE_BATCH"] = True
            r = namespace["mini_records"][0]
            raw = {"model":"mock", "usage":{"total_tokens":12},
                   "choices":[{"finish_reason":"stop","message":{"content":json.dumps({"label":"neutral","annotations":[]})}}]}
            namespace["http_request"] = lambda *args, **kwargs: raw
            item = namespace["annotate_live"](r, "fake-test-key", "mock-run")
            assert item["status"] == "ok" and item["request_sha256"] and "fake-test-key" not in json.dumps(item)
            raw["choices"][0]["message"]["content"] = "{bad"
            assert namespace["annotate_live"](r, "fake-test-key", "mock-run")["status"] == "invalid"
            raw["choices"][0]["finish_reason"] = "length"
            assert namespace["annotate_live"](r, "fake-test-key", "mock-run")["status"] == "error"
        finally:
            os.chdir(previous)
    print("Week 07 v2.1 notebook offline execution and mocked live cases passed.")

if __name__ == "__main__":
    main()
