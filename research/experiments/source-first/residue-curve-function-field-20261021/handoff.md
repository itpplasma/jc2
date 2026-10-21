# Handoff: residue-curve-function-field

Read base: 1e859988ad1ac5a1b9f508359e59d15786f1316d.
Verdict: REALIZED — every a>M sharp index e=a-M+1, including gcd(M,a)>1;
also VERIFIED: sharp noncoprime images must be singular at a distinguished point.

Author-checked only; review and promotion remain with the controller.

VERIFIED results:

- Actual polynomial non-Keller maps attain arbitrary finite Keller order.
- The prime is on each final pair’s own full normalization; e and f are proved.
- Monomial cusp families attain f=gcd(p,(a-M)/gcd(M,a)); arbitrary f occurs.
- At sharp d>1, a>M: line/smooth-image-at-q0 profiles are impossible for all f.
- At a=M>1: sharp e=1 is impossible for every image; M=a=1 is realized.
- RH and principal-divisor ledgers balance exactly on the realizing families.
- The three-variable control retains its missing prime; its residue carrier is
  a surface. Two-coordinate volume reasoning fails; its numerical e> a-M holds.

VERIFIED BEFORE/AFTER: relative to Theorem B, remove sharp d>1 profiles whose image
is smooth at the source-determined q0 (e.g. M=2,a=4,e=3 with line image).
All positive-sum sharp numerical profiles remain, realized by non-Keller cusps.
Exact Keller balanced profiles were already excluded. JC2 remains open.

Files in research/experiments/source-first/residue-curve-function-field-20261021/:
check.py
84722269b35ae0ab392df7f13a02782369ea53395d459d6005c81b058507b2af
result.md
e5166ba6d6757efcfae239f6e6ed9f0d4b55333081913c87ad56684cec10c0fe
checks.json
9aef6a7fec929244cff9dcd259be877ee5d66ee7c2330a75d56c434e8c301498
check.log
722b888ae35fc3c7988619d8ff40c70cec810495e50b5d0b6610b6233a4dcfeb
freeze.json
dcf77a3b77ccdf3a0c241004606f4ff3ef6a54a52e9c952f385631882950077d

Rerun from /Users/ert/proj/jc2:
```sh
/Users/ert/proj/jc2/.venv/bin/python -u \
  research/experiments/source-first/residue-curve-function-field-20261021/check.py
```
VERIFIED: 123 exact checks passed, including original-source differentiation,
f=2, Theorem A, sharp coprime/balanced, automorphism and 3D controls, and
deliberately mutated sign, omitted-binomial and gradient-factor controls.

First unproved implication (HYPOTHESIS): exact global J=kappa forces a further
restriction at the surviving sharp singular-image configuration. No proof here
of a universal f|(a-M)/gcd(M,a), prescribed-curve realization, or JC2.

Recommended next step: independently reconstruct the sharp chart, cusp
polynomialization and actual-normalization adapter before promotion; then use
a specifically global Keller input. Do not reopen blanket finite-order exclusion.

No external models, agents, cluster jobs, Git mutations or shared-file writes were used.
