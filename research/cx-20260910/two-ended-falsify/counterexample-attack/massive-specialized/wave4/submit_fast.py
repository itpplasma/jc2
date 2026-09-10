"""Submit the fast exact replay of every corrected p8q12 slice."""
import hashlib
import json
from pathlib import Path
import shlex
import subprocess

HERE = Path(__file__).resolve().parent
REMOTE = "/home/ert/jc2-runs/20260910-continuation"
HOST = "acluster"

manifest = HERE / "acluster-fast.json"
tasks = []
for case in sorted((HERE / "cases-open").glob("p8q12-*.json")):
    output = f"{REMOTE}/wave4/runs-fast/{case.name}"
    tasks.append({
        "id": case.stem,
        "argv": [
            f"{REMOTE}/venv/bin/python",
            f"{REMOTE}/wave4/constrained_fast.py",
            f"{REMOTE}/wave4/cases-open/{case.name}",
            "--output", output,
            "--seconds", "3600",
            "--prefilter-minors", "2",
        ],
        "timeout_seconds": 3630,
        "completion": {
            "json": output[:-5] + ".receipt.json",
            "statuses": [
                "ALL_COMPLEX_LINE_EXCLUDED",
                "NECESSARY_LOCUS_REMAINS",
                "UNRESOLVED",
                "UNRESOLVED_IDENTICALLY_ZERO_PROJECTION",
            ],
            "hashes": [{"path": output, "field": "output_sha256"}],
            "equals": {
                "source_sha256": hashlib.sha256(
                    (HERE / "constrained_fast.py").read_bytes()
                ).hexdigest(),
                "case_sha256": hashlib.sha256(case.read_bytes()).hexdigest(),
            },
        },
    })

manifest.write_text(json.dumps({"tasks": tasks}, indent=2) + "\n")
subprocess.run([
    "rsync", "-az", "--exclude=inputs", "--exclude=runs", "--exclude=runs-fast",
    str(HERE) + "/", f"ert@{HOST}.tugraz.at:{REMOTE}/wave4/"
], check=True)
command = [
    f"{REMOTE}/venv/bin/python", f"{REMOTE}/wave3/batch/batch.py",
    f"{REMOTE}/wave4/{manifest.name}", "--state",
    f"{REMOTE}/wave4/state-{HOST}-fast", "--workers", "16",
]
sbatch = [
    "sbatch", "--parsable", "--job-name", "jc2-fast-tail",
    "--cpus-per-task", "16", "--mem", "64G", "--time", "01:00:00",
    "--output", f"{REMOTE}/wave4/{HOST}-fast-%j.log",
    "--wrap", shlex.join(command),
]
job = subprocess.check_output(
    ["ssh", f"ert@{HOST}.tugraz.at", shlex.join(sbatch)], text=True
).strip()
launch = {
    "host": HOST,
    "job_id": job,
    "tasks": len(tasks),
    "manifest_sha256": hashlib.sha256(manifest.read_bytes()).hexdigest(),
    "solver_sha256": hashlib.sha256(
        (HERE / "constrained_fast.py").read_bytes()
    ).hexdigest(),
    "workers": 16,
    "cpus": 16,
    "task_seconds": 3600,
}
(HERE / "launch-fast.json").write_text(json.dumps(launch, indent=2) + "\n")
print(json.dumps(launch))
