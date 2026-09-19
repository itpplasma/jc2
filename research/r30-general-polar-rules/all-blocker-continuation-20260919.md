# Continuation for every current blocker: exact targets and executable interfaces

19 September 2026. **AUTHOR MATHEMATICS / HANDOFF, not a reviewed JC2 proof.**
`PLAN.md` remains the sole live queue. This document is the detailed reasoning
and task specification referenced there; it is not a competing dashboard.
Read `native-mate-pencil-and-source-bridge-20260919.md` first.

## What changed, and what did not

The present contribution is more than a list of proposed tasks:

* a proof derives the entire actual Q rectangle from all positive weights;
* target-polynomial cancellation removes even Q scales when r=2;
* a source proof supplies the rational constant field for every submersion;
* a trace-dual argument gives the explicit normal-form cutoff B=2d^2-d;
* an implemented affine matrix pencil tests ALL mate degrees for a fixed P;
* unique normal-form coefficients distinguish polynomial from rational mates;
* an all-degree cyclic family is classified and excluded for polynomial mates.

All these are AUTHOR candidates awaiting fresh independent review. The executed
finite checks do not themselves certify the universal cutoff or source bridge.
The concurrent sharper pole-divisor bound and separable formal theorem are
preserved; the new solver avoids the remaining normalization/basis construction
by using a larger explicit monomial space instead.

What is NOT supplied is a proof that the resulting target class is nonzero
for every minimal noncoordinate source. That is still a genuine mathematical
obligation. Do not replace it by the existence of the finite algorithm, a
matrix dimension, or a list of successful specializations.

## A. Source coverage: use the literal P, not a guessed terminal chart

INPUT: the original P,Q and the actual reduction/coordinate maps, with
J(P,Q)=kappa!=0. Normalize the mate by kappa only when needed.

PROVED-CANDIDATE MECHANISM: P is a submersion, so section 2 of the companion
proves ker J(P,-)=C(P). Try the d+1 determinant-one shears in section 3; at
least one makes the y-leading coefficient constant and nonzero. Record the
chosen shear and its inverse. Build C_P from the complete P, including every
translated-prefix and lower-support coefficient. No canonical jet membership,
finite-root condition, residual order one, or prefix removal is required.

LUNA DELIVERABLE: independently verify the normalization/Luroth source argument
and trace-dual cutoff. Then implement an independent matrix constructor and
compare exact columns, including source transforms, against the reference.
Test d=1, repeated infinity branches, nonprimitive faces and the existing
moving-center controls. Verify that the recovered mate in ORIGINAL coordinates
has exact constant Jacobian.

BOUNDARY: this is a source-complete adapter to the GLOBAL finite test, not a
proof of the old arbitrary-RNS-to-canonical-chart implication. Mark the latter
as bypassed for this route, not proved. The remaining challenge is to prove
an obstruction for all relevant inputs to this test.

## B. Actual scale/corner and q3 collisions

INPUT: literal attained P rectangle [0,4] x [0,6] and an actual polynomial mate.

PROVED-CANDIDATE MECHANISM: section 1 derives Q support [0,2s] x [0,3s] at
its actual scale s. Whenever s is even, subtract its leading scalar multiple
of P^(s/2), preserving the full Keller identity and decreasing deg Q. The
process must end at odd s. The opposite-face common-square conditions then
follow. This is stronger than the total-degree-only step in notes 96/97.

LUNA DELIVERABLE: review this with both coordinate weights tending to an axis,
not just total degree. Integrate only the bounded-P-rectangle consequence.
Do not import any unverified RNS passport condition through intermediate target
changes. Reconcile the old advertised-box issue by rebuilding rows at the
actual scale, rather than requiring equality with an arbitrary upper bound.

FOR [6] AND [4,2]: use the literal packet bands from
`check_q3_collision_lower_rows.py`, retaining b0,b1,b2,c0,c1,c2,d0 and the
actual leakage/source equations. Common-power shadows no longer define a
terminal scale sector. Either use the complete inhomogeneous Keller rows at
odd actual scale, or the scale-free matrix C_P. The latter is at most
1945 x 1864 for degree ten and includes the target 1, not only homogeneous
rows. Exploit structure before a dense symbolic elimination.

UNSOLVED: neither collision stratum is excluded by the rectangle theorem.
The q3 family remains a calibration unless a separate original-source theorem
puts an admissible minimal case there. A generic or empty sliced stratum is
not the entire collision family.

## C. Native-Q image: a complete finite target and dual certificates

INPUT: the full monic-source normal-form pencil C_P(z)=C0+z*C1, with constant
column removed, from sections 3/4 of the companion. All matrices and targets
are over the actual coefficient field, with z=P on reconstruction.

The desired native class is exactly

    [e0] in coker_(C[z]) C_P,  e0 = coefficient vector of 1.

There are two genuinely different failures:

    no rational solution over C(z), OR
    the unique rational solution is not polynomial in z.

LUNA DELIVERABLE FOR THE FIRST FAILURE: output an exact row vector ell(z)
with ell*C_P=0 and ell*e0!=0. Clear denominators and verify in the original
coefficient ring. The reference solver does this on a smooth nonexact control.
There is a finite degree certificate: if rank[C_P,e0]>n=rank C_P, choose
n+1 rows with nonzero augmented minor. Cofactors of the n-column C_P submatrix
give ell with polynomial entries of degree <=n in z; ell*e0 is that augmented
minor. This is not an arbitrarily truncated syzygy search.

For a proposed degree L write ell=sum ell_j*z^j. Its equations are

    ell_0*C0=0,
    ell_j*C0+ell_(j-1)*C1=0,
    ell_L*C1=0.

Use the existing source-coupled local resonance or mixed-polar functional as
a seed and try to extend it through this exact finite recurrence. Failure to
extend a seed does not prove the entire kernel has no obstruction.

PARAMETER FAMILIES: a rational generic certificate is valid only where its
denominators and nonzero target pairing remain nonzero. On their zero loci,
keep all equations and switch pivots; do not silently delete the locus.
A finite cover of a FIXED-degree algebraic family can be certified by a unit
ideal after the actual source saturations. Uniformity in unbounded degree
still needs a structural proof or a legitimate induction, not finite sampling.

## D. Resonant polynomial descent: compute torsion, not more local primitives

The reviewed lowest-weight resonance is a necessary condition, and the new
separable formal theorem and terminal compiler strengthen it locally. Their
formal positive outputs are not rational, let alone polynomial, mates.

PROVED-CANDIDATE MECHANISM: solve C_P*a=e0 over C(z). Because the constant
column has been removed and ker(delta)=C(P), there is at most one a.
Reduce every rational entry to lowest terms. A nonconstant z denominator
is an exact obstruction to ANY polynomial mate; it cannot be removed by
adding rho(P), since that affects only the omitted constant normal-form column.
Conversely a polynomial coefficient vector gives an actual polynomial mate.

LUNA DELIVERABLE: on rationally compatible sources, compute the denominator
and a certified nonzero principal part of at least one NORMALIZED coefficient.
Do not test a random primitive before normalizing. Compare with R28's
componentwise pole vectors; the two formulations must agree on every control.
An optional Smith computation U*C_P*V=diag(d_i) over C[z] gives equivalent
divisibility tests d_i | (U*e0)_i, after the free-part consistency test.

For a finite fiber z=c, the exact local recurrence is

    C_P(c)*a_j + C1*a_(j-1) = (e0 if j=0 else 0).

A pole solution begins at a negative j. Under rational consistency, the
valuation of a nonsingular n-minor is at most n because the pencil is affine.
Hence every local Smith exponent is <=n. This gives a finite local torsion
check (modulo (z-c)^(n+1)), not an indefinitely increasing jet cutoff.
Use the actual residue field for algebraic c and retain all conjugates.

Completed controls include the earlier P_(n,b) family and the companion's
x+x^m*y^n family: n | m-1 permits rational primitives in the latter, but
all of them fail polynomial descent. This demonstrates the exact mechanism
without claiming that all resonant RNS sources belong to either family.

## E. Capacity and existing polar infrastructure

Preserve the primitive I_primary theorem, all-component correction, U1/U2
interfaces and actual opposite-resultant accounting. Do not rerun their
proof campaigns as a substitute for C or D.

The broad strict B_extra bound defeated by the smooth saturation family stays
retired at that broad scope. A narrower canonical/source-specific inequality
has NOT been disproved just because that larger-family example exists.
The new route does not need a strict scalar capacity gap: a saturated budget
can still carry a nonzero torsion class [e0]. A cokernel dimension of
(d-1)^2 does not itself show that THIS class is nonzero. Coordinate controls
explicitly prevent that inference.

LUNA DELIVERABLE: map an established source-linked polar or residue functional
to a verified dual vector or local torsion functional for C_P. If no such map
is found, keep it as an alternative invariant, not a presumed identification
between a truncated matrix cokernel and de Rham cohomology.

## F. Final coverage and the four inverse identities

The exact remaining global theorem for this route is:

    Every genuinely minimal noncoordinate source allowed by the
    original-input reductions has [e0] != 0 in coker C_P.

One complete proof of that statement is enough; it need not prove both the
old canonical-chart bridge and an independent P-only capacity inequality.
The algorithm offers a complete fixed-source dichotomy, not a proof of the
quantified assertion. A finite list of q3 tests does not prove it either.

Maintain a source ledger with original P,Q; actual degree d; every allowed
source and target transform and its inverse; exact reduction hypotheses;
chosen monic shear; full matrix/target construction; and one of:

    (i) rational dual certificate,
    (ii) normalized torsion certificate,
    (iii) recovered polynomial mate with exact Jacobian.

Cases (i)/(ii) contradict a hypothetical mate. Case (iii) is NOT automatically
a counterexample and NOT automatically an automorphism. Use the actual
coordinate/degree-descent theory or an explicit noninvertibility proof there.
Do not dispose of positive instances merely by naming P noncoordinate without
an independently justified minimal-source hypothesis.

If a coordinate certificate C[x,y]=C[P,S] with J(P,S)=1 is available, write
Q=kappa*S+h(P). If x=X(P,S), y=Y(P,S), construct

    A(U,V)=X(U,(V-h(U))/kappa),
    B(U,V)=Y(U,(V-h(U))/kappa).

These formulas solve the constructive consumer. Verify ALL FOUR identities
by exact substitution:

    A(P,Q)=x, B(P,Q)=y, P(A,B)=U, Q(A,B)=V.

As a check, for P=(x+y^2)^2+y and Q=-(x+y^2), take
A=-V-(U-V^2)^2 and B=U-V^2. The last two identities also follow from the first
two and algebraic independence of P,Q, but keep all four explicit in the
terminal artifact. When composing recorded source/target moves, reverse their
order and retain their inverses rather than only a terminal chart pair.

## Review and execution order

First review the rectangle reduction and the native-pencil completeness proof
with separate reviewers who did not author them. Then run the independent
constructor and the existing exact controls. Only after review should their
precise scopes enter the canonical proof graph/Lean interfaces. Do not freeze
a review status from the author's successful regression log.

Keep discovery running in parallel: one source-family dual-certificate lane
and one resonant torsion lane, with non-overlapping files. The fixed-source
implementation is complete for rational inputs but is not a comprehensive
symbolic family engine; build source strata and sparse blocks explicitly.
Focus on structural nonvanishing, not adding another arbitrary Q-degree cap
or another family with no coverage consequence. Preserve concurrent notes
98/99 and the separable/global-cutoff work.

The honest completion boundary is now sharper: the proposed source adapter,
all-mate-degree finite formulation, and normalized polynomial-descent test
have proofs to review and runnable controls. The source-UNIFORM nonvanishing
or a genuine positive noninvertible case still needs discovery.
