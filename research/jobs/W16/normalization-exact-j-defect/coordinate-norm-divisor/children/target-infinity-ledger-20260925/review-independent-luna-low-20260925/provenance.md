# Review provenance

- Pinned base: `833717f0135066a6b0e11a473b77b2f3be62327a`.
- Frozen result SHA256: `be9977830bce77c808379002de4e56d9c7366afbcce6ae01a742f3f8193770a6` (matched).
- Candidate patch SHA256: `81a4dc346c9a248586ceca13d49af41c240cceb50330ca34bb9e01ef8cb41ed7` (matched).
- Freeze SHA256: `6dcd1dd39ab4a3b563fe02234dc2addcd9540a6c178d9be0aaa060a66720497b` (matched).
- Every one of the 19 hashes under `freeze.json` `inputs` matched the corresponding file blob from the pinned base. No input required worktree fallback.
- Independent arithmetic: ran the frozen base's `reproduce_divisor.py`; output agrees with the aggregated coefficients recorded above. Manually checked projective orders from the homogeneous degrees of the three displayed rational functions.
- Read `docs/agent/rules.md`; followed the independent-review and no-promotion requirements. Existing unrelated worktree changes were not modified. No shared graph/queue edits, staging, promotion, or push.
