"""Replay every completed colliding-order slice from its exact case data."""
import collections
import json
from pathlib import Path

import constrained as c

HERE = Path(__file__).resolve().parent

records = []
locations = ((HERE / "runs", HERE / "cases"),
             (HERE / "inputs" / "open", HERE / "cases-open"))
for output, case_directory in ((output, case_directory)
        for location, case_directory in locations
        for output in sorted(location.glob("*.json"))):
    if output.name.endswith(".receipt.json"):
        continue
    receipt_path = output.with_suffix(".receipt.json")
    if not receipt_path.exists():
        records.append({"case": output.name, "sha256": c.sha(output),
                        "status": "INTERRUPTED_UNRESOLVED", "factor_statuses": []})
        continue
    receipt = json.loads(receipt_path.read_text())
    result = json.loads(output.read_text())
    case_path = case_directory / output.name
    case = json.loads(case_path.read_text())
    assert receipt["output_sha256"] == c.sha(output)
    assert receipt["case_sha256"] == c.sha(case_path)
    assert receipt["source_sha256"] == c.sha(c.__file__)
    if "adaptive_theorem_applies" in case:
        assert not case["adaptive_theorem_applies"]
    if result["status"] == "UNRESOLVED":
        records.append({"case": output.name, "sha256": c.sha(output),
                        "status": "UNRESOLVED", "factor_statuses": []})
        continue

    statuses = []
    for factor in result["factors"]:
        status = factor["status"]
        statuses.append(status)
        if status == "FULL_TAIL_EXCLUDED_BY_UNIT_MINOR":
            replay = c.rank_certificate(case, factor)
            assert replay == factor["full_tail"]
        elif status == "FULL_TERMINAL_LINE_EXCLUDED":
            modulus = c.s.dec(factor["factor"])
            assert modulus.degree() == 1
            replay = c.free_terminal(case, -modulus[0] / modulus[1])
            assert replay == factor["terminal_free"]
        elif status == "EXCLUDED_BY_PRELIMINARY_EQUATIONS":
            assert factor["remaining_common_degree"] == 0
        else:
            raise AssertionError((output, status))
    assert result["status"] == "ALL_COMPLEX_LINE_EXCLUDED"
    records.append({"case": output.name, "sha256": c.sha(output),
                    "status": result["status"], "factor_statuses": statuses})

summary = {
    "status": "REPLAY_PASS",
    "cases": len(records),
    "statuses": dict(collections.Counter(record["status"] for record in records)),
    "factor_statuses": dict(collections.Counter(
        status for record in records for status in record["factor_statuses"])),
    "scope": "Fixed one-monomial coefficient slices with an independent affine "
             "high parameter; no simultaneous deformation or universal theorem. "
             "Only ALL_COMPLEX_LINE_EXCLUDED records count as closures.",
    "records": records,
}
(HERE / "constrained-replay.json").write_text(json.dumps(summary, indent=2) + "\n")
print(json.dumps({key: value for key, value in summary.items() if key != "records"}))
