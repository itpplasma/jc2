"""Submit two consolidated jobs for the corrected open-range slices."""
import hashlib
import json
from pathlib import Path
import shlex
import subprocess

HERE = Path(__file__).resolve().parent
REMOTE = "/home/ert/jc2-runs/20260910-continuation"

if (HERE / "launch.json").exists():
    raise RuntimeError("launch receipt exists; reconcile before resubmission")

subprocess.run(["python3", str(HERE / "make_cases.py")], check=True)
launch = []
for host, prefix in (("scluster", "p6q9"), ("acluster", "p8q12")):
    tasks = []
    for case in sorted((HERE / "cases-open").glob(prefix + "-*.json")):
        local_output = HERE / "runs" / case.name
        if local_output.exists():
            local_status = json.loads(local_output.read_text()).get("status")
            if local_status in ("ALL_COMPLEX_LINE_EXCLUDED", "NECESSARY_LOCUS_REMAINS"):
                continue
        output = f"{REMOTE}/wave4/runs-open/{case.name}"
        tasks.append({
            "id": case.stem,
            "argv": [f"{REMOTE}/venv/bin/python",
                     f"{REMOTE}/wave4/constrained.py",
                     f"{REMOTE}/wave4/cases-open/{case.name}",
                     "--output", output, "--seconds", "1200"],
            "timeout_seconds": 1230,
            "completion": {
                "json": output[:-5] + ".receipt.json",
                "statuses": ["ALL_COMPLEX_LINE_EXCLUDED",
                             "NECESSARY_LOCUS_REMAINS", "UNRESOLVED"],
                "hashes": [{"path": output, "field": "output_sha256"}],
                "equals": {"source_sha256": hashlib.sha256(
                    (HERE / "constrained.py").read_bytes()).hexdigest(),
                           "case_sha256": hashlib.sha256(case.read_bytes()).hexdigest()},
            },
        })
    manifest = HERE / f"{host}-open.json"
    manifest.write_text(json.dumps({"tasks": tasks}, indent=2) + "\n")
    subprocess.run(["rsync", "-az", "--exclude=inputs", "--exclude=runs",
                    str(HERE) + "/", f"ert@{host}.tugraz.at:{REMOTE}/wave4/"],
                   check=True)
    command = [f"{REMOTE}/venv/bin/python", f"{REMOTE}/wave3/batch/batch.py",
               f"{REMOTE}/wave4/{manifest.name}", "--state",
               f"{REMOTE}/wave4/state-{host}", "--workers", "16"]
    sbatch = ["sbatch", "--parsable", "--job-name", "jc2-open-tail",
              "--cpus-per-task", "16", "--mem", "64G", "--time", "04:00:00",
              "--output", f"{REMOTE}/wave4/{host}-%j.log",
              "--wrap", shlex.join(command)]
    job = subprocess.check_output(
        ["ssh", f"ert@{host}.tugraz.at", shlex.join(sbatch)], text=True).strip()
    launch.append({"host": host, "job_id": job, "tasks": len(tasks),
                   "manifest_sha256": hashlib.sha256(manifest.read_bytes()).hexdigest(),
                   "workers": 16, "cpus": 16})
    (HERE / "launch.json").write_text(json.dumps(launch, indent=2) + "\n")
    print(host, job, len(tasks), flush=True)
