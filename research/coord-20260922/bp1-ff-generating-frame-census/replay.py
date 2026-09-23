"""Replay both exact subgroup-index algorithms on frozen presentation inputs."""
import hashlib, pathlib, subprocess, sys
root = pathlib.Path(__file__).resolve().parent
for tag in "T34 A1 A2 A3 c295 F4 H3 C25 H5 N57".split():
    source = root.parent / "existential-generation" / ("d_" + tag + ".g")
    print(tag, hashlib.sha256(source.read_bytes()).hexdigest(), flush=True)
    program = f'ARG_TAG := "{source.with_suffix("")}";; Read("{root / "scripts/frame_index.g"}");'
    gap = subprocess.run(["gap", "-q", "-x", "240"], input=program, text=True, capture_output=True, timeout=120)
    if gap.returncode or "Index(G,H_T) = 1" not in gap.stdout or "Error," in gap.stderr:
        raise RuntimeError(gap.stdout + gap.stderr)
    py = subprocess.run([sys.executable, str(root / "scripts/tc.py"), str(source)], text=True, capture_output=True, timeout=120)
    if py.returncode or "INDEX= 1" not in py.stdout:
        raise RuntimeError(py.stdout + py.stderr)
    print("  GAP index=1; independent Python index=1", flush=True)
print("PASS: ten presentation subgroup indices; no geometric frame assertion")
