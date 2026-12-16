"""Offline regression checks for the acquisition/cleaning/analysis functions."""
import math
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parent))
import hn_pipeline as h

class FakeClient:
    calls = 0
    budget = 100
    def __init__(self, items): self.items = items
    def get(self, url, params=None):
        if url == h.SEARCH:
            return dict(nbPages=1, nbHits=1, exhaustiveNbHits=True, hits=[
                dict(objectID="1", title="AI coding discussion", created_at_i=h.utc(2024), num_comments=20)])
        return self.items[int(url.split("/")[-1].split(".")[0])]

class Tests(unittest.TestCase):
    def test_clean(self):
        c = h.clean_html("<p>AI &amp; coding</p><blockquote>quote</blockquote><pre><code>secret code</code></pre><p>not bad</p>")
        self.assertEqual(c["text_clean"], "AI & coding not bad")
        self.assertTrue(c["has_quote"] and c["has_code"])
        self.assertEqual(h.tokenize("A\u0304bols"), ["ābols"])
        self.assertIsNone(h.clean_html(None))
    def test_discovery(self):
        c, audit = h.discover(FakeClient({}), pilot=True)
        self.assertEqual(len(c), 1)
        self.assertEqual(len(audit), 4)
        self.assertEqual(len(h.select(c, pilot=True)), 1)
        self.assertEqual(h.select([{**c[0], "reported_comments": 1}], pilot=True), [])
        with self.assertRaises(ValueError): h.select(c)
        self.assertEqual(h.select(c, decisions={"1":"exclude"}), [])
    def test_crawl(self):
        ts = h.utc(2024)
        items = {
            1: dict(id=1,type="story",time=ts,kids=[2,3,4,5,2]),
            2: dict(id=2,type="comment",time=ts+1,parent=1,text="<p>AI agent</p>",kids=[6]),
            3: dict(id=3,type="comment",time=ts+2,parent=1,deleted=True,kids=[]),
            4: dict(id=4,type="comment",time=ts+3,parent=1,text="<code>only code</code>"),
            5: dict(id=5,type="comment",time=ts+20*h.DAY,parent=1,text="outside"),
            6: dict(id=6,type="comment",time=ts+4,parent=2,text="agent review"),
        }
        records,audit=h.crawl(FakeClient(items),[dict(story_id=1,year=2024,quarter=1)],max_items=20,cap=20)
        self.assertEqual(len(records),2)
        self.assertEqual(audit[0]["exclusions"]["deleted_or_dead"],1)
        self.assertEqual(audit[0]["exclusions"]["missing_or_empty_text"],1)
        self.assertEqual(audit[0]["exclusions"]["outside_window_or_missing_date"],1)
        self.assertEqual(audit[0]["exclusions"]["repeated_id"],1)
        df=h.frame(records)
        r=h.analyze(df)
        self.assertEqual(r[0]["tokens"],4)
        self.assertEqual(r[0]["terms"]["agent"]["per1000"],500)
        self.assertIsNone(r[1]["terms"]["agent"]["per1000"])
        self.assertEqual(len(h.kwic(df,"agent")),2)
        self.assertEqual(dict(h.ngrams(df)[2024]),{("ai","agent"):1,("agent","review"):1})
        _, incomplete=h.crawl(FakeClient(items),[dict(story_id=1,year=2024,quarter=1)],max_items=1)
        self.assertEqual(incomplete[0]["status"],"incomplete")
        with self.assertRaises(ValueError): h.frame(records+records[:1])
    def test_empty(self):
        self.assertEqual(h.analyze(h.frame([]))[0]["comments"],0)
        self.assertTrue(h.kwic(h.frame([]),"agent").empty)
    def test_cache_and_retry(self):
        from unittest.mock import Mock
        import requests
        with tempfile.TemporaryDirectory() as d:
            session=Mock()
            response=Mock(status_code=200)
            response.json.return_value={"id":1,"type":"story","time":h.utc(2024),"by":"not retained"}
            session.get.side_effect=[requests.Timeout(),response]
            c=h.Client(d,budget=2,delay=0,attempts=2,session=session)
            with patch.object(h.time,"sleep"):
                data=c.get(h.ITEM.format(1))
                self.assertNotIn("by",data)
                self.assertEqual(c.calls,2)
                self.assertEqual(c.get(h.ITEM.format(1)),data)
                with self.assertRaises(h.FetchFailure): c.get(h.ITEM.format(2))

if __name__=="__main__": unittest.main()
