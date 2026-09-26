# Exact-cone continuation: missing factor implication

26 September 2026. **SCOPED NARROWING.** The full source cone eliminates the proposed fixed-layer escape: for a coefficient of the transformed Jacobian at (n,M), paired source exponents satisfy `i+i'=I=n+3(M+1)` and `j+j'=J=n+2(M+1)`, with all four nonnegative. Thus each fixed coefficient has finite support. The sole nonzero right-hand-side equation has `(I,J)=(1,1)` and is `J(P,Q)(0,0)=1`. This certifies no new factor invariant from that projection.

## Exact missing implication

The next unproved bridge is not “the exact-J tower forces a factor sign.” It is: from one actual squarefree factorization `G=Q^2-P(P+1)^2=h_a C_a` in `C[x,y]`, the full identity `J(P,Q)=1`, and the *same* `h_a,C_a` transported through both marked charts, derive a coefficient/divisor relation from

`(C_a dh_a wedge dP)|_{h_a=0} = -2Q dx wedge dy|_{h_a=0}`

that is independent of `H_i(h_a)H_i(C_a)=G_i` and `nu_i(C_a)=-nu_i(h_a)`, and then show that relation assigns the double root or rules out a specific admissible grouping of the seven marked roots. No such extra relation or grouping exclusion is derived here. The valuation products, sum-zero ledger, boundary values, RH, and origin scalar alone do not supply this implication.

## Hostile same-source control and oracle

The relevant hostile control is finite-jet source lifting: the reviewed embedded-ring construction lifts arbitrary finite two-chart jets to actual source polynomials and recursively matches the chart Jacobian equation through any prescribed finite order. It defeats an argument that finite jets, chart compatibility, and source-ring membership alone force a global exact-J consequence. It is **not** a counterexample to the missing implication: the lifts are not asserted to satisfy `J(P,Q)=1` globally or to carry the required same factor/cofactor identity. The signed-factor control also has `J(0,0)=0`, so it cannot falsify an exact-Keller conclusion.

As an independent behavioral oracle for the coefficient conversion, `verify_support.py` enumerates source monomials and directly accumulates both the transformed `K` multiplier and the source Jacobian determinant. It passes for all 561 coefficient indices in its bounded box (`0<=i,j<=8`). The exceptional `(I,J)=(1,1)` enumeration has only the two nonzero cross terms `x` with `y`, reproducing the origin Jacobian scalar. This finite replay checks the algebraic conversion; the cone inequalities above give the unbounded finite-support proof.

**Disposition:** narrowed, no exact-J factor/cofactor invariant found. Further progress requires the displayed same-source implication; do not infer global route closure. The only named terminal edge here is `ROW8C_DISTINCT_IMAGE_SECTOR`, requiring both `ROW8C_CONTACT` and `ROW8C_GEOM_CONSUMPTION`. `COVERING_GLOBAL` still requires `COVERING_SOURCE_COVERAGE` and `COVERING_CASE_ASSEMBLY`.
