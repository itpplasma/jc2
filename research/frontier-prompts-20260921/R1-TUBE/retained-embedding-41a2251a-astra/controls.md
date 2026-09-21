# Plane retained-curve candidates rejected by the actual embedding test

21 September 2026. AUTHOR-CANDIDATE, independent review pending.
This file is consumed only with `proof.md`. It is not a realized finite
normalization of a Keller map.

## 1. All-odd-index formulas

Fix odd `e>=3`, put `q=2e-1`, and define polynomials over `Q` by

    A(X)=sum_j binom(e,2j+1) X^j,
    B(X)=sum_j binom(e,2j) X^j,
    t(s)=s A(s^2)/B(s^2).

Both sums end at `(e-1)/2`. Equivalently

    B(s^2)+s A(s^2)=(1+s)^e,
    B(s^2)-s A(s^2)=(1-s)^e.

Thus

    t-1=(s-1)^e/B(s^2),   t+1=(s+1)^e/B(s^2),
    t'=e(1-s^2)^(e-1)/B(s^2)^2,
    X A(X)^2-B(X)^2=(X-1)^e.                           (1.1)

The Möbius coordinate `z=(1+s)/(1-s)` conjugates this map to the power
map followed by `w -> (w-1)/(w+1)`. It has degree `e` and is totally
ramified only at `s=1,-1`, with values `1,-1`. Its fibre at zero is
`s=0` together with the `e-1` roots of `A(s^2)`, all unramified.
Its `e` poles are infinity and the `e-1` roots of `B(s^2)`, all simple.

The roots of `A` and `B` are simple, nonzero, disjoint and different from
one. This follows from (1.1), or directly from the distinct roots of the
power map: `A(0)=e`, `B(0)=1`, `A(1)=B(1)=2^(e-1)`.

Let `Z` be the smooth affine curve obtained from `P1_s` by deleting those
`e` poles. Then `Z -> A1_t` is a connected FINITE degree-`e` cover with
exactly the reviewed finite branch census for `N=1`. Its completion has
`g=0,b=e`, so `2g+b=2(e-1)-e+2=e`.

The two node cycles are inverse. For `e=3 mod 4`, they also lie in the
opposite `A_e` classes required by the reviewed odd-index genus-zero
necessary condition. For `e=1 mod 4`, that additional actual-connector
condition already rejects this genus-zero cover; we make no claim that it
passes it. No global `A_(2e)` source representation is constructed.

## 2. Two explicit embeddings of the same affine curve in the plane

For `rho=1` or `2`, set

    G_rho(X)=(X-1) A(X)^rho B(X),
    R_rho: y^2 G_rho(x)^2 = x^q,
    x=s^2,   y=s^q/G_rho(s^2).                         (2.1)

The equation is irreducible over `C`: `x^q/G_rho(x)^2` is not a square in
`C(x)`, since its order at `x=0` is odd. Each zero of `G_rho` is nonzero,
so it gives no finite point of `R_rho`. The only finite singularity is the
origin. There `G_rho` is a unit, and `Y=y G_rho(x)` gives the analytic
equation `Y^2=x^q`, exactly the cusp `A_(2e-2)`.

For completeness, `G_rho` is a unit in the curve ring. Bezout polynomials
`a(x),b(x)` with `a(x)x^q+b(x)G_rho(x)=1` give

    1/G_rho = a(x)y^2 G_rho(x)+b(x).

The normalization is consequently the explicit finite extension

    C[s,1/G_rho(s^2)],       s^2=x,

and its fraction field is `C(s)`, since
`s=y G_rho(x)/x^(e-1)`. It is `Z` with the two node points `s=+/-1` and
the `e-1` nonzero points over `t=0` removed. The cusp point `s=0` is
retained. There are `2e+1` punctures in its projective completion, and

    chi(R_rho)=1-2e,

as in the reviewed original-source scalar ledger for `N=1`.
Changing `rho` does not change this normalization, the deleted points or
the abstract cuspidal curve: it changes its displayed plane embedding by
dividing one coordinate by the invertible function `A(x)` on the curve.
That division is not a polynomial automorphism of the ambient plane.

## 3. An actual morphism of the displayed affine curves

One can retain more than an abstract cover. Let

    C: V^2=U^q(U-1)^2,
    U=t^2,   V=t^q(t^2-1).

This is a rational affine plane curve with exactly one node, at `t=+/-1`,
and one cusp `(2,q)`, at `t=0`. Indeed its only identification away from
zero is the pair `+/-1`; the two tangents there have different slopes.

The following functions on `R_rho` are regular, since `B(x)` is a unit:

    U=x A(x)^2/B(x)^2,
    V=y G_rho(x) A(x)^q (x-1)^e/B(x)^(q+2).            (3.1)

They give a morphism `R_rho -> C` whose normalized map is exactly `t(s)`.
The identity in (1.1) proves the target equation. Away from the cusp it
is locally biholomorphic; all ramified node preimages have been deleted.
At the retained cusp, `t=s u(s^2)` with `u(0)=e!=0`; this is an invertible
odd reparametrization, and identifies the two completed cusp rings.
Thus it is also a local analytic isomorphism at that cusp.

This is a map between the SAME displayed plane curves. It is not a finite
map of affine planes, is not the original sheet action, and does not
construct `E subset Y`. In particular the missing cusp points have not
been glued into a smooth ambient surface with their required pairwise
contacts. No already reviewed exclusion for this particular target curve
is being challenged.

## 4. Exact failure of the source-coordinate condition

Suppose the displayed embedding `R_rho subset X=A2_(x,y)` were the retained
curve in a smooth affine extension `Y` with one missing prime `M`, and
that its marked node and missing-cusp points had the reviewed contacts.
Theorem 2 of `proof.md` applies to its literal coordinate `x`.

At both node ends, `x` has finite limit `1`. At every missing cusp end,
`x` is a root of `A(X)`, and no such root equals `1`. This contradicts the
one common value `c_x` on `M`. Thus neither displayed plane embedding can
occur as that actual retained/source configuration, for any odd `e>=3`.

There is an independent order check. The coordinate `y` has poles of
order one at the node ends and order `rho` at the missing cusp ends.
For `rho=1`, this directly contradicts the required factor of two in
contact lengths. For `rho=2`, those orders have the required ratio; the
other coordinate still fails the common-value condition. Therefore one
correctly weighted coordinate does not certify the simultaneous embedding.

At the first index `e=3`, the formulas are especially small:

    A=X+3,   B=3X+1,
    t=s(s^2+3)/(3s^2+1),
    R_rho: y^2[(x-1)(x+3)^rho(3x+1)]^2=x^5.

The node ends have `x=1`, the two missing cusp ends have `x=-3`, and
the three points over target infinity are left in the specified infinity
set. This supplies an exact degree-three retained-cover control, with
`chi(R)=-5`, and no guessed ambient source.

## 5. Positive and excluded-hypothesis controls

The existing graph-complement surface `Y_k` has transition

    x=u^(-1),   y=u^(2k) w-u^k,   M={u=0}.

It obeys Theorem 2: `x` has value infinity and pole order one along `M`;
`y` has value zero and vanishing order `k` there. Along a transverse
branch the orders are `-1,k`; along a branch with intersection two they
are `-2,2k`. Its unrelated finite map has source critical points and
does not realize the retained equality sector. It is a positive control
for this embedding theorem, not a negative control against Keller.

Affineness is essential: in `Y=A1_x times P1_y`, with open
`X=A1_x times A1_y`, the missing fibre is `M=A1_x times {infinity}`.
The source coordinate `x` is nonconstant on `M`. This surface is not
affine, and the coordinate lines acquire their infinity points. The
failure is exactly the hypothesis used in Lemma 1.

The finite checker verifies (1.1), squarefreeness/disjointness, the explicit
normalization relations and the contact-order failures. Its oracle for
ramification is differentiation of the rational map; its separate oracle
for endpoint contact orders is factor multiplicity in (2.1). It neither
certifies the universal paper proof nor supplies the missing ambient map.
