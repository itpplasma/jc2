# A whole-plane polynomial primitive with collisions on every affine line

22 September 2026. Astra Max, `sheared_secants_max`.
Status: **AUTHOR-PROOF**; independent review is required before promotion.
Source revision: `abd26e9aa9fcd5307e6dcbdd0e12f73a166cf45c`.

## Claim and scope

On the original polynomial plane put

    k=1+s^2 t,    p(k)=k(3k-2),
    P=s p(k),    v=k^2(k-1),    W=t(3k+1)/27,
    X=s+t^2,     Y=t+X^2.

The last two functions are polynomial coordinates, with inverse
`t=Y-X^2`, `s=X-t^2`, and Jacobian one. Let

    Z={P^2 W=v(v+4/27)},    phi:A2_(X,Y) -> Z.

**Theorem.** Every complex affine line in these original coordinates
contains two distinct points with the same full output `(P,v,W)`.
Nevertheless `phi` is etale and symplectic, and the regular target
one-form `beta=-dv/P` satisfies

    phi^*beta=-Y dX-dH,
    H=st-2t^3/3-X^3/3 in C[X,Y].                       (1)

Thus a whole-plane polynomial primitive does not by itself obstruct a
collision on every affine line. The target here is the displayed smooth
affine surface, **not** a polynomial plane target. This does not construct
a plane Keller pair or resolve unrestricted JC2. In particular, it does
not remove the missing actual pair of polynomial target coordinates.

The reviewed cubic cover is from
[`rational-deformation/proof.md`](../rational-deformation/proof.md), with
its [scoped review](../rational-deformation/review-luna/review.md).
The closest older [secant control](../backward-collision-inverse-max/polynomial-coboundary.md)
has no whole-plane polynomial primitive, as its
[review](../backward-collision-inverse-max/review-astra/polynomial-coboundary-review.md)
proves. The new information is that (1) and the all-line obstruction hold
on one and the same source and collision relation. The earlier rational
secant parametrization is not used in this proof.

## 1. The source primitive and the complete cubic sheets

Direct polynomial identities give

    P^2 W=v(v+4/27),
    {P,v}=P^2,    {P,W}=2v+4/27,    {v,W}=2PW,
    dv=P(2t ds+s dt).                                  (2)

Here `{F,G}=F_s G_t-F_t G_s`. The surface is smooth, and at every source
point either `{P,v}` or `{P,W}` is nonzero. In particular `phi` is locally
injective in the complex analytic topology. On the target, `beta` is
regular even at `P=0`, since there

    beta=-(2W dP+P dW)/(2v+4/27).

Its derivative is `dP wedge dv/P^2`, whose pullback is `ds wedge dt`.
Equation (1) follows by differentiating its displayed polynomial `H`.

For fixed generic output, its three source sheets are indexed by the roots
`h` of `h^3-h^2=v`, with

    s_h=P/[h(3h-2)],    t_h=(h-1)/s_h^2.               (3)

All three output coordinates agree: the third follows either directly
from `W=t_h(3h+1)/27`, or from the surface equation when `P!=0`.
These are all source points because every source point has such a `k`,
and (3) then recovers both its coordinates.

For completeness, if `P!=0`, the values `v=0,-4/27` leave respectively
only `h=1,-1/3` in the affine source. The other roots have `p(h)=0`.
The fibres over `P=0` are exactly:

| Target value | Source points |
| --- | --- |
| `v=0, W!=0` | `(0,27W/4)` and `(a,27W)` for the two roots `a^2=-1/(27W)` |
| `v=0, W=0` | `(0,0)` |
| `v=-4/27, W!=0` | `(a,9W)` for the two roots `a^2=-1/(27W)` |
| `v=-4/27, W=0` | none |

This is obtained directly from `P=s k(3k-2)` and the defining source
formulas. It includes the same-`k` pairs and the cross-`k` pairs over
`v=0`; no boundary fibre is discarded.

## 2. A rational residual product on each line

Write any affine line in one of the two forms

    L_(b,c): Y=bX+c,
        X=z, t=-z^2+bz+c, s=z-t^2;                    (4)

    V_c: X=c,
        t=z, s=c-z^2.                                (5)

Thus `deg_z k=10` in (4), and `deg_z k=5` in (5), for every choice of
the complex constants. Denote the defining polynomial of the line by
`F=Y-bX-c` or `F=X-c`, respectively.

After removing the known root `k` from the cubic, the other roots satisfy

    h^2+(k-1)h+k(k-1)=0.                              (6)

Evaluate (3) and `F` on these two roots and form their product

    G(z)=F(s_(h1),t_(h1)) F(s_(h2),t_(h2)) in C(z).  (7)

It is rational because it is symmetric in the two roots. Generically the
roots give distinct finite source points different from the point (4) or
(5). If `G` vanishes identically, one of them lies on the same line at a
generic parameter, which is already a distinct collision. Hence suppose
that the line has **no** distinct collision; then `G` is nonzero.

Under this supposition, **`G` has no finite zero**. To prove this at an
arbitrary finite parameter, take local Puiseux branches of the two roots.
Their source coordinates in (3) are meromorphic. If a branch has a finite
source limit, the full polynomial outputs at that limit agree with the
original point. The limit cannot be the original point: local injectivity
from (2) would then identify the two nearby sheets, contrary to their
generic distinctness. The no-collision supposition therefore makes the
limiting value of `F` nonzero.

If a source branch escapes, `h=1+s_h^2 t_h` stays bounded. Consequently
either `s_h -> infinity, t_h -> 0`, or
`t_h -> infinity, s_h -> 0`. In the first case `X_h~s_h`, `Y_h~s_h^2`;
in the second `X_h~t_h^2`, `Y_h~t_h^4`. For either line equation, `F`
has a pole. Thus each residual factor has either order zero or negative
order at every finite parameter, proving the assertion, also at all
exceptional fibres.

## 3. Forced poles over `k=2/3`

Let `z0` be any root of `k-2/3`, with multiplicity `e`, and set
`q=k-2/3`. The original `s0,t0` are both nonzero. The two residual roots
have expansions

    h_f=2/3-q+O(q^2),    h_e=-1/3+O(q^2).

Formula (3) gives

    (s_(h_f),t_(h_f)) -> (-s0,t0),
    s_(h_e)~2s0 q,    t_(h_e)~-1/(3s0^2 q^2).       (8)

The finite point in (8) is distinct from the original. If it is on the
line, there is the desired collision. Under the standing no-collision
supposition its `F` value is nonzero. The escaping factor has a pole of
order `8e` for (4), and `4e` for (5). Therefore the total finite pole order
of `G` is at least

    8*10=80 for L_(b,c),    4*5=20 for V_c.           (9)

This uses roots with their multiplicities, so multiple intersections with
the boundary fibre require no genericity assumption. In the nonvertical
case the finite factor is explicitly `2s0(b-2t0^2)`; in the vertical case
it is `-2s0`.

## 4. Infinity cannot absorb these poles

Let `xi` be either nontrivial cube root of unity. The roots of (6) at
infinity can be labelled so that

    h_xi=xi k+(1-xi)/3+O(k^(-1)),
    p(h_xi)=xi^2 p(k)+O(1).

Consequently, with `A_xi=2(xi^2-xi)/3` and
`B_xi=4(xi-1)/3`, (3) gives

    s_xi=xi s+O(s/k^2),
    t_xi=xi^2 t+A_xi/s^2+O(1/(s^2 k)),
    X_xi=xi X+B_xi t/s^2+O(s/k^2)+O(s^(-4)).        (10)

All these are ordinary Laurent expansions at infinity; both source
coordinates tend to infinity in (4) and (5).

For (4), `s~-z^4`, `t~-z^2`, so (10) yields

    F_xi=b(xi^2-xi)z+c(xi^2-1)
         -2xi B_xi z^(-5)+O(z^(-6)).                (11)

Multiplication for `xi=omega,omega^2` gives the following exact leading
terms:

| Line | Leading term of `G(z)` | `ord_infinity G` |
| --- | --- | --- |
| `Y=bX+c`, `b!=0` | `3b^2 z^2` | `-2` |
| `Y=c`, `c!=0` | `3c^2` | `0` |
| `Y=0` | `(64/3)z^(-10)` | `10` |

For (5), `s~-z^2`, `t=z`, so

    F_xi=(xi-1)c+B_xi z^(-3)+O(z^(-4)).              (12)

This gives:

| Line | Leading term of `G(z)` | `ord_infinity G` |
| --- | --- | --- |
| `X=c`, `c!=0` | `3c^2` | `0` |
| `X=0` | `(16/3)z^(-6)` | `6` |

A nonzero rational function has divisor of degree zero. Since the
no-collision supposition allows no finite zeros, (9) would require
`ord_infinity G>=80` or `>=20`, respectively. Every entry in the two
tables contradicts that requirement. This proves the theorem for every
direction and intercept. QED.

## Exact verification and the excluded inference

Run `sage -python check_exact.py` in this directory. The checker derives
the residual product directly in the quadratic algebra (6), without the
earlier secant parametrization, and checks the full three output values.
Its normalized denominators in the ambient source field are

    G_nonvertical:
        t^2 (3s^2 t+4)^2 (3s^2 t+1)^8,
    G_vertical:
        t (3s^2 t+4) (3s^2 t+1)^4.

It verifies the boundary numerator residues and all five infinity cases
by exact polynomial substitution with symbolic line parameters. An
additional oracle substitutes an explicit distinct `X=0` collision into
the original full outputs. Wrong-sign `W` and the injective line `s=0`
in the unsheared coordinates are negative controls. No finite sampling
is used to infer the all-line statement; its proof is the divisor count.
These author checks are not an independent mathematical review.

On the actual collision relation, (1) makes the difference of
`lambda=-Y dX` equal to `d(H_1-H_2)`, because the two pullbacks of the
regular target form `beta` agree. Thus the whole-source polynomial
coboundary condition and the all-line collisions genuinely coexist.
Only the implication from those properties to an injective line is
refuted. A proof using further information from an actual joint
polynomial plane pair remains outside this control's scope.
