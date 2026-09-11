#!/usr/bin/env python3
"""Submit two large deterministic shards of the p,q proof-mining manifest."""
import hashlib
import json
import shlex
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
REMOTE = "/home/ert/jc2-runs/20260911-general-pq"
HOSTS = ("scluster", "acluster")
BATCH = "/home/ert/jc2-runs/20260910-continuation/wave3/batch/batch.py"

subprocess.run(["python3", str(HERE / "make_manifest.py")], check=True)
for host in HOSTS:
    subprocess.run(["ssh", f"ert@{host}.tugraz.at",
                    f"mkdir -p {REMOTE}/search {REMOTE}/results"], check=True)
    subprocess.run(["rsync", "-az", str(HERE) + "/",
                    f"ert@{host}.tugraz.at:" + REMOTE + "/search/"], check=True)
    command = ["python3", BATCH,
               f"{REMOTE}/search/manifest.json", "--state",
               f"{REMOTE}/state-{host}", "--workers", "16",
               "--shard", str(HOSTS.index(host)), "--shards", "2"]
    sbatch = ["sbatch", "--parsable", "--job-name", "jc2-pq-tail",
              "--cpus-per-task", "32", "--mem", "64G", "--time", "08:00:00",
              "--output", f"{REMOTE}/{host}-%j.log",
              "--wrap", shlex.join(command)]
    job = subprocess.check_output(
        ["ssh", f"ert@{host}.tugraz.at", shlex.join(sbatch)], text=True).strip()
    print(json.dumps({"host": host, "job_id": job, "shard": HOSTS.index(host),
                      "shards": 2, "task_count": len(json.loads(
                          (HERE / "manifest.json").read_text())["tasks"])}))
