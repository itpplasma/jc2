# Y7 q=3 packet/front-end chart adapter: elementary no-go and remaining routes

19 September 2026. `EXACT-COMPUTATION-SCOPED`, with the H1/H2 adapter still
open.

This packet attacks the precise gap identified by notes 140/141 and
107/111. The matched minimal-source front end at

\[
(\alpha,\beta,p)=(2,3,2)
\]

has the signed strip

\[
j-i\le p(\beta-\alpha)=2.
\]

The literal packet-13 normalized source family has selected weight level

\[
i-2j=-8,
\qquad
\{(i,j)\}=\{(0,4),(2,5),(4,6)\},
\]

with exact coefficients (1,-2,1). The first two points have strip values
4 and 3, so they violate the front-end strip; ((4,6)) lies on its bound.

## Exact elementary-operation audit

The checker consumes the literal full packet family from packet 13, so its
P-side corner is exactly (x^4y^6) with coefficient one. It verifies:

1. A diagonal source scaling preserves exponent vectors. After the legal
   corner normalization (a^4b^6=1), the three selected coefficients are
   still nonzero and the two strip violations remain.

2. An affine (y)-translation preserves the H1 P-box and the H2 rectangle
   shape, but the leading selected coefficients remain
   [
   [x^0y^4]=b^4,\quad [x^2y^5]=-2a^2b^5,\quad
   [x^4y^6]=a^4b^6,
   ]
   so the offending points cannot disappear. An (x)-translation with
   nonzero translation constant creates an (X^3Y^6) term with coefficient
   (4a^3cb^6), which itself violates (j-i\le2); the zero-translation
   branch is already covered by diagonal/(y)-translation cases.

3. A nonconstant elementary (x)-triangular source shear
   (x=aX+f(Y), y=bY+d), with (deg f=k\ge1), has
   [
   \deg_Y P(aX+f(Y),bY+d)=6+4k>6.
   ]
   The leading (x^4y^6) term is the unique contribution at that degree,
   so cancellation is impossible. Dually,
   (y=bY+g(X)) with (deg g=k\ge1) gives
   [
   \deg_X P(aX+c,bY+g(X))=4+6k>4.
   ]
   Thus nonconstant elementary triangular source operations fail H1 before
   they can repair the strip.

4. A general linear mixing has leading form
   [
   (AX+BY)^4(CX+DY)^6.
   ]
   Its pure (X^{10}) and (Y^{10}) coefficients are (A^4C^6) and
   (B^4D^6). Under invertibility, avoiding both forbidden degree-10 terms
   leaves diagonal or anti-diagonal cases. The anti-diagonal sends the corner
   to (X^6Y^4), outside the fixed H1 box ([0,4]\times[0,6]). Therefore
   no non-monomial linear mixing preserves the fixed H1 corner/box.

5. A target triangular shear (Q\mapsto Q+\phi(P)) preserves the Jacobian,
   but leaves (P) unchanged. It therefore cannot remove the two P-side
   packet strip violations; its Q-side H2 rectangle and corner would still
   require a separate recheck.

These are exact symbolic controls, not numerical samples. The nonconstant
shear formulas are proved by the unique leading-degree term and exercised in
the checker for degrees 1, 2, and 3.

## What this does and does not close

Within the elementary diagonal/affine-triangular source operations and target
triangular shears that preserve the stated H1/H2 contract, no chart
identification exists. This strengthens the prior warning: the mismatch is
not removable by rescaling, translation, an elementary source shear, or a
target shear.

It does **not** prove that no arbitrary composed polynomial automorphism or
other source-coordinate theorem can identify the charts. The remaining legal
routes are:

- prove a direct source-faithful identification of the two literal charts;
- analyze arbitrary composed polynomial automorphisms with the H1/H2 marked
  support constraints;
- derive H3 directly in packet-13 coordinates, without importing the
  front-end strip;
- construct a toric/formal adapter and prove descent back to the original
  H1/H2 source rectangle.

## First unsupported implication

The exact first gap remains

```text
literal packet-13 q=3 RNS source
  => the same matched minimal-source front-end chart
     with the front-end signed strip and marked coordinates.
```

The checker does not infer this bridge, and the no-go controls do not imply
that the packet source cannot satisfy H3 by a mechanism internal to packet
13. H1/H2 and H3 remain separate inputs for the fixed-cell consumers.

## Replay and nonclaims

```text
PYTHONDONTWRITEBYTECODE=1 python3 \
  research/r30-general-polar-rules/157-y7-q3-chart-adapter/check_y7_q3_chart_adapter.py
```

Expected status:

```text
PASS_SCOPED_ELEMENTARY_CHART_NO_GO_WITH_REMAINING_ROUTE_OPEN
```

This packet does not prove a universal adapter, H3, a q=3 closure, a Keller
counterexample, or JC2.
