import tempfile
import unittest
from pathlib import Path
import full_study as s
import hn_pipeline as h

class StudyTests(unittest.TestCase):
    def test_decisions(self):
        rows=[{"story_id":"1","decision":"include","reason":""},
              {"story_id":"2","decision":"exclude","reason":"irrelevant"}]
        self.assertEqual(s.reviewed(rows,{"1","2"},"story_id")["2"]["decision"],"exclude")
        with self.assertRaises(ValueError): s.reviewed(rows[:1],{"1","2"},"story_id")
        with self.assertRaises(ValueError): s.reviewed(rows+rows[:1],{"1","2"},"story_id")
        with self.assertRaises(ValueError): s.reviewed([{"story_id":"1","decision":"exclude","reason":""}],{"1"},"story_id")
    def test_sample(self):
        rows=[{"story_id":1,"comment_id":i} for i in range(10)]
        d={str(i):{"decision":"exclude" if i==0 else "include","reason":""} for i in range(10)}
        a=s.screen_and_sample(rows,d,cap=3)
        self.assertEqual(len(a),3)
        self.assertNotIn(0,[r["comment_id"] for r in a])
        self.assertEqual(a,s.screen_and_sample(list(reversed(rows)),d,cap=3))
    def test_reviewed_analysis(self):
        with tempfile.TemporaryDirectory() as tmp:
            w=Path(tmp)
            candidates=[dict(story_id=1,year=2024,quarter=1),dict(story_id=2,year=2025,quarter=1)]
            coverage=[dict(year=y,status="reported_complete") for y in (2024,2025)]
            records=[]
            for i,c in enumerate(candidates,1):
                clean=h.clean_html("AI agent review")
                records.append(dict(story_id=i,comment_id=10+i,parent_id=i,year=c["year"],quarter=1,
                                    depth=1,time=h.utc(c["year"]),**clean,tokens=h.tokenize(clean["text_clean"])))
            audit=[dict(year=y,status="ok") for y in (2024,2025)]
            h.write_json(w/"candidates.json",dict(candidates=candidates,coverage=coverage))
            h.write_json(w/"collected.json",dict(selected=candidates,records=records,audit=audit))
            s.csv_write(w/"comment_review.csv",[dict(comment_id=11,decision="include",reason=""),
                                             dict(comment_id=12,decision="include",reason="")],["comment_id","decision","reason"])
            r=s.analyze_reviewed(w)
            self.assertEqual([x["comments"] for x in r["cohorts"]],[1,1])
            self.assertEqual(r["flow"][0]["sampled_comments"],1)
            coverage[0]["status"]="truncated"
            h.write_json(w/"candidates.json",dict(candidates=candidates,coverage=coverage))
            with self.assertRaises(ValueError): s.analyze_reviewed(w)
            self.assertTrue(s.analyze_reviewed(w,allow_incomplete=True)["known_retrieval_gaps"])

if __name__=="__main__": unittest.main()
