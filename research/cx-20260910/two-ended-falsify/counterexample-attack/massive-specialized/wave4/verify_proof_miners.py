"""Verify and compact the completed heuristic miner jobs."""
import collections
import concurrent.futures
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
INPUTS = HERE / "inputs" / "proof-miner"
CHECKER = HERE.parent / "wave2" / "proof-miner" / "check.py"

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def check(path):
    receipt = json.loads(path.with_suffix(".receipt.json").read_text())
    assert receipt["status"] == "PROCESS_COMPLETE"
    assert receipt["output_sha256"] == sha(path)
    data = json.loads(path.read_text())
    # The certificates retain absolute cluster paths. Replay against a local
    # byte-identical source without changing the archived report.
    replay_data = json.loads(path.read_text())
    for certificate in replay_data["certificates"]:
        source = INPUTS / "sources" / Path(certificate["source"]).name
        assert sha(source) == certificate["source_sha256"]
        certificate["source"] = str(source.resolve())
    with tempfile.NamedTemporaryFile("w", suffix=".json") as temporary:
        json.dump(replay_data, temporary)
        temporary.flush()
        run = subprocess.run([sys.executable, str(CHECKER), temporary.name],
                             capture_output=True, text=True, check=True)
    replay = json.loads(run.stdout)
    assert replay["status"] == "PASS"
    return {
        "file": path.name, "sha256": sha(path), "seed": data["seed"],
        "status": data["status"], "template": data["template"],
        "training_loci": data["training_loci"],
        "training_unit_minors": data["training_unit_minors"],
        "heldout_loci": data["heldout_loci"],
        "heldout_unit_minors": data["heldout_unit_minors"],
        "iterations": data["iterations"], "replay": replay,
    }

paths = sorted(path for path in INPUTS.glob("miner-*.json")
               if not path.name.endswith(".receipt.json"))
with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
    records = list(pool.map(check, paths))
templates = collections.Counter(tuple(record["template"]) for record in records)
summary = {
    "status": "REPLAY_PASS", "jobs": len(records),
    "templates": [{"template": list(template), "jobs": count}
                  for template, count in templates.items()],
    "total_iterations": sum(record["iterations"] for record in records),
    "scope": "Exact replay on saved sparse factors. The concurrent structural "
             "counterexample refutes universal persistence of this fixed row "
             "template, so additional fit is not a general theorem.",
    "records": records,
}
(HERE / "proof-miner-replay.json").write_text(json.dumps(summary, indent=2) + "\n")
print(json.dumps({key: value for key, value in summary.items() if key != "records"}))
