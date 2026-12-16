"""Reviewed full-study workflow. All row-level outputs stay in a private workspace.

The pilot is exploratory. This module deliberately requires explicit screening decisions
before selection and analysis, and refuses unacknowledged retrieval gaps.
"""
from __future__ import annotations
import argparse
from collections import Counter
import csv
import json
from pathlib import Path
import pandas as pd

import hn_pipeline as h

def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def csv_write(path, rows, fields):
    with Path(path).open("w", newline="", encoding="utf-8") as f:
        writer=csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)

def csv_read(path):
    with Path(path).open(newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

def reviewed(rows, expected, id_field):
    """No implicit inclusion, missing decisions, or silent duplicate rows."""
    decisions={}
    for row in rows:
        key=str(row[id_field]).strip()
        decision=row.get("decision","").strip().lower()
        reason=row.get("reason","").strip()
        if key in decisions or key not in expected:
            raise ValueError(f"Unknown or repeated {id_field}")
        if decision not in ("include","exclude"):
            raise ValueError("Every record needs an explicit include or exclude decision")
        if decision=="exclude" and not reason:
            raise ValueError("Excluded records need a reason")
        decisions[key]={"decision":decision,"reason":reason}
    if set(decisions)!=expected:
        raise ValueError("Review does not cover all records")
    return decisions

def story_sheet(candidates, path):
    rows=[{**c,"queries":"; ".join(c["queries"]),"decision":"","reason":""} for c in candidates]
    csv_write(path, rows, ["story_id","year","quarter","title","reported_comments","queries","decision","reason"])

def comment_sheet(records,path):
    rows=[{**r,"decision":"","reason":""} for r in records]
    csv_write(path, rows, ["comment_id","story_id","year","quarter","depth","text_clean","has_quote","has_code","decision","reason"])

def screen_and_sample(records, decisions, cap=40):
    """Apply language/relevance review before the deterministic per-thread cap."""
    included=[r for r in records if decisions[str(r["comment_id"])]["decision"]=="include"]
    groups={}
    for r in included:
        groups.setdefault(r["story_id"],[]).append(r)
    result=[]
    for group in groups.values():
        result.extend(sorted(group,key=lambda r:h.stable_key(h.SEED,r["comment_id"]))[:cap])
    return result

def review_flow(candidates, selected, records, decisions, sample, coverage, audit):
    rows=[]
    for year in (2024,2025):
        discovered=[r for r in candidates if r["year"]==year]
        chosen=[r for r in selected if r["year"]==year]
        crawled=[r for r in records if r["year"]==year]
        passed=[r for r in crawled if decisions[str(r["comment_id"])]["decision"]=="include"]
        reasons=Counter(decisions[str(r["comment_id"])]["reason"] for r in crawled
                        if decisions[str(r["comment_id"])]["decision"]=="exclude")
        rows.append(dict(year=year,candidate_stories=len(discovered),selected_stories=len(chosen),
                         collected_eligible_comments=len(crawled),reviewed_included_comments=len(passed),
                         sampled_comments=sum(r["year"]==year for r in sample),
                         review_exclusion_counts=dict(reasons),
                         incomplete_search_windows=sum(x["year"]==year and x["status"]!="reported_complete" for x in coverage),
                         incomplete_threads=sum(x["year"]==year and x["status"]!="ok" for x in audit)))
    return rows

def analyze_reviewed(workspace, allow_incomplete=False):
    candidates=load(workspace/"candidates.json")
    collected=load(workspace/"collected.json")
    records=collected["records"]
    decisions=reviewed(csv_read(workspace/"comment_review.csv"),
                       {str(r["comment_id"]) for r in records},"comment_id")
    coverage=candidates["coverage"]
    audit=collected["audit"]
    gaps=any(x["status"]!="reported_complete" for x in coverage) or any(x["status"]!="ok" for x in audit)
    if gaps and not allow_incomplete:
        raise ValueError("Retrieval incomplete. Review coverage/audit; explicitly acknowledge limitations if analyzing.")
    sample=screen_and_sample(records,decisions)
    df=h.frame(sample)
    aggregates=h.analyze(df)
    if any(x["comments"]==0 for x in aggregates):
        raise ValueError("At least one cohort is empty; comparative analysis is undefined.")
    flow=review_flow(candidates["candidates"],collected["selected"],records,decisions,sample,coverage,audit)
    h.write_json(workspace/"screened_records.json",sample)
    restricted=df.loc[~df["duplicate_text"] & ~df["has_quote"]]
    report=dict(mode="reviewed_empirical_sample",seed=h.SEED,known_retrieval_gaps=gaps,
                flow=flow,cohorts=aggregates,sensitivity=h.analyze(restricted),
                limitations=["Query-conditioned sample; not the entire HN population.",
                             "Review decisions and raw text are private; no automatic frame or stance claims.",
                             "Check free-text exclusion reasons and all aggregates before sharing."])
    h.write_json(workspace/"aggregate_review_before_sharing.json",report)
    return report

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage",choices=["story-review","collect","analyze"])
    parser.add_argument("--workspace",type=Path,default=Path(__file__).resolve().parent/"private_data")
    parser.add_argument("--budget",type=int,default=2000)
    parser.add_argument("--max-items",type=int,default=500)
    parser.add_argument("--allow-incomplete",action="store_true")
    args=parser.parse_args()
    w=args.workspace
    w.mkdir(parents=True,exist_ok=True)
    if args.stage=="story-review":
        if (w/"story_review.csv").exists():
            raise FileExistsError("Refusing to overwrite review decisions")
        story_sheet(load(w/"candidates.json")["candidates"],w/"story_review.csv")
        print("Private story review sheet created; complete decision and reason columns.")
    elif args.stage=="collect":
        if (w/"collected.json").exists() or (w/"comment_review.csv").exists():
            raise FileExistsError("Refusing to overwrite collected data or review; use a new workspace for a new run")
        d=load(w/"candidates.json")
        if any(x["status"]!="reported_complete" for x in d["coverage"]) and not args.allow_incomplete:
            raise ValueError("Discovery incomplete; inspect coverage before explicitly accepting gaps")
        candidates=d["candidates"]
        decisions=reviewed(csv_read(w/"story_review.csv"),{str(r["story_id"]) for r in candidates},"story_id")
        selected=h.select(candidates,decisions={k:v["decision"] for k,v in decisions.items()})
        if not selected:
            raise ValueError("No eligible stories after review")
        client=h.Client(w/"cache",budget=args.budget)
        # Keep every acquired eligible record before language/relevance review;
        # sampling cap is applied only after screening.
        records,audit=h.crawl(client,selected,max_items=args.max_items,cap=args.max_items)
        h.write_json(w/"collected.json",dict(selected=selected,records=records,audit=audit))
        comment_sheet(records,w/"comment_review.csv")
        print(f"Private review sheet: {len(records)} candidate comments. Inspect retrieval audit before analysis.")
    else:
        report=analyze_reviewed(w,args.allow_incomplete)
        print("Reviewed aggregate created privately; inspect before publication.")
        for group in report["cohorts"]:
            print(group["year"],group["threads"],group["comments"],group["tokens"])

if __name__=="__main__":
    main()
