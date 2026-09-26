# Worker audit: aligned quartic all-patch exclusion

26 September 2026. **The exact aligned profile is excluded for every full
array specialization.** Scope: the unchanged pair over C in the literal ring
`I=C[s,t] intersect C[1/s,s+s^3*t]`, with `(d,h,k)=(3,2,3)`, leading data
and full power support exactly as stated in `result.md`, and `J(P,Q)=kappa`
nonzero. No other profile or transfer is included. This is a worker audit,
not the required fresh independent Luna review or controller promotion.

## Audit finding

The finite solve and its converse have already been reconstructed
independently in `../independent-luna-20260926/result.md` and
`../worker-audit-luna-20260926/result.md`: after fixing the complete leading
coefficient of Q, the finite basis of `I_(q-1)` parametrizes every remaining
membership coefficient. The high-degree Wronskian rows plus the actual
`C1=0` and `C0=kappa` rows are necessary and sufficient for the complete
power, membership and constant-Jacobian system. Its coefficient matrix has
full column rank at every allowed P, so the union of all maximal-minor
compatibility patches, with `tau*kappa*Hprofile != 0`, is the exact source
feasibility locus. In particular every point on any patch reconstructs one
and the same kind of complete source pair; this is an exact converse, not a
necessary-only linearization.

The aligned-profile proof in `result.md` eliminates that source locus without
choosing a pivot. Its vector field is constructed from the same P,Q and
nonzero kappa, so it obeys `E(P)=2P`, `E(Q)=3Q`, and `div(E)=5`. Literal
membership yields the two chart identities used there. The first membership
identity forces `deg b<=3`; the second forces `c=-b_3`. At every zero of E,
the nonzero source Jacobian makes `(P,Q)` local coordinates, so the
linearization has eigenvalues 2 and 3 and determinant 6. For `s!=0`, the
remaining equilibrium equation is the displayed `q(s)=0`, with
`-q'(s)/s=6`. The root-count argument excludes `b_0!=0`; treating the entire
`s=0` fibre separately leaves only `b_1=2` or 3 and the final formal
coordinate/divisibility contradiction. These cases partition b0=0 without
canceling at s=0. Thus the proof is uniform in every coefficient of P and in
all endpoint values compatible with `C0=kappa`, `C1=0`.

Consequently, although no separate Groebner unit certificate was computed
for each determinant patch, every patch open in the exact criterion is empty:
a point in one would reconstruct a pair contradicted by the global argument.
This addresses vanishing of any selected pivot as well as generic pivots.
It is stronger than merely forcing a chosen Cramer's numerator to vanish on
one chart; it proves no strict nonzero-J compatible point exists anywhere on
the aligned profile's union of charts.

## Scope boundary

The result is an exact no-go only for the aligned `(3,2,3)` profile
`r=s^6`, `A0=s^12`, `B0=s^18`, `lambda=1`, `G0=gamma*s^10`, `gamma!=0`.
It does not prove an exclusion for other repeated-root profiles, all varying
leading polynomials, q>1, or all of W16. No source-to-cover transfer, chart
admission, or target-ring integrality conclusion is made.
