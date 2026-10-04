import json
from datetime import datetime, timezone
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from discovery_queue import DiscoveryQueue

class DiscoveryQueueTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.root=Path(self.tmp.name)
        (self.root/"docs").mkdir()
        self.base={
          "version":1,
          "selection_reason":"test",
          "execution":{"model":"Sol","max_leads":7,"max_workers":49},
          "items":[{
            "id":"q","kind":"explore","state":"ready",
            "question":"What changes?","next_step":"Test one relation.",
            "stop_when":"One result.","context":[],
            "output":"research/experiments/q","workers":1
          }]
        }
        self.write()
    def tearDown(self): self.tmp.cleanup()
    def write(self):
        (self.root/"docs/discovery-queue.json").write_text(json.dumps(self.base))
    def test_question_needs_no_route_or_consumer(self):
        q=DiscoveryQueue(self.root)
        self.assertTrue(q.status()["questions"][0]["runnable"])
    def test_dispatch_without_runtime_launches_nothing(self):
        q=DiscoveryQueue(self.root)
        out=q.dispatch(None)
        self.assertEqual(out["proposed"],[])
        self.assertEqual(out["agents_launched"],0)
        self.assertEqual(out["reservations_made"],0)
    def test_fresh_runtime_proposes_small_team(self):
        q=DiscoveryQueue(self.root)
        runtime={"observed_at":datetime.now(timezone.utc).isoformat(),"running":[]}
        out=q.dispatch(runtime)
        self.assertEqual([(x["id"],x["workers"]) for x in out["proposed"]],[("q",1)])
        self.assertEqual(out["agents_launched"],0)
    def test_math_requirement_is_explicit(self):
        self.base["items"][0]["requires"]=["UNPROVED"]; self.write()
        q=DiscoveryQueue(self.root,lambda _:False)
        row=q.status()["questions"][0]
        self.assertFalse(row["runnable"]); self.assertIn("unaccepted-premise:UNPROVED",row["blocked_by"])
    def test_logistical_after_is_not_math_acceptance(self):
        self.base["items"].insert(0,{
          "id":"a","kind":"explore","state":"done","question":"a","next_step":"a",
          "stop_when":"a","context":[],"output":"research/experiments/a","workers":1})
        self.base["items"][1]["after"]=["a"]; self.write()
        q=DiscoveryQueue(self.root,lambda _:False)
        self.assertTrue(q.status()["questions"][1]["runnable"])
    def test_work_record_cannot_promote_math(self):
        self.base["items"][0]["gate_accepted"]=True; self.write()
        with self.assertRaises(ValueError): DiscoveryQueue(self.root)

if __name__=="__main__": unittest.main()
