# Exact transient growth defeats finite-growth heuristics

22 September 2026. AUTHOR-PROOF and EXACT-COMPUTATION-SCOPED; no independent
review, universal producer, or novelty claim. Base source revision:
`c0543bc10febd93180a422ae7bdc968cfc4346c0`.

Carrier: the original polynomial plane, with its exact inverse-Jacobian
coordinate derivations. Consumer: the proposed bounded mixed-derivative
orbit producer in `../hamiltonian-joint-lnd-low/result.md`. Closest hostile
control: the actual map in `docs/control-normalization.md`, including its
polynomial cotangent lift. The missing assertion remains genuinely
plane-specific bounded orbit growth. The present result rejects initial
positive degree growth as a diagnostic, not the bounded-orbit route.

## An all-degree hostile automorphism family

For integers n,m>=2 set

    P=x+y^n, Q=y+P^m.

These are two alternating triangular automorphisms, with determinant one
and explicit inverse

    x=A-(B-A^m)^n, y=B-A^m.

The normalized lifted target derivations are

    D_A=(1+nm y^(n-1)P^(m-1)) partial_x - mP^(m-1) partial_y,
    D_B=-n y^(n-1) partial_x + partial_y.

They satisfy D_A(P,Q)=(1,0), D_B(P,Q)=(0,1). Write d_k for the source total
degree of D_A^k x, using degree(0)=-1. Then d_0=1, and EXACTLY

    d_k=n+min(k,n)(nm-1)-nk             (1<=k<=nm),
    D_A^(nm+1)x=0.

In particular d_k grows strictly for 1<=k<=n, peaks at n²(m-1), and then
decreases by n per step until d_nm=0. Increasing n makes the initial
growing segment arbitrarily long. Its slope after the first step is
n(m-1)-1. Thus even a slope persisting for an arbitrary prescribed finite
number of steps can occur for locally nilpotent translations.

Proof and leading Newton data. At the original point put A=P,B=Q. The exact
translation formula is

    exp(hD_A)x=P+h-[y-((P+h)^m-P^m)]^n.

For k>=1 the coefficient of h^k in the last term is a sum indexed by
ceil(k/m)<=l<=min(k,n). Its l summand is a nonzero constant multiple of

    y^(n-l) P^(ml-k),

because the coefficient of h^k in ((P+h)^m-P^m)^l is P^(ml-k) times the
positive integer coefficient of z^k in ((1+z)^m-1)^l. Its source degree is
n-l+n(ml-k), strictly increasing in l. Therefore the l=min(k,n) term
has strictly largest source degree and cannot cancel with another l.
Since P has leading term y^n, the highest homogeneous form is a nonzero
multiple of the pure power y^d_k. The extra h term does not affect the
maximum, including k=1 because nm-1>=3. The h degree is exactly nm,
proving the cutoff without extrapolation. This proves the displayed formula.

More generally D_A^k D_B^j x, for 1<=j<=n and 0<=k<=m(n-j), has degree

    (n-j)+min(k,n-j)(nm-1)-nk.

This follows from the same coefficient argument after j derivatives in B;
outside that support it is zero. Thus the finite mixed Newton support has
an explicit triangular cutoff in target derivative indices, while the
source leading degrees can increase substantially inside it. That cutoff
comes from the explicit polynomial inverse; importing it into an arbitrary
Keller pair would assume the missing producer.

For generic-polynomial testing, the exact source polynomial
u=x²+xy+3y²+x+y has target A degree 2mn, with nonzero leading coefficient
from x². Hence D_A^(2mn)u is nonzero and D_A^(2mn+1)u=0. The nilpotence delay
is not a peculiarity of testing a source coordinate.

## Exact computation and independent oracle

`check.py` uses characteristic-zero rational symbolic arithmetic, source
variable orders (x,y) and (x,y,z), target order (A,B). No saturation,
localization, modular replacement, or numeric rounding is involved in the
plane calculation. `results.json` records:

| (n,m) | forward degrees | max degree of D_A^k x | nilpotence index | mixed x-orbit rank |
|---|---|---|---|---|
| (2,3) | (2,6) | 8 | 7 | 8 |
| (3,4) | (3,12) | 27 | 13 | 18 |
| (7,5) | (7,35) | 196 | 36 | 84 |

Every univariate iterate through its first zero is computed directly using
the polynomial source vector field, then checked independently against
ordinary target differentiation of the explicit inverse followed by exact
composition. The inverse composition itself is checked. Mixed ranks are
exact ranks of coefficient matrices after target differentiation; they are
finite example data, not universal estimates. For the first two cases the
generic u has nilpotence indices 13 and 25. A deliberately wrong sign in
the inverse-Jacobian vector field fails target normalization as required.

## Actual C3 and cotangent controls

For the exact original (a,b,c) map, the script independently checks
Jacobian determinant -2 and obtains D_a from its adjugate. The first five
source degrees of D_a^k x are 1,8,15,22,29. These five numbers alone imply
nothing about eventual nilpotence. The decisive separate certificate is
restriction to the closed invariant curve

    (x,y,z)=(t,-3/(2t),13/(2t²)), t!=0.

There the directly computed vector field equals (2t³,3t,-26), namely
2t³ times the derivative of the curve. Thus for all k>=0

    (D_a^k x)|curve=2^k(2k-1)!! t^(2k+1).

The script checks this identity on the five directly computed iterates;
its universal validity is induction under 2t³ d/dt. Distinct Laurent
powers prove infinite orbit rank. The cotangent lift of (c/2,b,a) restricts
on base-only polynomials to the same target derivation, so this infinite
rank certificate survives the polynomial symplectic control, without a
six-variable expansion or a claim of a new computation there.

## Outcome and reopening condition

There is no new plane-only cancellation certificate. A bounded source
filtration lowering every target derivative would suffice, but constructing
it from the explicit inverse in the examples simply encodes invertibility.
The computation sharply defeats finite rising-degree or finite rank-growth
heuristics; longer cutoffs add no mechanism. Reopen only with a specified
global cancellation invariant and a proved plane-specific ingredient that
is absent from the actual C3/cotangent control. The bounded-orbit threshold
from the companion task remains intact and unproved on arbitrary source
coordinates. No authority files were changed or commits/pushes made.
