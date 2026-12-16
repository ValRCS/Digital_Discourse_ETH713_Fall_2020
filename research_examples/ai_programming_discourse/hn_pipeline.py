"""HN discourse research pipeline. Live network access is explicit; local caches are private."""
from __future__ import annotations
import argparse
from collections import Counter, deque
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import random
import re
import time
import unicodedata

from bs4 import BeautifulSoup
import pandas as pd
import requests

SEARCH = "https://hn.algolia.com/api/v1/search_by_date"
ITEM = "https://hacker-news.firebaseio.com/v0/item/{}.json"
PILOT_MIN_COMMENTS = 10
QUERIES = ("AI coding", "AI programming", "coding assistant", "Copilot", "AI code generation", "coding agent")
SEED = 20261216
DAY = 86400
TERMS = ("ai", "assistant", "agent", "agents", "copilot", "developer", "developers",
         "programmer", "programmers", "productivity", "trust", "review", "test",
         "testing", "error", "errors", "autonomous", "autonomy", "human", "can", "must")
STOP = set("a an and are as at be by for from in is it of on or that the this to was were with".split())

def utc(year, month=1, day=1):
    return int(datetime(year, month, day, tzinfo=timezone.utc).timestamp())

def quarters(year):
    return [(utc(year, m), utc(year+1) if m == 10 else utc(year, m+3))
            for m in (1, 4, 7, 10)]

def cohort(timestamp):
    return datetime.fromtimestamp(timestamp, timezone.utc).year

def stable_key(seed, item_id):
    return hashlib.sha256(f"{seed}:{item_id}".encode()).hexdigest()

def write_json(path, obj):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(obj, ensure_ascii=False, indent=2, allow_nan=False), encoding="utf-8")
    tmp.replace(path)

class FetchFailure(Exception):
    pass

class Client:
    """Bounded HTTP client. Cache excludes usernames; never print response bodies."""
    def __init__(self, cache, budget=500, delay=.2, attempts=3, session=None):
        self.cache = Path(cache)
        self.budget, self.delay, self.attempts = budget, delay, attempts
        self.session = session or requests.Session()
        self.session.headers.update({"User-Agent": "DE0823-academic-discourse-pilot/1.0"})
        self.calls = 0
        self.stats = Counter()

    def get(self, url, params=None):
        if not (url == SEARCH or url.startswith("https://hacker-news.firebaseio.com/v0/item/")):
            raise ValueError("Unexpected endpoint")
        key = hashlib.sha256(json.dumps([url, params], sort_keys=True).encode()).hexdigest()
        path = self.cache / (key + ".json")
        if path.exists():
            self.stats["cache_hit"] += 1
            return json.loads(path.read_text(encoding="utf-8"))["data"]
        for attempt in range(self.attempts):
            if self.calls >= self.budget:
                self.stats["budget_exhausted"] += 1
                raise FetchFailure("budget_exhausted")
            self.calls += 1
            try:
                time.sleep(self.delay)
                r = self.session.get(url, params=params, timeout=(5, 15))
                if r.status_code == 429 or r.status_code >= 500:
                    raise requests.HTTPError("retryable status", response=r)
                r.raise_for_status()
                raw = r.json()
                # Persist only fields used in the project; no profile information.
                if url == SEARCH:
                    if not isinstance(raw, dict) or not isinstance(raw.get("hits"), list):
                        raise ValueError("unexpected search response")
                    data = {k: raw.get(k) for k in ("nbHits", "nbPages", "page", "hitsPerPage", "exhaustiveNbHits")}
                    data["hits"] = [{k: h.get(k) for k in ("objectID", "title", "created_at_i", "num_comments")}
                                    for h in raw["hits"] if isinstance(h, dict)]
                else:
                    if raw is not None and not isinstance(raw, dict):
                        raise ValueError("unexpected item response")
                    data = None if raw is None else {k: raw[k] for k in
                        ("id", "type", "time", "parent", "kids", "text", "title", "deleted", "dead")
                        if k in raw}
                write_json(path, {"retrieved_at": datetime.now(timezone.utc).isoformat(),
                                  "url": url, "params": params, "data": data})
                self.stats["ok"] += 1
                return data
            except requests.HTTPError as exc:
                status = exc.response.status_code if exc.response is not None else 0
                self.stats[f"http_{status}"] += 1
                if status != 429 and status < 500:
                    raise FetchFailure(f"http_{status}") from None
                retry_after = exc.response.headers.get("Retry-After", "") if exc.response is not None else ""
                if retry_after.isdigit() and int(retry_after) > 30:
                    raise FetchFailure("retry_after_exceeds_budget") from None
                wait = max(2**attempt, int(retry_after) if retry_after.isdigit() else 0)
            except (requests.RequestException, ValueError):
                self.stats["network_or_json_error"] += 1
                wait = 2**attempt
            if attempt + 1 < self.attempts:
                time.sleep(wait)
        raise FetchFailure("retry_exhausted")

def discover(client, pilot=False, max_pages=10):
    """Pilot: first page of a fixed query in two quarters/year.
    Full discovery: date windows subdivided if result cap prevents enumeration.
    Returns local candidates and aggregate coverage records; no implied complete census.
    """
    candidates, coverage = {}, []
    def window(query, year, quarter, lo, hi):
        params = dict(query=query, tags="story", numericFilters=f"created_at_i>={lo},created_at_i<{hi}",
                      hitsPerPage=100 if not pilot else 50, page=0)
        if pilot:
            params["numericFilters"] += f",num_comments>={PILOT_MIN_COMMENTS}"
        try:
            first = client.get(SEARCH, params)
        except FetchFailure as exc:
            coverage.append(dict(year=year, quarter=quarter, query=query, status=str(exc), found=0))
            return
        pages = first.get("nbPages")
        hits = first.get("nbHits")
        if not isinstance(pages, int) or not isinstance(hits, int):
            coverage.append(dict(year=year, quarter=quarter, query=query, status="invalid_counts", found=0))
            return
        # The API may cap accessible pages even if reported hits are higher.
        truncated = pages > max_pages or hits > pages * params["hitsPerPage"] or first.get("exhaustiveNbHits") is False
        if not pilot and truncated and hi-lo > DAY:
            mid = (lo+hi)//2
            window(query, year, quarter, lo, mid)
            window(query, year, quarter, mid, hi)
            return
        n = 1 if pilot else min(max_pages, max(1, pages))
        retrieved = []
        status = "pilot_first_page" if pilot else ("truncated" if truncated else "reported_complete")
        for page in range(n):
            try:
                data = first if page == 0 else client.get(SEARCH, {**params, "page": page})
            except FetchFailure as exc:
                status = str(exc)
                break
            retrieved.extend(data["hits"])
        for hit in retrieved:
            try:
                item_id, ts = int(hit["objectID"]), int(hit["created_at_i"])
            except (ValueError, TypeError, KeyError):
                continue
            if not lo <= ts < hi:
                continue
            c = candidates.setdefault(item_id, dict(story_id=item_id, year=year, quarter=quarter,
                    story_time=ts, title=hit.get("title") or "",
                    reported_comments=hit.get("num_comments"), queries=[]))
            if query not in c["queries"]:
                c["queries"].append(query)
        coverage.append(dict(year=year, quarter=quarter, query=query, status=status,
                             reported_hits=hits, reported_pages=pages, found=len(retrieved)))
    for year in (2024, 2025):
        for i, (lo, hi) in enumerate(quarters(year), 1):
            if pilot and i not in (1, 3):
                continue
            for query in (("AI coding",) if pilot else QUERIES):
                if client.calls >= client.budget:
                    coverage.append(dict(year=year, quarter=i, query=query, status="budget_exhausted", found=0))
                    continue
                window(query, year, i, lo, hi)
    return list(candidates.values()), coverage

def pilot_candidate(c):
    """Mechanical title screen for the feasibility pilot only, not human relevance review."""
    t = c["title"].lower()
    return bool(isinstance(c.get("reported_comments"), int) and c["reported_comments"] >= PILOT_MIN_COMMENTS and
                re.search(r"\b(ai|llm|gpt|copilot|claude)\b", t) and
                re.search(r"\b(cod\w*|program\w*|develop\w*|software)\b", t))

def select(candidates, pilot=False, decisions=None):
    """Full cohort requires explicit reviewed decisions, never implicit inclusion."""
    if not pilot and decisions is None:
        raise ValueError("Full selection requires reviewed decisions keyed by story ID")
    strata = {}
    for c in candidates:
        eligible = pilot_candidate(c) if pilot else decisions.get(str(c["story_id"])) == "include"
        if eligible:
            strata.setdefault((c["year"], c["quarter"]), []).append(c)
    selected = []
    for key, group in sorted(strata.items()):
        selected.extend(sorted(group, key=lambda x: stable_key(SEED, x["story_id"]))[:1 if pilot else 6])
    return selected

def clean_html(raw):
    """Separate author wording from explicit quotation/code elements.
    HN may encode quotes in plain text; flag rather than silently erase them.
    """
    if not isinstance(raw, str):
        return None
    soup = BeautifulSoup(raw, "html.parser")
    has_quote = bool(soup.find("blockquote")) or bool(re.search(r"(?m)^\s*(?:>|&gt;)", raw))
    has_code = bool(soup.find(["pre", "code"]))
    for tag in soup.find_all(["script", "style", "blockquote", "pre", "code"]):
        tag.decompose()
    text = unicodedata.normalize("NFC", soup.get_text(" ", strip=True))
    text = re.sub(r"https?://\S+", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return dict(text_clean=text, has_quote=has_quote, has_code=has_code)

def tokenize(text):
    return re.findall(r"[^\W_]+(?:'[^\W_]+)?", unicodedata.normalize("NFC", text).lower(), flags=re.UNICODE)

def crawl(client, selected, max_items=35, cap=20):
    """Breadth-first traversal with explicit incompleteness and deterministic sampling."""
    records, audit = [], []
    for c in selected:
        story_id = c["story_id"]
        a = dict(year=c["year"], quarter=c["quarter"], visited=0, eligible=0, sampled=0,
                 pending=0, failed=0, status="ok", exclusions={})
        excluded = Counter()
        try:
            root = client.get(ITEM.format(story_id))
        except FetchFailure:
            a.update(status="root_fetch_failed", failed=1)
            audit.append(a)
            continue
        if not root or root.get("type") != "story" or root.get("id") != story_id or root.get("dead") or root.get("deleted"):
            a["status"] = "root_unavailable"
            audit.append(a)
            continue
        if not isinstance(root.get("time"), int) or cohort(root["time"]) != c["year"]:
            a["status"] = "root_date_mismatch"
            audit.append(a)
            continue
        queue = deque((kid, story_id, 1) for kid in root.get("kids", []) if isinstance(kid, int))
        seen, eligible = set(), []
        while queue and a["visited"] < max_items:
            item_id, expected_parent, depth = queue.popleft()
            if item_id in seen:
                excluded["repeated_id"] += 1
                continue
            seen.add(item_id)
            a["visited"] += 1
            try:
                item = client.get(ITEM.format(item_id))
            except FetchFailure:
                a["failed"] += 1
                excluded["fetch_failed"] += 1
                if client.calls >= client.budget:
                    break
                continue
            if not item:
                excluded["unavailable"] += 1
                continue
            # Traverse known descendants even when a parent is deleted; never recover deleted text.
            queue.extend((kid, item_id, depth+1) for kid in item.get("kids", []) if isinstance(kid, int))
            if item.get("type") != "comment" or item.get("id") != item_id:
                excluded["invalid_item"] += 1
                continue
            if item.get("parent") != expected_parent:
                excluded["parent_mismatch"] += 1
                continue
            if item.get("deleted") or item.get("dead"):
                excluded["deleted_or_dead"] += 1
                continue
            ts = item.get("time")
            if not isinstance(ts, int) or not root["time"] <= ts < root["time"]+14*DAY:
                excluded["outside_window_or_missing_date"] += 1
                continue
            cleaned = clean_html(item.get("text"))
            if not cleaned or not cleaned["text_clean"]:
                excluded["missing_or_empty_text"] += 1
                continue
            tokens = tokenize(cleaned["text_clean"])
            if not tokens:
                excluded["no_tokens"] += 1
                continue
            eligible.append(dict(story_id=story_id, comment_id=item_id, parent_id=expected_parent,
                                 year=c["year"], quarter=c["quarter"], depth=depth, time=ts,
                                 **cleaned, tokens=tokens))
        a["pending"] = len(queue)
        if queue or a["failed"]:
            a["status"] = "incomplete"
        a["eligible"] = len(eligible)
        sample = sorted(eligible, key=lambda r: stable_key(SEED, r["comment_id"]))[:cap]
        a["sampled"] = len(sample)
        a["exclusions"] = dict(excluded)
        records.extend(sample)
        audit.append(a)
    return records, audit

def frame(records):
    """Keep distinct comment IDs; flag duplicate text, don't silently drop repeated discourse."""
    cols = ["story_id","comment_id","parent_id","year","quarter","depth","time","text_clean","has_quote","has_code","tokens"]
    df = pd.DataFrame(records, columns=cols)
    if df["comment_id"].duplicated().any():
        raise ValueError("Duplicate comment identifiers across selected threads")
    df["token_count"] = df["tokens"].map(len)
    df["duplicate_text"] = df["text_clean"].duplicated(keep=False)
    return df

def analyze(df):
    """Public-safe aggregates. No user names, IDs, verbatim comments or arbitrary rare phrases."""
    rows = []
    for year in (2024, 2025):
        group = df[df["year"] == year]
        counts = Counter(t for toks in group["tokens"] for t in toks)
        total = int(group["token_count"].sum())
        thread_rates = {}
        for term in TERMS:
            vals = []
            for _, thread in group.groupby("story_id"):
                den = int(thread["token_count"].sum())
                if den:
                    vals.append(1000*sum(ts.count(term) for ts in thread["tokens"])/den)
            thread_rates[term] = round(sum(vals)/len(vals), 4) if vals else None
        rows.append(dict(year=year, threads=int(group["story_id"].nunique()), comments=len(group),
                         tokens=total, quoted=int(group["has_quote"].sum()), code=int(group["has_code"].sum()),
                         duplicate_text_flags=int(group["duplicate_text"].sum()),
                         terms={t: dict(count=counts[t], per1000=round(1000*counts[t]/total,4) if total else None,
                                        thread_mean_per1000=thread_rates[t]) for t in TERMS}))
    return rows

def ngrams(df, n=2, limit=15):
    """Local only: preserve document boundaries."""
    result = {}
    for year, group in df.groupby("year"):
        counts = Counter(tuple(tokens[i:i+n]) for tokens in group["tokens"] for i in range(len(tokens)-n+1))
        result[int(year)] = counts.most_common(limit)
    return result

def kwic(df, term, window=5):
    """Local only: concordance with context and stable IDs."""
    hits = []
    for row in df.itertuples():
        for i, token in enumerate(row.tokens):
            if token == term:
                hits.append(dict(year=row.year, comment_id=row.comment_id, story_id=row.story_id,
                    left=" ".join(row.tokens[max(0,i-window):i]), term=token,
                    right=" ".join(row.tokens[i+1:i+window+1])))
    return pd.DataFrame(hits, columns=["year","comment_id","story_id","left","term","right"])

def run_pilot(cache, output, budget=200):
    client = Client(cache, budget=budget, delay=.15, attempts=2)
    candidates, coverage = discover(client, pilot=True)
    selected = select(candidates, pilot=True)
    records, audit = crawl(client, selected, max_items=30, cap=20)
    df = frame(records)
    result = dict(mode="live_exploratory_pilot", retrieved_at=datetime.now(timezone.utc).isoformat(),
                  seed=SEED, search_query="AI coding", min_reported_comments=PILOT_MIN_COMMENTS, candidate_count=len(candidates),
                  selected_count=len(selected), search_coverage=coverage, thread_audit=audit,
                  http_attempts=client.calls, request_statistics=dict(client.stats), cohorts=analyze(df),
                  limitations=["First-page title screen and minimum 10 indexed comments; active discussions only, not independently reviewed or representative.",
                    "Bounded breadth-first retrieval may overrepresent early/display-ordered comments.",
                    "No language screening or human frame annotation; lexical evidence only.",
                    "Code/explicit blockquotes excluded; plain-text quotations may remain.",
                    "No comment text, usernames, IDs or arbitrary phrases in this output."])
    write_json(output, result)
    print("PILOT_AGGREGATE_JSON_BEGIN")
    print(json.dumps(result, ensure_ascii=False, allow_nan=False))
    print("PILOT_AGGREGATE_JSON_END")
    return result

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["pilot", "discover"])
    parser.add_argument("--cache", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--budget", type=int, default=200)
    args = parser.parse_args()
    if args.mode == "pilot":
        run_pilot(args.cache, args.output, args.budget)
    else:
        client = Client(args.cache, budget=args.budget)
        candidates, coverage = discover(client)
        write_json(args.output, dict(candidates=candidates, coverage=coverage))
        print(f"Local discovery: {len(candidates)} candidates; review before full collection.")

if __name__ == "__main__":
    main()
