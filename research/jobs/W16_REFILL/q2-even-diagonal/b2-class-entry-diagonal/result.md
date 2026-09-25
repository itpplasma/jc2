# Diagonal q=2 profiles do not enter the listed B2 support classes

25 September 2026. Same-intersection-ring control for the conditional diagonal
profile `q=2,e=1,beta=w^2`, `R=d` with even `d>=4`, `gcd(d,R)>=3`, and
coprime `h,k>=2`. This tests only whether the leading-profile and first two
Jacobian-row restrictions force a named B2 support class.

## Exact coordinate transfer

Use the reviewed conditional intersection

```text
S intersect T = C[Y,Z,B],   Z=XY^2,   B=X(Z-1)=X^2Y^2-X,
```
with its reviewed B2 coordinates

```text
x=Y,   v=1-Z,   r=B,
 x^2 r=v(v-1),   wt(x,v,r)=(1,0,-2).
```
Thus a source monomial `X^aY^j` has B2 weight `j-2a`, the negative of the
q=2 chart weight `nu=2a-j`. This is an exact ring-coordinate transfer for
the specified chart; it does not identify source and cover fraction fields
or admit the chart for an actual Keller source.

## A common-intersection control

Let `D=dh`, `E=dk`, and define, in the same source polynomial ring,

```text
P = B^(D/2) + Y + Y^2 + Y^3 + Y^4,
Q = B^(E/2) + Y + Y^2 + Y^3 + Y^4.
```

These are polynomials because `d` is even. Each lies in `C[Y,Z,B]=S intersect
T`, since all displayed terms are intersection generators or their powers.
Their `Y` degrees are `D,E`, with leading coefficients

```text
lc_Y(P)=X^D=(X^d)^h,    lc_Y(Q)=X^E=(X^d)^k.
```
So they have the stipulated common diagonal profile `rho=X^d`,
`alpha=gamma=1`. The arithmetic restrictions hold: `R=d`, `gcd(d,R)=d>=4`,
`2R<=3d`, and `gcd(h,k)=1` as assumed.

In B2 coordinates their weight supports are exactly

```text
supp_wt(P)= {-D,1,2,3,4},    supp_wt(Q)= {-E,1,2,3,4}.
```
Indeed `B=r` has weight `-2`, while `x=Y` has weight `1`; the five displayed
summands have distinct weights and cannot cancel. Each polynomial therefore
has both strict signs and five distinct layers. In the fixed coordinates,
this is outside the reviewed one-sided support classes, the fixed `f(x)`
class, the constant-affine-in-`r` class, the named two- and three-layer
classes, and the literal reflection constructor. In particular, a diagonal
leading profile does not force entry into any of these fixed-coordinate
classes.

The leading and first-subleading Jacobian coefficient equations also hold
for this control. Since `D,E>=8`, the coefficients of `Y^(D-1)` in `P` and
`Y^(E-1)` in `Q` are zero: each power `B^(D/2)` or `B^(E/2)` has only even
`Y` exponents, and the added terms have degree at most four. The top Jacobian
row vanishes because, for `a=X^D`, `b=X^E`, `p=D`, `s=E`,

```text
s a' b - p a b' = E*D X^(D+E-1)-D*E X^(D+E-1)=0.
```
The next row vanishes because both subleading coefficients are zero. This
also agrees with the reviewed subleading relation at `rho=X^d`.

## Exact boundary of the control

This is a same-source-ring/intersection control for the *individual
coefficient arrays*, not a full bracket-one pair: no claim is made that
`{P,Q}=1`, that the remaining Jacobian rows vanish, or that this array is
realized by an admitted Keller source. It does show that the diagonal leading
profile, all-row chart membership, and the top two Jacobian equations do not
force the listed small support patterns. The control is not a counterexample
to any reviewed B2 exclusion, whose hypotheses include the full bracket-one
identity.

The crosswalk also excludes polynomial Poisson-shear images of some named
classes. The calculation above is in the fixed displayed B2 coordinates and
does not decide whether either control coordinate lies in one of those shear
orbits. No shear-orbit nonmembership is asserted. The remaining useful
predicate would have to use later same-array Jacobian rows, a proved source
restriction, or a separate orbit invariant; generic B2 membership is not
that predicate.

No queue, graph, PLAN, or proof status is changed. No JC2 conclusion follows.
