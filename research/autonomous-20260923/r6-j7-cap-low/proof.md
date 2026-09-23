# Full special (4,10), I=1, j=7 source-sector exclusion

23 September 2026. **AUTHOR-PROOF; fresh independent review required.**
Owner: independent Astra Low R6 cap worker. No authoritative edits.

## Theorem and original source

There is no actual plane polynomial Keller map over C whose complete
nonempty reduced nonproper divisor D is irreducible, has birational
polynomial normalization A1 -> D of exact coordinate degrees (4,10),
intrinsic finite excess I=1, and first odd literal infinity exponent
j=7. Its literal marked end is C_(2,13)(T(2,5)). No normal-index
bound is assumed. The new cap calculation excludes e=5,6; the final
composition uses the reviewed cusp ceiling and earlier low-index and
node-free exclusions.

Keep R=C[P,Q] inside S=C[x,y], its actual finite normalizer Y, the
original open plane X=Spec S, full missing support, retained labels,
one connector frame, and the full actual-source C/126 and C/287
interfaces. Lowercase p(t),q(t) parametrize D, not the Keller map;
birational means C(p,q)=C(t), not C[p,q]=C[t]. Intrinsic I is the
sum of mult(beta)-1 over all finite analytic branches.

## Reviewed inputs

1. `research/frontier-prompts-20260921/R1-TUBE/slack-one-445e31a3-astra/01-source-extension.md`
   sections 0--3 and its `review-luna-full-8037da93/review.md`:
   the degree-free I=1 actual-source entrance at a finite multibranch
   point gives e>=2, mu=2e, smooth Y, one residue-one missing M=A1
   of index e, and a finite isolated cusp (2,2e-1). Only the reviewed
   01 scope is used, not its rejected later composition.
2. `research/coord-20260922/w7r3-r6a-cap-si-scope-audit/proof.md` with
   `review-opus/review.md`, and the actual (4,10) application in
   `research/coord-20260922/bb3-r6b-lemma-w-all-types/review-opus/review.md`
   section 3: CAP-SI identifies the literal cable a=20-j. The latter
   review also excludes e<=4 at every odd a from 1 to 19, with its
   repair R1 included. Author-level Lemma W is not an input.
3. `research/unblock-round-20260920/torsion/workers-20260921/SI-stein-trace/bridge-b-astra/proof.md`
   and `review-luna-20260922/review.md`: signed marked-cap reduction.
4. `research/connector-20260923/r6-c25-a17-e5/proof.md`, sections 1--3,
   and `review-luna/review.md`; its `extension.md`, sections 1--2,
   and `review-luna/extension-review.md`: full source star, S3 integral
   homology, companion Euler equation, and ordinary one-boundary
   companion obstruction. The same companion T(2,5) is retained;
   the changed a=13 outer slope is derived below.
5. `research/coord-20260922/bl2-r6b-410-cusp-ceiling/proof.md`, with
   `research/coord-20260922/bl3-review-c410-cusp-ceiling/review.md`:
   C410 gives n<=11 for a finite cusp (2,n) on a birational polynomial
   (4,10) curve whose first odd literal infinity exponent j is >=5.
6. `research/frontier-prompts-20260921/R1-TUBE/source-equality-04b870fa-astra/node-free-exclusion.md`
   with `review-node-free-694ae756/review.md`: a complete nonempty
   irreducible A1-normalized actual nonproper divisor cannot be
   unibranch at every finite point, with no degree or end restriction.

All these inputs already have their cited scoped independent reviews;
the manifest pins their bytes. This author packet does not self-review.

## Changed cap equations and the A=1 checkpoint

For a=13, the exact signed constants are

    c_inf=2(2-1)(5-1)+(13-1)=20, B=2*13-20=6.

Put G=gcd(e,6), N=e/G, A=6/G. The distinguished cable C_* has
fibre degree N and lifted fibre A*m_M-N*lambda. With k retained
boundaries its degree is N(G+k), 0<=k<=G. After the retained fillings,
its base genus b, outer boundary count t>=1, and inherited order-two
cone count v satisfy

    4b+2(t-1)+v=G-k.                                  (1)

The missing filling adds a genuine cone of order A only if A>1.
If A=1 it is a regular filling, not a further order-two cone.
Embedding the filled piece in the actual S3 forces b=0 and v<=1;
only when A is even and >1 may one infer v=0 in advance.

Retain all lifted companion tori. The source incidence graph is a
tree, and all other cable components become solid-torus leaves under
retained filling. Consequently each raw companion has exactly one
edge to C_*; fill its attached retained leaves to obtain Q_i inside
the same S3. Let L_i be its edge degree, n_i its fibre degree,
q_i=L_i/n_i, and r_i its number of retained leaves. The reviewed
star and regular-fill calculations give

    D_i=n_i(q_i+r_i), sum L_i=N(G+k), sum D_i=2e,
    7r_i=3q_i+E_i, E_i in {10,5,2,-3}.                 (2)

For completeness, Q_i has genus-zero base and at most one cone of
each order 2 and 5, since it is a one-boundary submanifold of S3.
Its orbifold Euler characteristic is
1-a2/2-4a5/5=-3(q_i+r_i)/10+r_i, giving (2).
Retained leaves have degree n_i and fill regularly because their
meridian m0 is trivial and h0=10m0+ell0. None is discarded.

An ordinary one-boundary degree-D companion cover inside S3 requires
gcd(D,10)=1. Indeed without retained leaves its negative base Euler
characteristic can only be -3/10 among the homology-allowed values
1,1/2,1/5,-3/10. Its base degree is therefore one and its fibre is a
full D-cycle. The torus-knot relations x^2=y^5=h0 require square and
fifth roots of that cycle; thus 2 and 5 must be invertible modulo D.
In particular even D is impossible.

## e=5 and e=6 exclusions

At e=5, (G,N,A)=(1,5,6). The genuine even-order cap forces v=0,
so (1) gives k=1,t=1. All 2e sheets lie in C_*; the sole companion
has no retained leaves and is an ordinary degree-ten cover. This
contradicts the preceding obstruction.

At e=6, (G,N,A)=(6,1,1). On the target splice torus the positive
meridian and preferred longitude give

    hC=13m0+2ell0, d=7m0+ell0, h0=10m0+ell0=7d-3hC.

The determinant of (d,hC) is one. Since N=1, hC acts trivially on
each distinguished outer torus orbit. Its degree ell=L orbit is a
single cycle of d. Hence h0=d^7 has cycle length n=L/gcd(L,7), and

    q=L/n=gcd(L,7) in {1,7}.                         (3)

For q=7, the right side 3q+E of (2) is 31,26,23 or18; none is
divisible by seven. Thus q=7 is impossible. For q=1 it is 13,8,5
or0; only the last gives a nonnegative integer r, namely r=0.
All companions therefore have D_i=L_i. Summing (2) yields
12=6+k, so k=6=G. Now (1), by nonnegativity alone, forces
b=0,t=1,v=0. The sole companion is an ordinary degree-twelve
one-boundary cover, impossible.

This step does not pretend that the A=1 cap produces a cone. Even
allowing v=1 at the checkpoint leaves no record after the degree
totals are imposed. This is the cheapest decisive test of the regular
cap case; no simultaneous-filling or uniqueness theorem is needed.

## Full actual-source composition

Write u=q^(-1/10) and p=u^(-4) sum_i a_i u^i at the unique normalized
end. The first odd nonzero index is j in both C410 and CAP-SI.
Thus j=7 gives a1=a3=a5=0,a7!=0, so C410's j>=5 assumption holds,
and CAP-SI gives a=20-j=13. Root-of-unity choices preserve these
vanishing conditions. Exact degrees and C(p,q)=C(t) are precisely
C410's polynomial-curve hypotheses.

If D has no finite multibranch point, input 6 excludes it. Otherwise
input 1 gives the cusp (2,2e-1), and input 5 implies

    2e-1<=11, hence 2<=e<=6.

The cusp exponent is unrelated to the cable fibre variable N=e/G.
It is the exponent of the same finite branch of the same D in both
imported statements. Input 2 excludes e=2,3,4, and the new cap
argument excludes e=5,6. This exhausts all cases and proves the theorem.

## Evidence boundary

The new information beyond the closest arithmetic controls is the
literal outer slope (3) together with all companion sheet totals in
the same S3. The consumer is precisely special j=7 R6(b). The exact
script checks the slope by finite torus translation and reconstructs
the companion equation from rational orbifold Euler characteristic;
the written finite exhaustion is the proof, not a numerical search.
The known local q=3,r=2 record is retained as a positive Euler control.

No abstract-cover sufficiency, j>=9, I>=2, reducible support, other
degree frame or unrestricted JC2 claim is made. The source S3 and
plane-curve cusp bound are dimension-two inputs absent from the
five-dimensional boundary of docs/control-normalization.md's control.
Fresh review must especially check the A=1 distinction, literal slope,
all-source sheet count and finite-multibranch/all-unibranch composition.
