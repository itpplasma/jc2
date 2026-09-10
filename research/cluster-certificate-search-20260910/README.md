# Instrumented quartic certificate searches

These are direct-JC2 coefficient experiments, not an arbitrary-degree proof. The source chart is pinned in `external/hc4-paper-source/research/certificate-computation-20260910/torus-quartic/`. A further rational constant pivot −240 eliminates b04: nine coefficient variables and fourteen compatibility equations remain, with no parameter inverted in this elimination. The frozen reduced input and prior independent verification are included.

Submitted 10 September 2026:

| Cluster | Job | Method | Allocation |
|---|---|---|---|
| scluster | 2594876 | Rational Rabinowitsch unit ideal, extra auxiliary variable | 2 hours, 32 GiB, one CPU |
| acluster | 21749576 | Tracked compatibility basis, then residual powers 1–32 | 2 hours, 32 GiB, one CPU |

Both were confirmed RUNNING during integration. Remote root: `~/jc2-longsearch-20260910/`. Each lane writes `runs/JOB/status.json`, `samples.jsonl`, and `search.log`. The wrapper enforces a 7100-second internal deadline and records CPU, RSS, log growth, executable and input hashes. A timeout is inconclusive even when Singular exits zero. Exported certificates are unverified until exact rational replay succeeds; further lifting to the original coefficient ideal is required.

The compatibility control independently verifies y²=x²−(x+y)(x−y), with first zero normal form at power two. Wrapper controls verified certificate detection and timeout detection. Production compatibility input differs from the worker-frozen script only by enabling Singular progress output. `manifest.json` hashes the actual submitted inputs.

The transfer checker was rerun with Sage Python: all 329 assertions passed. Pinned HC4 and HC4-formal submodules were initialized successfully; no full archive replay or Lean rebuild is claimed in this integration.
