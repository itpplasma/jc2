"""Replay every completed colliding-order slice from its exact case data."""
import collections
import json
from pathlib import Path

import constrained as c

HERE = Path(__file__).resolve().parent

records = []
for output in sorted((HERE / "runs").glob("*.json")):
    if output.name.endswith(".receipt.json"):
        continue
    receipt = json.loads(output.with_suffix(".receipt.json").read_text())
    result = json.loads(output.read_text())
    case_path = HERE / "cases" / output.name
    case = json.loads(case_path.read_text())
    assert receipt["output_sha256"] == c.sha(output)
    assert receipt["case_sha256"] == c.sha(case_path)
    assert receipt["source_sha256"] == c.sha(c.__file__)
    assert not case["adaptive_theorem_applies"]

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
                    "factor_statuses": statuses})

summary = {
    "status": "REPLAY_PASS",
    "cases": len(records),
    "factor_statuses": dict(collections.Counter(
        status for record in records for status in record["factor_statuses"])),
    "scope": "24 fixed one-monomial coefficient slices in the first three "
             "colliding degrees; no simultaneous deformation or universal theorem",
    "records": records,
}
(HERE / "constrained-replay.json").write_text(json.dumps(summary, indent=2) + "\n")
print(json.dumps({key: value for key, value in summary.items() if key != "records"}))
