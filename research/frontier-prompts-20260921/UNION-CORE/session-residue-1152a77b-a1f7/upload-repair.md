# Upload repair and continued residue-lane handoff

21 September 2026. Author maintenance, not independent review.

## Verified defect and repair

The first upload truncated check-results.json at line 1000 (23,810 bytes,
blob e7c600b3d57b1aa1d0490f46f1198a91a72e7453), inside the checks array.
It was not valid JSON and did not contain the complete execution receipt.
The review manifest also retained NOT_PUSHED and pre-metadata-edit hashes.
Neither defect changes the paper mathematics; both invalidate the claim that
the old remote packet was already a complete frozen review artifact.

The unchanged checker blob 2538c023ede6054c11af1df22612ff8168bff38f was
rerun against the exact current proof blob
7972e1923b97a54eaf27c0b27293733717a26e97. Local reconstruction of that proof
was verified by its Git object hash before execution. Commands actually run:

```sh
D=/mnt/data/union_core_work/research/frontier-prompts-20260921/UNION-CORE/session-residue-1152a77b-a1f7
python "$D/check_residue_models.py" --output "$D/check-results.replay.json"
python -m py_compile "$D/check_residue_models.py"
```

Both exited zero. Python 3.13.5, SymPy 1.14.0; 278 assertions and six mutation
controls passed. The full 33,302-byte JSON is stored losslessly in
check-results.full.json.gz (deterministic gzip, mtime=0). check-results.json
is now a valid short summary with both compressed and uncompressed SHA-256.
This avoids routing the detailed receipt through a text-reader line cap.

Replay and inspect every assertion from this directory:

```sh
python check_residue_models.py --output replay-results.json
python -c 'import gzip,json; r=json.load(gzip.open("check-results.full.json.gz","rt")); assert len(r["checks"]) == 278; print(r["status"])'
```

The new review-manifest.json freezes only the actual proof, checker and
receipt. Older narrative delivery remarks in checkpoint.md, integration.md
and run-log.md are historical; this record and the manifest supersede their
transport status. The packet is on main, but no theorem has been promoted.

## Continued exact target and ownership

This same author continues only in this residue session directory. The
independent orbit-index lane and the shared PLAN/graph are not edited.
The immediate test is whether finiteness of a target polynomial subalgebra
forces a nonzero target-weighted residue on the explicit positive-canonical
normalizers. A candidate finite, residue-invisible grading control is being
tested before any universal nonvanishing claim. Any repair must retain the
actual source Jacobian, not only finite normalization and vanishing moments.

No independent review, full historical dependency audit, repository gate or
Lean build was performed. The universal intersecting-nongraph producer and
unrestricted JC2 remain OPEN. Integration delta: repair the receipt and its
provenance only; no authoritative mathematical status change.
