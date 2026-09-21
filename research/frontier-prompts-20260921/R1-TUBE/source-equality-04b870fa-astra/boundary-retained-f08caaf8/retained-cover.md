# The original retained pullback is irreducible and has a rigid branch census

21 September 2026. GPT-6 Astra Pro. **AUTHOR-PROOF; independent review pending.**
Source and conditional dependencies: boundary-reduction.md Section 1 and dependencies.json.

## 1. Statement

Keep the COMPLETE original equality sector, with N>=1 ordinary nodes,
mu=2e, one missing prime M of residue degree one and normal index e, and
one target cusp (2,(2e-1)v). The parent finite-germ identification is an
explicit author dependency. Sections 2--5 below do not require the new v=1
boundary reduction; the statements remain valid for every positive odd v
at the parent finite-normalizer scope. For the actual polynomial source,
boundary-reduction.md gives v=1.

Let h define C in the original target. Let R=F^{-1}(C) in X=A2, and let
E be its reduced closure in the SAME Y. Write E^nu for its normalization.

**Theorem.** R and E are irreducible, h(P,Q) is irreducible up to a nonzero
constant, and the induced finite map

    phi:E^nu -> C^nu=A1_t

has degree e. It is totally ramified, with a single point of index e, over
each of the 2N distinct node parameters. It is unramified at every other
finite parameter, including the cusp parameter. Over that cusp parameter
there are e distinct points: one belongs to the normalized source curve,
and e-1 are missing points lying above its intersection with M.

Let Ebar be the smooth projective completion of E^nu, g its genus and b the
number of points above t=infinity. Then

    2g+b = 2N(e-1)-e+2,
    1<=b<=e,  b==e (mod 2),  g>=(N-1)(e-1).             (1.1)

This is a statement about the retained curve, not a replacement of the
original source surface by another covering space.

## 2. Divisor and node calculation

Since F is etale and C is reduced, h(P,Q) is reduced. The complete finite
normalization gives the divisor equality

    div_Y(h composed with pi)=e M+E.                     (2.1)

Each component of E dominates C, since pi is finite; its generic residue
degree contributes to the retained total d=e. Normalizing these components
and the target gives a finite, initially possibly disconnected, degree-e
map to C^nu. Finiteness follows either from the local finite normalization
or from its integral coordinate rings: E is finite over C, and its
normalization is finite over E; the normalization coordinate t is integral
and belongs to each dominating normal component's fraction field.

At an ordinary target node choose analytic coordinates in which C is UV=0.
There are exactly two missing points of Y above it, no source points, and
the actual finite germs are

    (a,z)->(U,V)=(a,z^e),
    (a,z)->(U,V)=(z^e,a).

These are the parent Kummer identifications using the full local action.
In the first germ M is z=0, E is a=0, and E maps to the branch U=0 by
V=z^e. In the second germ the roles of the two target branches are reversed.
Thus over EACH of the two normalization parameters of this node, E^nu has
one point with ramification index e. These two points are distinct even
though their target is the same singular point of C.

A finite map from a disjoint union of normal curves, all dominating A1,
with total degree e cannot have an index-e point and any other component:
each additional component would contribute positive degree. Because N>=1,
one node already proves E^nu connected and E irreducible. R is a dense
nonempty open subset of E and is irreducible as well. Reducedness of
h(P,Q) then gives its asserted irreducibility. No geometric irreducibility
of an abstract generic fibre is assumed.

## 3. Full cusp factorization, uniformly in e

Set q=2e-1 and use the parent's rational polynomial H_e(X,z), characterized
by

    dH_e/dz=(z^2-X)^(e-1)/c_e,
    H_e(t^2,t)=t^q,
    c_e=integral_0^1 (s^2-1)^(e-1) ds !=0.

There is a nonzero constant A_e and e-1 pairwise distinct complex constants
lambda_j, none equal to 0 or 1, such that

    H_e(X,z)^2-X^q
      = A_e (z^2-X)^e product_(j=1)^(e-1)(z^2-lambda_j X).   (3.1)

Here is an all-e proof. Put k(s)=H_e(1,s). It is odd, has degree q,
k(1)=1, k(-1)=-1, and k'(s)=(s^2-1)^(e-1)/c_e. Therefore k(s)^2-1
has roots 1 and -1 of exact multiplicity e. Every other root is simple:
a multiple root would satisfy k=+/-1 and k'=0 and hence would be +/-1.
Zero is not a root. The other 2(e-1) roots occur in opposite pairs because
the polynomial is even. Their squares give the distinct lambda_j. Finally,
weighted homogeneity, with weights wt(X)=2 and wt(z)=1, homogenizes this
factorization to (3.1). This also accounts for X=0; no division by X is
used in the resulting polynomial identity.

The local finite map at the missing cusp is

    (u,z)->(U,V)=(u,H_e(u^v,z)),
    C: V^2=U^(qv),   M: z^2=u^v.

Consequently E has EXACTLY e-1 analytic branches there,

    E_j: z^2=lambda_j u^v.                               (3.2)

Since v is odd, each is unibranch with normalization
(u,z)=(s^2,alpha_j s^v), alpha_j^2=lambda_j. By (3.1),
H_e(1,alpha_j)=+/-1, so its map to C^nu is t=+/-s. It is unramified.
The remaining, retained source point has the identity germ over C and also
gives one unramified normalization point. These account for all e points.

For v=1 all E_j and M are smooth, each E_j meets M with intersection
multiplicity 2, and every pair E_j,E_k meets with multiplicity 2. This can
be checked in C[[u,z]] by subtracting their two equations. Hence at the
missing cusp E has delta invariant (e-1)(e-2), and the total finite
intersection length of E with M is 2N+2(e-1). These are local intersection
lengths on the original Y, not degrees of line bundles on a proper curve.

## 4. There are no unrecorded finite branch values

Over a smooth point of C the retained germs are identity germs; none meets
M, since the missing germ is the Kummer cover with reduced inverse image
just M. Over the nodes Section 2 applies, and over the sole cusp Section 3
applies. These exhaust C. Thus the branch values of phi in A1 are exactly
the 2N node parameters, each with ramification contribution e-1.

Extending the function t to Ebar gives a degree-e map to P1. The total
ramification contribution above infinity is e-b. Riemann--Hurwitz [RH]
therefore gives

    2g-2 = -2e + 2N(e-1) + (e-b),

which is (1.1). The bounds and parity follow from 1<=b<=e. In particular a
rational Ebar would force N=1 and b=e. We do not assume Ebar is rational
merely because the source SURFACE is rational.

## 5. Exact source punctures and the absence of a scalar contradiction

The normalization of R is obtained from E^nu by removing the 2N node
points and the e-1 missing cusp points. There are no other points of E on
M. Its number of points at infinity in Ebar is consequently

    b + 2N + e-1.

The curve R has exactly one affine singularity, namely the retained
unibranch cusp; normalization therefore leaves its topological Euler
characteristic unchanged. Direct calculation gives

    chi(R)=chi(R^nu)
          =e-2N(e-1)-2N-(e-1)=1-2Ne.                   (5.1)

This agrees with the original-source Euler ledger. It is NOT a new
contradiction. Similarly [E]=-e[M] and [K_Y]=(e-1)[M] are compatible with
adjunction on a nonproper curve; taking an unjustified projective degree
would lose the very infinity data still at issue.

## 6. Named consumer

This theorem replaces independent local retained-orbit choices by a SINGLE
irreducible algebraic degree-e covering curve with prescribed ramification.
The next file uses that source-native curve and actual even connector
monodromies to force opposite node exponents when e=3. No finite permutation
passport is assigned Euler characteristic one or declared to be a Keller
source. Independent review must audit the divisor-to-normalization adapter,
node total ramification and full cusp factorization before any promotion.
