"""Dependency-free static checks for the course website. Run from any directory."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import sys
import json

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
REPO = "ValRCS/Digital_Discourse_ETH713_Fall_2020"
EXPECTED = (
    "01-python-introduction", "02-notebooks-libraries", "03-text-processing",
    "04-json-apis", "05-web-scraping", "06-corpus-analysis",
    "07-sentiment-analysis", "08-final-project",
)

class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.duplicates = set()
        self.links = []
        self.main = 0
        self.h1 = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            if a["id"] in self.ids:
                self.duplicates.add(a["id"])
            self.ids.add(a["id"])
        self.main += tag == "main"
        self.h1 += tag == "h1"
        for key in ("href", "src"):
            if a.get(key):
                self.links.append(a[key])

def main():
    problems = []
    pages = {}
    for path in sorted(DOCS.rglob("*.html")):
        p = Page()
        p.feed(path.read_text(encoding="utf-8"))
        p.close()
        pages[path.resolve()] = p
        if p.duplicates:
            problems.append(f"{path}: duplicate IDs {p.duplicates}")
        if p.main != 1 or p.h1 != 1 or "main" not in p.ids:
            problems.append(f"{path}: expected one main and h1, and main ID")
    for slug in EXPECTED:
        if not (DOCS / "lessons" / slug / "index.html").is_file():
            problems.append(f"Missing lesson {slug}")
    for name in (".nojekyll", "index.html", "README.md"):
        if not (DOCS / name).is_file():
            problems.append(f"Missing docs/{name}")
    checked = 0
    for path, p in pages.items():
        for link in p.links:
            u = urlsplit(link)
            if u.scheme or u.netloc:
                prefixes = (
                    (f"https://github.com/{REPO}/blob/main/", ""),
                    (f"https://colab.research.google.com/github/{REPO}/blob/main/", ".ipynb"),
                )
                for prefix, suffix in prefixes:
                    if link.startswith(prefix):
                        target = ROOT / unquote(u.path.split("/blob/main/", 1)[1])
                        checked += 1
                        if not target.is_file() or (suffix and target.suffix != suffix):
                            problems.append(f"{path}: missing canonical target {link}")
                continue
            checked += 1
            if u.path.startswith("/"):
                problems.append(f"{path}: root-relative link {link}")
                continue
            target = (path.parent / unquote(u.path)).resolve() if u.path else path
            if target.is_dir():
                target = target / "index.html"
            if not target.is_relative_to(DOCS.resolve()) or not target.is_file():
                problems.append(f"{path}: broken or escaping link {link}")
            elif u.fragment and target in pages and unquote(u.fragment) not in pages[target].ids:
                problems.append(f"{path}: missing anchor {link}")
    for name in ("articles", "quotes", "table", "nested_articles"):
        canonical = ROOT / "WebScraping" / "fixtures" / f"sample_{name}.html"
        published = DOCS / "datasets" / "web-scraping" / f"sample_{name}.html.txt"
        if not published.is_file() or not canonical.is_file() or published.read_bytes() != canonical.read_bytes():
            problems.append(f"Week 05 fixture mismatch: {name}")
    archive = DOCS / "playground" / "dynamic-archive"
    for name in ("index.html", "archive.js", "archive.css", "archive.json", "README.md"):
        if not (archive / name).is_file():
            problems.append(f"Missing dynamic archive resource: {name}")
    try:
        records = json.loads((archive / "archive.json").read_text(encoding="utf-8"))
        if len(records) != 9 or len({r["id"] for r in records}) != 9:
            problems.append("Dynamic archive must contain nine unique records")
        if not all(set(r) == {"id", "title", "year", "category"} for r in records):
            problems.append("Unexpected archive schema")
    except (OSError, ValueError, TypeError, KeyError) as exc:
        problems.append(f"Invalid archive fixture: {exc}")
    for name in ("sample_records.json", "sample_api_response.json"):
        canonical = ROOT / "JSON_APIs" / "fixtures" / name
        published = DOCS / "datasets" / "json-apis" / name
        if not published.is_file() or not canonical.is_file() or published.read_bytes() != canonical.read_bytes():
            problems.append(f"Week 04 fixture mismatch: {name}")
    corpus_folder = DOCS / "datasets" / "corpus-analysis"
    try:
        corpus = json.loads((corpus_folder / "sample_media_corpus.json").read_text(encoding="utf-8"))
        records = corpus["records"]
        if len(records) != 24 or len({r["id"] for r in records}) != 24:
            problems.append("Week 06 must contain 24 unique documents")
        if corpus["metadata"]["source_kind"] != "synthetic_fixture":
            problems.append("Week 06 fixture provenance missing")
        for lang in ("en", "lv"):
            for source in ("Environmental bulletin", "Business bulletin"):
                subset = [r for r in records if r["language"] == lang and r["metadata"]["source"] == source]
                if len(subset) != 6 or any(not r["text"] for r in subset):
                    problems.append(f"Week 06 fixture imbalance: {lang} {source}")
        json.loads((corpus_folder / "expected_results.json").read_text(encoding="utf-8"))
    except (OSError, ValueError, TypeError, KeyError) as exc:
        problems.append(f"Invalid Week 06 fixture: {exc}")
    text_folder = DOCS / "datasets" / "text-processing"
    try:
        text_data = json.loads((text_folder / "synthetic_samples.json").read_text(encoding="utf-8"))
        if {r["id"] for r in text_data["records"]} != {"alice", "veidenbaums"} or len(text_data["synthetic"]) != 2:
            problems.append("Week 03 sample schema mismatch")
        for r in text_data["records"]:
            body = "\n".join(s["text"] for s in r["segments"] if s["kind"] == "body")
            if (text_folder / (r["id"] + "_excerpt.txt")).read_text(encoding="utf-8") != body + "\n":
                problems.append(f"Week 03 excerpt mismatch: {r['id']}")
        if not text_data["source_revision"]:
            problems.append("Week 03 source revision missing")
    except (OSError, ValueError, TypeError, KeyError) as exc:
        problems.append(f"Invalid Week 03 fixture: {exc}")
    project = DOCS / "datasets" / "final-project"
    for name in ("research_plan.md", "corpus_manifest.json", "data_dictionary.csv",
                 "analysis_log.md", "reproducibility_checklist.md", "report_outline.md", "README.md"):
        if not (project / "templates" / name).is_file():
            problems.append(f"Missing Week 08 template: {name}")
    try:
        manifest = json.loads((project / "templates" / "corpus_manifest.json").read_text(encoding="utf-8"))
        expected = json.loads((project / "expected_results.json").read_text(encoding="utf-8"))
        if manifest["schema_version"] != 1 or manifest["document_count"] is not None:
            problems.append("Invalid Week 08 manifest template")
        if expected["hit_count"] != sum(g["count"] for g in expected["groups"]):
            problems.append("Invalid Week 08 expected results")
        notebook = json.loads((ROOT / "Digital_Discourse_Final_Project_2026.ipynb").read_text(encoding="utf-8"))
        if notebook["nbformat"] != 4 or not any(c["cell_type"] == "code" for c in notebook["cells"]):
            problems.append("Invalid Week 08 notebook")
    except (OSError, ValueError, TypeError, KeyError) as exc:
        problems.append(f"Invalid Week 08 resource: {exc}")
    if not pages:
        problems.append("No HTML pages found")
    print(f"Checked {len(pages)} HTML pages and {checked} local/canonical references.")
    if problems:
        print("\n".join(problems))
        return 1
    print("Static checks passed. External availability and browser behavior are not tested.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
