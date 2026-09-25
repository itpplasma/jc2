# Audit provenance

- Frozen packet: `research/jobs/W16_REFILL/q2-subdiagonal/positive-weight-gap/`
- Frozen base and observed HEAD: `5bdfe9ac7c8e3f99640d00bf01c27d1aab1b2e58`
- Freeze metadata: `freeze.json`; every listed SHA-256 matched at audit time.
- Verifier: `python3 research/jobs/W16_REFILL/q2-subdiagonal/positive-weight-gap/verify_positive_gap.py`
- Verifier output: `PASS (18, 27)`
- Inputs read: packet result, patch, verifier, and all four frozen input result/review files.
- Audit artifacts: `review.md`, `provenance.md`; packet, queue, graph, and PLAN were not changed.
