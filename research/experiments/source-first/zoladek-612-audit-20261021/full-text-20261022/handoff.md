Read base: f0db0d82fc87d6e67f612f3039343535e9328c91.

Verdict: GAP FOUND — an independent one-pole scope gap; no dependency on criticized Lemma 4.10.

Owned directory: research/experiments/source-first/zoladek-612-audit-20261021/full-text-20261022/

VERIFIED: Theorem 6.12, journal p.461: “Any Jacobian map P with deg_top P ≤ 5 is invertible.”
Its degree is μ=[C(x,y):C(P,Q)], not polynomial degree.

VERIFIED: Lemma 5.5 / Proposition 5.11 invoke appendix results outside their
two-finite-factor domain. The one-pole exception reaches degree-five Case 3
through p.465's “κ cannot be integer” assertion and “As in Case 2”.
The exact primitive u(u−2)/(u−1)^2 has integer κ=3, nonzero limit at infinity,
and local degree two, so that analytic exclusion does not hold as stated.
These coefficient data are not a global polynomial Keller counterexample.

VERIFIED: The separate Case 3 index typo is μ_D=3; Proposition 6.9 gives 2.
The conditional killing mechanism is a predecessor recurrence forcing γ₁<0.
Its small-sheet reductions are not uniform in μ. Domrina instead uses
degree-four splice diagrams and canonical-divisor contradictions.

VERIFIED: 72 exact checks pass, including positive, negative and mutated
controls and genuine automorphisms with all four inverse compositions.
BEFORE/AFTER: unchanged; retain the repository's admitted μ≥5 class.
No μ≥6 acceptance or literature-registry promotion is recommended yet.

Files and SHA256:

- result.md: aa806fd406a1bd4656d3844cb3e2379da75869809c7b3a574b095466e0c1151d
- check.py: 5444d0aab682f8357a2dfd941dc849a7d8458c41d0f51d6e18b60c5eb5b6883a
- checks.json: e6077fe9e76087ad970ba6d077ad5fbb03024554d4c01f2b60142b0835d14267
- freeze.py: d28b1346c31e5c1a4ba3ca7874b0cdafb8ed697be5b5884d93f7da7030231b06
- read_sources.py: 3f09e8c1b709ec6477f6603a8363a77ecd1efd87b4f57ff760b13efcc4c35ce5

freeze.json records all other owned files and local source hashes, including
the original PDF; the PDF was not copied. Source excerpts and rendered pages
are retained inside the owned directory. No shared files were changed.

Re-run from /Users/ert/proj/jc2:

```sh
jc2_audit_dir=research/experiments/source-first/zoladek-612-audit-20261021/full-text-20261022
/Users/ert/proj/jc2/.venv/bin/python "$jc2_audit_dir/check.py"
/Users/ert/proj/jc2/.venv/bin/python "$jc2_audit_dir/freeze.py" --verify
```

HYPOTHESIS / first unproved implication: the actual joint polynomial Keller
source excludes or correctly handles one-pole Abhyankar charts before using
the asymptotic, power-loss and noninteger-κ conclusions.

Recommended next step: inspect original Heitmann 1990 Proposition 1.10 for
an independent repair, then address any remaining one-pole recurrence cases.
That external proposition was not obtained; no claim of unrepairability is made.
No agent/model delegation, commits, pushes or cluster work occurred.
