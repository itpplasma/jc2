# The translate diagonal is a divisor, not codimension two

21 September 2026. Exact scope correction to torsion/32 section 6 at
main@bfb69ba8. Author countercheck, independent review requested.

Let Poly_n denote the affine space of monic degree-n polynomials. For
0<=k<=n-1 put

    T_k = {(Q1,Q2) in Poly_n^2 : deg(Q2-Q1)<=k}.

The coordinate map

    Poly_n x A^(k+1) -> T_k,
    (Q,c_0,...,c_k) -> (Q,Q+sum_(j=0)^k c_j z^j)

is an affine isomorphism, with polynomial inverse given by taking Q1 and
the coefficients of Q2-Q1. Therefore dim(T_k)=n+k+1, and the diagonal
Q1=Q2 is the subspace c_0=...=c_k=0 of dimension n. Its codimension is

    codim_(T_k)(Q1=Q2)=k+1,

not n. In the translate case k=0 it is the divisor c_0=0.

Simultaneous target translations of a graph-dual pair change both Q_i by
the same polynomial of degree at most one. They leave Q2-Q1 unchanged.
Thus quotienting by the common u-direction, or also the common v-direction,
does not increase this codimension: the diagonal remains the divisor c_0=0
in the corresponding affine quotient base.

At that diagonal the two member discriminants coincide, so every u-value
has coincident punctures between the two factors. This is exactly a whole
u-line in the bifurcation locus. Removing this Bad locus in the translate
case produces an affine base with a C* factor, not the simply connected
base justified by removing a codimension-at-least-two subset.

In particular the loop c_0=e^(2*pi*i*t), other coefficients fixed, is
not nullhomotopic in the complement of the diagonal: projection to c_0
has winding number one. This obstruction survives in the quotient base.
It does not assert that this loop necessarily survives in the total
discriminant complement, where additional relations must be computed.

## Exact consequence and nonclaims

Torsion/32 section 6's assertion that Lemma L applies verbatim because
the coincident-component locus has codimension n>=2 is false for k=0.
For k>=1 the displayed codimension is at least two, so this particular
obstruction disappears; other applicability conditions still require review.

This does NOT refute the algebraic universal-space construction, the tuple
root epimorphism, the independently reviewed mixed-braid countercontrol,
the existence of a universal group G_0, or the proposed identification of
generic translate members with G_0 itself. It identifies a missing proof:
one must calculate the base meridian around c_0=0 and its effect on the
member-to-universal group map, rather than killing it by a codimension
argument. Restricting c_0!=0 changes the base and introduces this meridian;
it is not a free repair of Lemma L.
