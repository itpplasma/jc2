# Independent audit of the horizontal infinity bound

9 September 2026.

**VERDICT: PASS.** No unsupported inference remains in the reviewed
horizontal-divisor formulas or degree bound. No genus exclusion or
polynomial inverse follows from this audit.

## Frozen scope

Reviewed file:
`/Users/ert/proj/meta-audit-evidence/family-liouville-infinity-max.md`.
Its SHA-256 was independently recomputed as
`54bca3c60a569753d169d547168419a01584dcfca552c8dd6ebdda93c858c711`.
Repository base:
`471923f5be4240a2b697aa7d7f3c00e65fc0fc79`.

The reviewed assertions are, for every horizontal boundary divisor `D`
of a resolution of the original plane polynomial `P`,

    k_D != -1,
    mu = sum_D f_D max(-k_D-1,0),
    sum_D f_D h_D = deg P = d,
    k_D >= -2h_D,
    mu <= 2d - sum_D f_D.

Here `f_D=[C(D):C(P)]`; it is not the residue degree of a component over
its nonproper target-image curve. The pole orders `h_D` refer to generic
affine linear source coordinates. The initial descent from relative
exactness to a polynomial companion is a declared project input, outside
this bounded audit. The divisor assertions were checked directly from
the actual Keller identity.

## Independent local check, including regular Q

Put `k=C(P)`, and let `q_D` be the corresponding closed point on the
smooth projective generic fiber. At the generic point of `D`, the map
`P|D` is separable and nonconstant. Consequently `dP` is a nonvanishing
tangential differential there. The identity
`dP wedge dQ = kappa dx wedge dy` gives

    ord_(q_D)(d_(C/k) Q) = k_D.

A pole of `Q` of order `m>0` gives `k_D=-m-1` in characteristic zero.
The following verifies the regular case without choosing a coefficient
field. If `Q` is regular at `q_D`, let `R(T)` be the minimal polynomial
of its residue over `k`. Its derivative evaluated at `Q` is a local
unit, by separability. Put `e=ord_(q_D) R(Q)>=1`. The function `R(Q)` is
nonzero because `Q` is transcendental over `k`. Hence

    R'(Q) dQ = d(R(Q)),
    ord_(q_D)(dQ) = e-1 >= 0.

This includes both constant and nonconstant restrictions `Q|D` and
nontrivial extensions `C(D)/C(P)`. Thus `k_D=-1` is impossible. Since
`Q` has no poles on the original affine generic fiber, its entire pole
divisor is exactly the one in the reviewed formula. Its degree, with all
closed-point degrees retained, is
`[C(x,y):C(P,Q)]=mu`.

## Independent source-center and degree check

The strict transform of the source line at infinity is vertical for
`P`. Every horizontal boundary component therefore lies over a fixed
point of that line. There are only finitely many such points. A generic
affine coordinate pair can have both homogeneous numerators nonzero at
all of them and can simultaneously satisfy `deg_y P=d`.

At the source center of a horizontal component write

    u_0=1/x,  v_0=y/x-gamma,
    ord_D u_0=h>=1,  ord_D v_0=s>=1.

Both `x` and `y` have pole order `h`. Locally on the resolved smooth
surface, write `u_0=u^h a`, `v_0=u^s b`, with `a,b` units. Expanding the
wedge shows

    ord_D(du_0 wedge dv_0) >= h+s-1,
    k_D >= -3h+h+s-1 = -2h+s-1 >= -2h.

The vanishing `du wedge du=0` accounts for the required gain of one
order. For a pole of `Q`, this gives `m<=2h-s<=2h-1`. A regular `Q`
contributes zero and also satisfies the bound `0<=2h-1`.

The equation `P(x,y)-t` is monic in `y` after scalar normalization and
has degree `d`. Its generic-fiber coordinate ring is a domain and is
finite free of rank `d` over `k[x]`. Thus the function `x` has degree
`d`. All its poles are the `q_D`, with orders `h_D`; this proves
`sum f_D h_D=d`. Summing the preceding local inequalities proves the
claimed bound, including the optional refinement
`mu<=sum f_D max(2h_D-s_D,0)`.

Horizontal closed points are in bijection with the generic punctures;
vertical components meet no generic fiber. Further point blowups of
the resolved surface add only vertical components. These facts justify
both the quantifiers and resolution invariance used in the packet.

## Dependencies and comparison

Once a polynomial Keller companion is given, the argument needs no
assumption that every closed fiber of `P` is irreducible. That hypothesis
belongs only to the packet's chosen route for supplying its companion.
The same inequalities therefore hold for every actual plane Keller pair,
with its nonzero constant Jacobian absorbed into the volume identity.

The checked existing files `docs/generic-fiber-mordell-weil.md`,
`docs/same-normalization-infinity-balance.md`, and
`docs/coupled-shear-rank.md` retain exact Hurwitz, canonical, and Euler
identities. They do not state a stronger bound in terms of `deg P`;
their terms at regular-Q punctures are not bounded above by those
identities alone. No stronger polynomial-degree bound was obtained
from those inputs in this audit.

Historical novelty should not be claimed. Makar-Limanov's
[*On the Newton polytope of a Jacobian pair*, arXiv:2106.06869v1,
page 10](https://arxiv.org/pdf/2106.06869)
states a stronger geometric-degree estimate under its reduced trapezoid
normalization, and identifies an earlier degree estimate of Zhang.
That separate theorem was not audited or imported as a premise here.

**FIRST BAD BRIDGE:** none in the reviewed scope.
**REPLACEMENT ARGUMENT:** none required; the minimal-polynomial argument
above independently verifies the delicate regular-Q case.
**NON-CLAIMS:** no independent audit of the declared primitive-descent
input, no historical priority, no uniform bound independent of polynomial
degree, no genus exclusion, and no unrestricted inverse. Only this audit
file was written; no repository edit or promotion occurred.
