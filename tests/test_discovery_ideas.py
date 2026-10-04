import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from idea_bank import legacy_job, search

class IdeaBankTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.root=Path(self.tmp.name)
        (self.root/"docs").mkdir(); (self.root/"research/ideas").mkdir(parents=True)
        subprocess.check_call(["git","-C",str(self.root),"init","-q"])
        subprocess.check_call(["git","-C",str(self.root),"config","user.email","test@example.invalid"])
        subprocess.check_call(["git","-C",str(self.root),"config","user.name","Test"])
        (self.root/"docs/idea-sources.json").write_text(json.dumps({"version":1,"globs":["research/**/*.jsonl"]}))
        (self.root/"research/ideas/bank.jsonl").write_text('{"id":"i1","idea":"collision action bridge"}\n')
        (self.root/"docs/lane-queue.yaml").write_text("version: legacy\nlanes:\n  OLD: docs/queue-old.yaml\n")
        (self.root/"docs/queue-old.yaml").write_text("packages:\n- id: p\n  jobs:\n    j:\n      state: done\n      result: old.md\n")
        subprocess.check_call(["git","-C",str(self.root),"add","."])
        subprocess.check_call(["git","-C",str(self.root),"commit","-qm","fixture"])
    def tearDown(self): self.tmp.cleanup()
    def test_search_keeps_original_location_and_no_acceptance(self):
        out=search(self.root,"collision action")
        self.assertEqual(out["proofs_accepted"],0)
        self.assertEqual(out["matches"][0]["path"],"research/ideas/bank.jsonl")
        self.assertEqual(len(out["matches"][0]["content_sha256"]),64)
    def test_legacy_job_is_read_only_evidence(self):
        out=legacy_job(self.root,"OLD/p/j")
        self.assertFalse(out["dispatchable"])
        self.assertEqual(out["original_job"]["state"],"done")

if __name__=="__main__": unittest.main()
