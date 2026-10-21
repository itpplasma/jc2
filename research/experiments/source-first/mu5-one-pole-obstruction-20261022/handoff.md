VERIFIED — Read base: 7e1f0083297f1ebe4b9e3ca6ead774023ff82ca4.

VERDICT: GAP for polynomial Keller maps; all four rows and the entire zero-limit family are REALIZED by rational exact-J maps of field degree five.

VERIFIED — BEFORE/AFTER: the surviving hypothetical polynomial Keller class is unchanged. No mu=5 invertibility theorem is asserted.

VERIFIED — New evidence, author-only:

- Explicit birational generators after a ramified prefix, with last denominator one.
- Same-pair rational identities J_xy(P,Q)=1 and complete normalization A=C[V,T].
- Actual approximation coefficients and nonzero C0 for all four rows.
- Universal zero-limit controls for every s>=1, h=2 or 3.
- Degree-five monodromy S5 (h=2) and A5 (h=3); group constraints do not exclude these controls.
- Their boundary cost is h+(5-h)=5, exceeding the plane budget 4. Both outputs have genuine poles on y=0; the whole-plane polynomial hypothesis fails.

VERIFIED — Files in this owned directory; SHA256:

- result.md: 273a9d4cc8e95d56028c3f3f41d70ce58b52d0cad7c1dabe98e027d7fc9e5415
- check.py: a8d87253c41f595662561b23072939e7490d22ae772ccf3aac14007f37252d49
- checks.json: 44b506a711c0bb3bebe2a9307af4ced608fe70ad2bd17c58cae7f007756cefdc
- freeze.py: 81ca65c76bf97ddc932db44d535b70148cb720de6109a5ddddfe6f20e192e14b
- freeze.json records these, this handoff, and 16 input hashes, including both proof graphs.

VERIFIED — Re-run from /Users/ert/proj/jc2:

```sh
/Users/ert/proj/jc2/.venv/bin/python research/experiments/source-first/mu5-one-pole-obstruction-20261022/check.py
/Users/ert/proj/jc2/.venv/bin/python research/experiments/source-first/mu5-one-pole-obstruction-20261022/freeze.py --verify
```

VERIFIED — Checks pass: exact Jacobians in both coordinate systems, fractional-power coefficient cancellations, normalizer eliminations/discriminants, all S5 subgroups, positive/negative/mutated controls. Twenty zero-family instances supplement the universal proof. Independent review has not occurred.

HYPOTHESIS — First unproved implication: an actual polynomial Keller pair with one of these infinity charts must force affine missing-boundary cost >=5, or another polynomiality contradiction. The row does not identify an actual affine missing E or force the controls' cusp fibre of length five. For C0=0, the adjacent target-chart construction already lacks the nonzero constant used in Lemma 5.5.

HYPOTHESIS — Recommended next step: reconstruct the actual polynomial-source adapter at the ramified prefix, keeping the full approximation and normalization, and prove an unavoidable affine boundary cost. Do not identify mu_D with e_E or impose polynomiality on the rational residual alone.

VERIFIED — No agents, commits, pushes, or shared-file edits. All writes stayed in the owned directory; primary literature stayed in literature/.
