# Independent proof audit — translate-diagonal codimension in Fable32 §6

VERDICT: FAIL WITH SCOPE (the k=0 Lemma-L application is not justified;
the generic-member identification itself is not refuted)

## REVIEWED SCOPE:

I checked the coordinate model for

    T_k={(Q_1,Q_2) in Poly_n^2: deg(Q_2-Q_1)<=k},

the diagonal locus, the common target-translation quotient, and the use of
codimension in Fable32 §6 to remove the whole-u-line Bad locus.  I did not
review the universal product decomposition, the tuple root epimorphism, the
mixed-braid countercontrol, or the proposed generic translate computation.

## FROZEN INPUTS:

The correction packet `/tmp/codex-union-diagonal-codimension.md` has SHA-256
`34fe7f5c77149b10b2dc54adc3edb0973dcda22e35aad1cda3d7b34e15454bbf`.
The cited research source is commit `bfb69ba81abf9bd75896ea9854f2f411deb99c52`;
the Fable32 blob
`research/unblock-round-20260920/torsion/32-unions-universal-product-and-generic-marked-product.md`
has SHA-256
`4036a968bd7238c920b8b61208905443c83811b6ae76cecf9d63953f56de21e1`.
The Lemma-L source (torsion/26) has blob SHA-256
`9291be186ca50f04385eeb2949bfb47dc570f9f7ddc386c4204bb0dc4df7eb37`.

## FIRST BAD BRIDGE:

The first invalid implication is Fable32 §6's assertion

    “the locus Q_1=Q_2 has codimension n>=2,”

followed by “Lemma S and Lemma L apply verbatim” for every k, including
k=0.  This is a coordinate error, not a failure of the generic-member
statement.

## COORDINATE CHECK:

For monic degree-n polynomials, Q_1 contributes n coordinates and the
difference contributes c_0,...,c_k.  The explicit affine isomorphism is

    Poly_n x A^(k+1) -> T_k,
    (Q,c_0,...,c_k) |-> (Q,Q+sum_(j=0)^k c_j z^j).

Thus dim(T_k)=n+k+1.  The diagonal is exactly c_0=...=c_k=0, of
dimension n, so

    codim_(T_k)(Q_1=Q_2)=k+1.

In particular T_0 has coordinates (Q,c_0), and the diagonal c_0=0 is a
divisor, not codimension n.  This matches the packet's direct check and
also the translate model printed in Fable32 §6:

    W_0 ~= {(Q,c): Q notin Disc, Q+c notin Disc} x C^2.

On the open subset where Q is off Disc, c=0 remains an actual divisor of
the parameter base; the discriminant exclusions do not remove it.

## QUOTIENT AND BAD-LOCUS CHECK:

Adding the same affine target translation to Q_1 and Q_2 changes common
coefficients only and leaves c_0,...,c_k unchanged.  Quotienting by the
common constant direction (the u-line quotient in Lemma L), or by both
common affine directions, therefore preserves codimension k+1.  For k=0
the diagonal is still c_0=0 in the quotient base.

At Q_1=Q_2 the two component discriminants agree.  Hence every u-line has
coincident factor punctures there: this is a whole-u-line Bad locus, exactly
the locus that Lemma L removes before asserting that the fibre image equals
the universal monodromy group.  Its meridian is not killed by the generic
codimension-at-least-two argument.  On the complement, a loop

    c_0 = epsilon exp(2*pi*i*t),   0<=t<=1,

with Q fixed and epsilon chosen away from the finitely many other forbidden
values, has winding number one under projection to c_0 and is not null in
the c_0 != 0 base.  This is enough to invalidate the stated removal
argument; it does not by itself compute the induced relation in the full
universal discriminant complement.

For k>=1 the diagonal has codimension k+1>=2, so this particular diagonal
obstruction disappears.  That does not independently verify all other
Lemma-L hypotheses or every other Bad component.

## EXACT CONSEQUENCE / REPAIR:

The blanket §6 conclusion “Lemma L applies verbatim” must be withdrawn for
k=0.  A valid narrow repair is to state the one-universal-group conclusion
only for k>=1, subject to the remaining Lemma-L checks.  To retain the
k=0 claim, supply a separate computation of the meridian around c_0=0 and
its action on the member-to-universal van Kampen quotient; merely imposing
c_0!=0 is not a free repair because it changes the base and introduces
that meridian.

The generic translate-member identification is not disproved: c_0!=0 is
indeed the generic part of T_0, and it may still have the universal group
after an additional argument.  What fails is only the claimed deduction
from codimension >=2 and the resulting all-members/off-Sigma universal
group statement for k=0.

## CONDITIONAL SUFFIX THAT SURVIVES:

The affine coordinate description of every T_k, the formula for finite
mutual intersections, the universal product construction, and the
identification of translates as k=0 degenerate members remain untouched at
this scope.  For k>=1, the diagonal is codimension at least two, so the
specific diagonal-removal obstruction is absent; no promotion of the full
Lemma-L theorem follows here.

## NON-CLAIMS:

This report does not assert that the k=0 universal group is different from
the group of a generic translate, that the tuple root map is non-surjective,
or that Fable32's generic-member claim is false.  It does not review
transversality, singular-fibre counts, infinity intersections, or the
mixed-braid kernel computation.

## REOPENING CONDITION:

Reopen the k=0 route only after an explicit base-meridian/van-Kampen
calculation proves that the divisor c_0=0 imposes no extra relation (or
accounts for the relation and still gives the claimed comparison).  The
codimension assertion itself cannot be repaired without changing the
statement.
