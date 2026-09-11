#!/usr/bin/env python3
"""Submit the large compressed p,q search as one shard per cluster."""
import json
import shlex
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
REMOTE = "/home/ert/jc2-runs/20260911-general-pq-massive"
HOSTS = ("scluster", "acluster")
BATCH = "/home/ert/jc2-runs/20260910-continuation/wave3/batch/batch.py"

subprocess.run(["python3", str(HERE / "make_massive_manifest.py")], check=True)
manifest = json.loads((HERE / "massive-manifest.json").read_text())
launch = {"schema": "jc2-general-pq-search-launch/2-massive",
          "submitted_at": "2026-09-11", "task_count": len(manifest["tasks"]),
          "samples_per_task": manifest["samples_per_task"], "shards": []}
for shard, host in enumerate(HOSTS):
    address = f"ert@{host}.tugraz.at"
    subprocess.run(["ssh", address, f"mkdir -p {REMOTE}/search {REMOTE}/results"],
                   check=True)
    subprocess.run(["rsync", "-az", str(HERE) + "/", address + ":" + REMOTE + "/search/"],
                   check=True)
    command = ["python3", BATCH, f"{REMOTE}/search/massive-manifest.json",
               "--state", f"{REMOTE}/state-{host}", "--workers", "32",
               "--shard", str(shard), "--shards", "2"]
    sbatch = ["sbatch", "--parsable", "--job-name", "jc2-pq-massive",
              "--cpus-per-task", "32", "--mem", "64G", "--time", "08:00:00",
              "--output", f"{REMOTE}/{host}-%j.log", "--wrap", shlex.join(command)]
    job = subprocess.check_output(["ssh", address, shlex.join(sbatch)], text=True).strip()
    launch["shards"].append({"host": host, "job_id": job, "shard": shard,
                              "workers": 32, "cpus": 32, "memory": "64G",
                              "walltime": "08:00:00"})
    print(json.dumps({"host": host, "job_id": job, "shard": shard,
                      "tasks": len(manifest["tasks"])}))
(HERE / "massive-launch.json").write_text(json.dumps(launch, indent=2) + "\n")
