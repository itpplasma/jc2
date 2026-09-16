# C0 gate/schema review - not a full gate PASS

The exact original gate and graph from main 4e547206fa4cb54efb3dbe521851959da1bd8575 were materialized using connector reads. Verified Git blobs: gate.py 4ab66bc9e7f01868e0dbd5d167b3799531eb5ac5; original graph af8b1e0f89d2bb395d554a907426a6b20a31f2bd. Current main 88df95a7 changes only PLAN, so these baseline inputs are unchanged there.

Before repair, `python3 scripts/gate.py` exits 1 at load_graph_nodes: nodes is a mapping and is_live calls .get on its string keys. The preserved stderr is gate-before.stderr. No checker runs before that failure.

Repair: convert nodes to the existing gate/proof-map list-of-dictionaries schema with explicit id. Retain every old node and field; where scope/status/dependencies need correction, save the old value in inherited_fields. Preserve old blocked inferences and their evidence, old bypass edges, and all formal evidence conditions. Add the missing preparation/extraction/compiler/degree-one distinctions and register the C0 checker as a visible EXACT-COMPUTATION node rather than hide it from the gate.

`python3 research/general-pq-carry-20260911/r14/c0-terminal-contract/check_graph_schema.py --baseline main-proof-graph.original.yaml` exits 0: 18 inherited nodes, 26 current nodes, 54 preserved node fields, no missing dependencies or cycles. The UNMODIFIED gate loader now recognizes R14-C0-REPLAY. The committed script defaults to reading the pinned baseline with git show in a genuine checkout; --baseline supports an exact connector-materialized copy and checks its Git blob digest.

After repair, the SAME `python3 scripts/gate.py` exits 1 in the partial materialization. It reports C0 UNFROZEN and cannot run docs/proof-map/build_proof_map.py because that full file was not materialized locally. The file exists in the source repository; this is NOT evidence of its absence there or of a failure of the full repository build. gate-after.stdout preserves the actual output; stderr was empty. No .py gate condition, status selector, assertion, timeout, frozen digest, or promotion rule was changed.

Neither scripts/frozen-checks.yaml nor the complete source checkout was materialized; C0 is intentionally not declared frozen. Existing registry entries on the branch are untouched. The C0 focused suites were run directly and do not become a repository-wide gate PASS. A complete-checkout gate, normal frozen registration and independent promotion remain required before a main merge. Formal Gate F and Lean are separate and were not run.

Execution environment: Python 3.13.5, PyYAML 6.0.3, SymPy 1.14.0. Network git failed DNS, exit 128; all remote writes were to the assigned C0 branch using authorized tree/commit/ref APIs. The new main HC1 PLAN section is retained exactly during reconciliation, without any claim to have run its external cluster work.
