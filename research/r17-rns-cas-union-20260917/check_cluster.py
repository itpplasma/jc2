import hashlib
import json
from pathlib import Path

from mate_campaign import PAIRS, source, verify

base = Path(__file__).resolve().parent
seen = set()
summary = []
for cluster in ("acluster", "scluster"):
    root = base / "cluster" / cluster
    manifest = json.loads((root / "manifest.json").read_text())
    assert manifest["script_sha256"] == hashlib.sha256((base / "mate_campaign.py").read_bytes()).hexdigest()
    for item in manifest["cases"]:
        index = item["case"]
        assert index not in seen and item["prime"] == 0
        seen.add(index)
        directory = root / f"case-{index}-p0"
        result = json.loads((directory / "result.json").read_text())
        assert result["monomials"] == [list(m) for m in PAIRS[index]]
        assert result["status"] == "EXACT_ALL_CD_NO_MATE"
        input_text = (directory / "input.sing").read_text()
        assert input_text == source(index)
        assert hashlib.sha256(input_text.encode()).hexdigest() == result["input_sha256"]
        text = (directory / "singular.out").read_text()
        assert hashlib.sha256(text.encode()).hexdigest() == result["output_sha256"]
        checked = verify(index, text)
        assert json.loads(json.dumps(checked["dual"])) == result["dual"]
        summary.append((index, checked["columns_verified"], len(checked["dual"])))
assert seen == set(range(1, 15))
print(f"PASS: {len(summary)} retrieved characteristic-zero certificates, {sum(t[1] for t in summary)} independently differentiated columns")
print("All complex c,d retained; complete Q rectangle [0,6]x[0,9]; unrestricted RNS OPEN")
