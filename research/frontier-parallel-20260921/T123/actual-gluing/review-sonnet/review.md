# Sonnet review: T123 actual-gluing packets 07-09

- Reviewer: fresh Sonnet, no subagents, no git writes. Base fea28153.
- Inputs (sha256 prefix): 07 `34b64bece580e48f`, 08 `f24655e89a7c57f1`,
  09 `ab629b3cb5a1a038`, check_finite_branch_transfer.py `d24d9738d040f9bc`;
  dependency higher-singularities/01 `2a871f323347a638`, /03 `e4239d94228fbecc`.
- 07 verdict: CONDITIONAL. Transfer identity, Euler elimination and the
  six-case table reconstructed and spot-checked correct; conditional on
  actual-gluing/04-05 (unreviewed cap producers) and 02's R2 collar repair.
- 08 verdict: INDEPENDENT-PASS-WITH-SCOPE for exactly what it claims: an
  explicit topological exterior-cover family satisfying every necessary
  numerical condition, NOT a Keller source. k=0 permutations independently
  recomputed and match.
- 09 verdict: CONDITIONAL. Formulas (P)/(D) and both worked examples
  reproduced by hand and by rerunning check_finite_branch_transfer.py; no
  arithmetic or logical error found. Conditional on higher-singularities/01
  (unreviewed) and transitively on 07's conditionality.
- 10+12k exclusion of a b>=2 branch point: CONFIRMED by the direct argument
  in 09 Sec.1 alone (2m>mu for all k), needing only the local capacity
  inequality, not the full (B)/(P) machinery.

## Packet 07 (global transfer, six-cap patterns)

Reconstructed: transfer identity tr[m]=sum[m_j], tr[h]=mu[h] (T); orbifold
identity eliminating mu, e_j, alpha_j into (U); six-case table from (S)
t+u<=2 with c=u+v>=1. Verified exhaustive (6 pairs with t+u<=2); spot-
checked row (0,1) via (U): a=L+1, matches. Honest scope: necessary-list,
not exclusion. Weak point: depends on actual-gluing/02 (04, 05 unreviewed)
for the cap/meridian data; review-opus covers only 01-02. No error found.

## Packet 08 (semilinear tails, exterior survivors)

The k=0 grafted-tree permutations were independently recomputed: cycle
types x:[1,3,3,3], y:[2,4,4], m=xy:[1,1,1,1,6], x^3=y^4=identity, all
matching claimed (8)/(9). The general-k graft argument (uniform valency,
+7 edges per graft) is a clean induction, not re-verified past k=0 here
(budget), but the anchor plus the ribbon Euler identity make it credible.
The disclaimer is accurate and load-bearing: a topological control, not a
Keller source; Sec.5's retained-only filling is a nontrivial trefoil
group, so a source epimorphism is still missing -- why 07+08 alone cannot
close the family.

## Packet 09 (finite-branch capacity forcing)

Chain reproduced by hand: A*e+1=L*(alpha-e) from e*a=alpha*L-1, a=L+A;
solving gives mu=pq*r/A (A*alpha+1 telescopes to (L+A)*r), e=(Lr-1)/A,
d=(Rr+1)/A; n_z+Delta_z=mu(1-b)+bd simplifies to [b-r(bL-pq)]/A, matching
(D). Both worked examples reproduced independently: (3,4,b=2) equality
case gives (A,mu) in {(1,12),(2,6),(3,4)}; (3,5,b=2) gives (A,r,mu) in
{(1,1,15),(1,2,30),(3,2,10),(5,2,6)} -- both match the independently
coded candidate() in check_finite_branch_transfer.py.

Sec.1's direct exclusion for the family: mu=10+12k, m=6+7k (consistent
with 08's d=4+5k, e=6+7k). 2m-mu=2+2k>0 for all k>=0, so b*m<=mu (from
higher-singularities (1)-(2), needing only n_p,Delta_p>=0) is violated at
b=2 for every k -- the step behind review-opus's "M=6+7k>mu/2" line; it
does NOT need Sec.2-4's (B)/(P)/(D) apparatus, a separate general theorem
applied afterward to bare (3,4) points.

First bad bridge: none found in 07-09's own arithmetic/logic. The
conditionality is entirely inherited: higher-singularities/01's Hodge-
index argument and Borisov citation, and actual-gluing/04-05's cap-
producer premises, are unreviewed. Applicability to an actual Keller
normalizer rests on the pre-existing C/03 interface (pi:Y->C^2 finite,
H_1(Z;Q)=0, chi(X)=1), assumed identically and not re-derived here. The
unibranch alternative for this same (3,4) family still routes through
CUSP/Lin-Zaidenberg per review-opus; 07-09 add nothing there. Priority:
fresh review of higher-singularities/01-03 and actual-gluing/04-05,
which would upgrade 09 to INDEPENDENT-PASS-WITH-SCOPE.
