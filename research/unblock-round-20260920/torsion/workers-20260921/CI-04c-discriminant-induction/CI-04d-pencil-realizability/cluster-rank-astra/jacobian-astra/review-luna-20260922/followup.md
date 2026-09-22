# Coordinator-repair follow-up — 2026-09-22

## Verdict

**PASS for the requested repair.** The coordinator’s edit exactly repairs the
three issues identified in the preceding review’s Section 2 audit. No other
bytes or mathematical claims in `02-result.md` changed in this working-tree
edit. This is a targeted follow-up to the earlier overall `REPAIR` verdict;
it does not promote the packet beyond the earlier scoped proof statuses.

## Frozen provenance

- Requested base: `30808f8615ca57143d7bc2371072a64bf546c833`.
- Frozen author input: `02-result.md`, SHA256
  `52edd979594ed404f311e0fc04d2e23608b6fb672e81cdd1f845f0827c9ebf36`.
- Current repaired author file: SHA256
  `f996273b79127771b9682a5d69f4ef86fbb6dcd01a5fb1bffbd0ed25d7c7e57d`.
- Checker input: `check_jacobian.py`, SHA256
  `43c6786601f01a854f51203acc43bd1474b4070fcffe3d4b655a7e5328ce02f4`.
- Audit checkout HEAD at this follow-up: `532db65be2378bb6dcb41a06750a8da3ba85eabf`.

The frozen author SHA equals the `HEAD` blob before the working-tree repair.
The source diff is exactly 4 insertions and 2 deletions, confined to the
three repairs below; `git diff --check` is clean.

## Exact repair verification

1. The local convention now explicitly defines the ordinary Jacobian
   coefficient by
   `dP wedge dQ = J(P,Q) omega_0` before using `J` in the coframe formula.
   This removes the prior ambiguity between the determinant coefficient and
   a coordinate expression.

2. At `v14`, the displayed data are `m=n=0` and `lambda=5`, so the exponent
   in (3) is `m+n+lambda=5`; the author now displays `u^5`.

3. At `v12`, `lambda=2`, so the required order is two; the author now says
   “order two.”

The remainder of the local formula, including the P-section unit case and
the global ramification identity, is byte-for-byte unchanged by this repair.

## Independent executable check

Command:

```text
PYTHONDONTWRITEBYTECODE=1 python3 -B .../jacobian-astra/check_jacobian.py
```

Observed result: 32 explicit `PASS` lines, `FAILS 0 []`, Python 3.14.6,
SymPy 1.14.0. The checker’s printed SHA is the frozen checker SHA above.

No author, PLAN, proof graph, route ledger, index, commit, or push was changed
by this follow-up. The only new file is this report under
`review-luna-20260922/`.
