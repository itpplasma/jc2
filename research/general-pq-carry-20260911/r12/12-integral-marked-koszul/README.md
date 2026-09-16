# R12-12 integral marked Koszul packet

Branch: `worker/r12-12-integral-marked-koszul-20260916`.
Base main: `4e547206fa4cb54efb3dbe521851959da1bd8575`.
Status: **AUTHOR PROOF / independent review pending. Universal H9/H10 OPEN.**

Read `03-outcome-and-review-contract.md` first for the exact result and gap.
The live project status remains `PLAN.md`; this file is a packet index.

- `00-working-packet.md`: mission, prior evidence and predictions frozen before testing.
- `01-all-ring-splitting-and-koszul-elimination.md`: literal power-kernel splitting,
  arbitrary-base-change theorem, exact nonlinear scheme and relative Koszul compression.
- `02-finite-vertical-total-and-source-boundary.md`: every differential of the bounded
  vertical complex and its totalization; explicit source cycle and nullhomotopy.
- `04-all-degree-source-separation-calibration.md`: positive source nonvanishing for
  the specified smooth mixed-monomial family, including nonreduced coefficient rings.
- `check_integral_marked_koszul.py`: exact formula and calibration checks.
- `check-output.json`, `evidence.json`: executed output and local digests; not a
  repository freeze or independent-review certificate.

Run from the repository root:

```sh
python3 research/general-pq-carry-20260911/r12/12-integral-marked-koszul/check_integral_marked_koszul.py
```

Result: **729 assertions PASS**, using SymPy 1.14.0. The direct derivative
oracle is independent of the monomial coefficient compiler. No assertion
count is offered as proof of a universal quantifier.

The full repository gate was not run and no result was promoted to PROVED HERE.
The universal certificate `kappa^N = sum(g_i*f_i)` for every actual complete
marked H9/H10 record has not been obtained. The natural tensor/Koszul source
is an explicit boundary, not the missing terminal invariant.
