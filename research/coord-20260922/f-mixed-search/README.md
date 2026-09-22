# F mixed-search: bounded hedge for nonconstant-B submersions

Bounded computational search, not a nonexistence proof.

## Card

- Surface: `S=z^2-1-4x^2w` (z=2v-1) for `x^2w=v(v-1)`. `F=A(x,w)+zB(x,w)`.
- Target: exact regular submersion F, B nonconstant, both retained-line
  restrictions `A(0,w)+B(0,w)`, `A(0,w)-B(0,w)` of w-degree >=2.
- Method: critical ideal `I=(S,M1,M2,M3)`, `Mi` = 2x2 minors of Jac(S,F)
  wrt (x,z,w). GB=(1) (Singular `std`) means empty critical locus
  (submersion, SURVIVOR); GB!=(1) means a genuine critical point
  (REJECT — no mate possible for this F).
- Searched: 72 candidates in two families (`family1_candidates.json`,
  22 with `B(0,w)!=0` in `family2_candidates.json`), bidegree up to
  `x^3` in A, `x^2 w`/`w^3` in B, satisfying B nonconstant and both
  retained-degree>=2 filters (`search_family1.py`, `search_family2.py`).
- Result: **72/72 REJECT.** No survivor found in this bounded family.
- Cross-check: `crosscheck_sympy.py` recomputes 2 representative
  candidates' Groebner bases independently (sympy, `grevlex`/QQ,
  no shared code with Singular's `std`); both confirm REJECT.
- Positive control: `F=w` (`A=w,B=0`) independently verified SURVIVOR
  by the same Singular pipeline, confirming the method detects true
  submersions and the 72 rejects are not a pipeline artifact.
- Exclusion classes avoided structurally: `B` nonconstant rules out the
  VL and mixed-critical families (both have constant B=beta); retained
  degree>=2 rules out the shear-seed and all-words orbits (both proved
  to force retained degree exactly 1); genuine (x,w)-mixing in A,B rules
  out the affine-separated product form `A(x)H(v)+B(x)`.
- Status: this bounded family is empty of survivors; the family is not
  exhaustive of "nonconstant B" and this is not a nonexistence proof.

## Files

- `search_family1.py`, `search_family2.py`: candidate generators
  (monomial A/B templates, filtered by B-nonconstant and both
  retained-line degrees >=2), write `family{1,2}_candidates.json`.
- `run_gb_tests.py`: reads a candidates JSON, emits a Singular batch
  script testing the critical ideal per candidate.
- `family{1,2}_results.txt`: `SURVIVOR <idx>` / `REJECT <idx>` per
  candidate, one line each, from `Singular -q <script>`.
- `crosscheck_sympy.py`: independent sympy resultant + Groebner
  recomputation for 2 representative REJECT candidates.

## Where the rejects come from

At `x=0`, `Sx=Sw=0` and `Sz=2z!=0`, so a critical point there needs
`Fx(0,z,w)=0` and `Fw(0,z,w)=0` for the same `w`, at fixed `z=+-1`;
`Fw(0,z,.)` is `R_z'(w)`, nonconstant by the degree>=2 filter, so it
always has some root in C. A direct gcd check (not the GB test, script
not retained) shows a root of `Fx(0,z,.)` coincides with one for at
least one sign of `z` in 51/72 candidates, so a retained-line critical
point explains the reject there. The other 21/72 have no coincidence on
either retained line, so their (GB-confirmed) critical point must be
interior (`x!=0`). No single mechanism explains all 72 rejects; a
structural argument (e.g. the branch-restriction criterion in
`research/autonomous-20260922/submersion-automorphism-seed-low/`) would
need to cover both cases, not just a larger bounded scan.
