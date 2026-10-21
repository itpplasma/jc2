Read base: d26d5ec4cb0b194738af9b0b58b77c49ef8e3187
VERIFIED — SLACK LOCATED: retained critical term R_aff; exact Keller slack L_local-chi(C).
VERIFIED — BEFORE/AFTER surviving hypothetical Keller class: unchanged.

Owned directory: research/experiments/source-first/boundary-defect-transport-20261021/

VERIFIED — Main identities:
  chi(C)=mu-R_aff-B; deg Delta_A=R_aff+B-N.
  d=mu+eta+S, with signed eta; 2(m_W-e_W)=v_W(J)+lambda_W.
  Div(Delta_A)-div Norm(J)=sum_E v_E(dx wedge dy) f_E Gamma_E.
  Pending Keller inequality residual = L_local-chi(C).

VERIFIED — Exact control balances:
  G0 family: mu=2a, B=a, R_aff=3a-1, chi=1-2a.
  Polar-unit pair: mu=8, B=1, R_aff=11, chi=-4, eta=-4.
  Polar order discriminant has conductor factor h^2; critical resultant has false y^2.
  Arbitrary-degree two-shear automorphisms: B=R_aff=0, chi=1.
  Proper and mutated controls included; contracted-critical example (s,sy) has R_aff=0.
  Original 3D Keller map, line (a,b,c)=(w,w,1+w): chi=-5=3-8.
  Four finite missing points, each index two; no retained critical points.
  Thus generic-line Hurwitz alone cannot supply the plane-only obstruction.

VERIFIED — 346 exact checks passed; Python 3.14.6, SymPy 1.14.0.
Author reconstruction only; independent review not run. No commits or shared edits.
One test-helper failure was traced to constant gcd 2 and corrected to degree-zero gcd.

Files and SHA-256 (relative to the owned directory):
  result.md: 07d17c399aada6752416f40e70085d6302be6b7343e90853b8cd8d86b476b437
  check.py: cbcfd83d1f6405592535b5e5f9192994b147d95690c59787ad9ca71ca817e7f7
  checks.json: 99f2f16688c8e501623bc3f818269a5455458872c185a6963239cbb7c81ab956
  identities.json: 63b1cad86351b7830acc9836fca697dfd903a3c4211e26147c78583db99d980f
  freeze.json: bbab8de858bff9dc4c38bb8adf2f471b3762da269ccad31e2f57da1043b2f8f8

Re-run from /Users/ert/proj/jc2:
  /Users/ert/proj/jc2/.venv/bin/python research/experiments/source-first/boundary-defect-transport-20261021/check.py

HYPOTHESIS — First unproved implication:
  For the SAME plane polynomial Keller pair, nonempty missing boundary forces
  a retained Jacobian zero, or a new source bound on L_local/genus/punctures.
  The transport identities leave these quantities uncontrolled.

Recommended next step: retain this exact obstruction; reopen only with a concrete
plane-specific simultaneous-polynomial relation controlling one of these terms.
