#!/usr/bin/env python3
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from core import assert_snapshot_fresh, discriminate, load_json, replay

snapshot = load_json(HERE / "snapshot.json")
controls = load_json(HERE / "controls.json")["controls"]
assert_snapshot_fresh(snapshot)

baseline = replay("baseline", controls)
assert baseline.ok, baseline.as_dict()
assert baseline.total >= 9, baseline.as_dict()

bad = replay("refuted_endpoint_linear", controls)
assert not bad.ok, "retracted endpoint-linear model unexpectedly passed"
assert any(x["id"] == "primitive-endpoint-delayed-tail" for x in bad.failures)

disc = discriminate("baseline", "refuted_endpoint_linear")
assert disc["found"], disc
assert disc["case"]["id"] == "primitive-endpoint-delayed-tail", disc

print("research-game selftest: PASS")
