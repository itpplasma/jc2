# The exact horizontal infinity budget of a compatible Liouville primitive

9 September 2026. Author proof with independent audit in the accompanying
`family-liouville-infinity-audit-20260909.md`. Original input:
`jc2@471923f5be4240a2b697aa7d7f3c00e65fc0fc79`. The scope clarification
and iteration consequence below were added after focused hypothesis checks.

## Scope and result

Let `P,Q∈C[x,y]` be an actual polynomial Keller pair, with
`dP∧dQ=c dx∧dy` for `c∈C*`. Rescale Q by c to use the normalized
identity `dP∧dQ=dx∧dy` below. This leaves the target ring, field degree,
and all pole orders unchanged. Its generic P-fiber is geometrically
irreducible by the project's noncompositeness lemma, also used in
`docs/coupled-shear-rank.md`. No irreducibility of special fibers is needed.
Write `μ=[C(x,y):C(P,Q)]` and `d=deg P`.

The original presentation supplied Q from relative exactness and
all-fibers irreducibility via `docs/exact-plane-curve-obstruction.md`.
That construction is unnecessary when Q is already given. This dependency
removal is explicitly recorded in
`research/family-liouville-infinity-audit-20260909.md`, Dependencies and
comparison, and was checked again for the iteration application.

Resolve `P` on a smooth projective surface obtained by point blowups of
the ORIGINAL projective plane at infinity. For EVERY boundary divisor `D`
horizontal for `P`, retain

    f_D=[C(D):C(P)],             k_D=ord_D(dx∧dy).

Then the following necessary conditions and exact formula hold:

    k_D != -1 for every such D,                                  (1)
    μ = sum_D f_D max(-k_D-1,0).                                 (2)

After a generic affine linear change of source coordinates, put
`h_D=-ord_D x=-ord_D y`. All `h_D>=1`, and

    sum_D f_D h_D=d,                                             (3)
    k_D>=-2h_D.                                                  (4)

Consequently, if `r_infty=sum_D f_D` is the number of geometric punctures
of the generic original-source `P`-fiber, then

    μ <= 2d-r_infty.                                             (5)

The generic companion pole divisor in (2) is determined by `P` and the
original plane volume form. It is not a bound inferred from an arbitrary
single exact embedded curve or from a finite target completion. No such
completion is assumed finite. Formula (1) gives an immediate obstruction
for any actual polynomial `P` whose resolution contains a horizontal
component of volume-form order `-1`.

This does not exclude all generic genera at least two. The bound has no
contradiction with that case, and no unrestricted inverse is obtained.

## 1. Every generic puncture, with its residue degree

Let `π:Z→P²` be the stated resolution and `p:Z→P¹` the resolved map.
Its generic fiber is the smooth projective completion `Cbar_eta` of the
original affine generic fiber. A boundary divisor horizontal for `p`
meets `Cbar_eta` in a closed point `q_D` with

    [κ(q_D):k]=f_D.

These are all its deleted points. The boundary components vertical for
`p` do not meet the generic fiber; their absence in (2) is exactly this
fact, not a deletion of a component meeting that fiber. Characteristic
zero makes each finite extension `κ(q_D)/k` separable, so `q_D` splits
into `f_D` geometric points after algebraic closure.

Further point blowups add only divisors vertical for `p`: a closed point
maps to a closed base point. Thus the horizontal valuations and their
generic `k_D`, `f_D` do not change under further resolution. This avoids
using a self-intersection invariant that arbitrary blowups would destroy.

## 2. Exact pole order from the full family identity

At the generic point of a horizontal `D`, use a local normal parameter
`u`. Since `P|D` is nonconstant and separable, `t=P` is a tangential
coordinate after an etale coefficient-field extension. Equivalently,
one can work in the completed DVR with coefficient field `C(D)`
containing `C(t)`. Write

    Q=sum_j q_j(t) u^j.

The coefficients may be algebraic functions of `t`; the derivation
`d/dt` extends to that separable coefficient field. Since coefficient
differentials are multiples of `dt`,

    dP∧dQ=sum_j j q_j(t) u^(j-1) dt∧du.                         (6)

If `Q` has pole order `n>0` along `D`, its first term has `j=-n`,
whose coefficient is nonzero in characteristic zero. The Keller identity
therefore gives

    k_D=-n-1.                                                   (7)

If `Q` is regular along `D`, its constant normal term makes no contribution
to (6). The first contributing exponent is some `j>=1`, so `k_D=j-1>=0`.
Such an exponent exists: otherwise (6) would vanish identically, contrary
to `dP∧dQ=dx∧dy`. In particular a value `k_D=-1` is impossible.

There are no poles of `Q` on the original affine generic fiber. Hence its
full pole divisor on `Cbar_eta` is

    (Q)_infty=sum_D max(-k_D-1,0) q_D.                           (8)

The degree of the nonconstant function `Q:Cbar_eta→P¹_k` is both the
degree of (8) and `[k(Cbar_eta):k(Q)]=μ`, proving (2). This uses every
closed-point degree `f_D`.

One can also phrase (1) directly as a differential obstruction: the
relative form obtained from `dx∧dy=dP∧alpha` would have a nonzero simple
pole at `q_D`, whereas the differential of a rational function cannot
have a simple pole. Higher-pole orders alone do not exclude a residue
term or a nonzero global period; (1) is only the stated necessary test.

## 3. The original plane gives the bound on k_D

The strict transform of the original line at infinity is vertical over
`P=∞`, since a nonconstant polynomial has a pole at its generic point.
Thus every horizontal boundary divisor is exceptional over a POINT of
that line. There are finitely many such points. Choose affine linear
coordinates so that neither homogeneous numerator `X` nor `Y` vanishes
at any of these points, and so that `deg_y P=deg P=d`.

This coordinate choice preserves the relative exactness condition: an
invertible affine linear change sends `y dx` to a nonzero constant
multiple of `y dx` plus the differential of a polynomial of degree at
most two. The field degree `μ` and total degree `d` also remain unchanged.

At the center of `D`, use original-plane coordinates

    u_0=1/x,        v_0=y/x,        v_0(center)=gamma.

Then

    ord_D u_0=h_D>=1,
    ord_D(v_0-gamma)=s_D>=1,
    -ord_D x=-ord_D y=h_D.

In local coordinates on `Z`, write `u_0=u^h a` and
`v_0-gamma=u^s b`, with `a,b` units at the generic point of `D`.
The `du∧du` term vanishes, so direct differentiation gives

    ord_D(du_0∧dv_0)>=h+s-1.

Since

    dx∧dy=-u_0^(-3) du_0∧dv_0,

we obtain the slightly stronger local estimate

    k_D>=s_D-2h_D-1>=-2h_D.                                    (9)

For example, if `s_D>=2h_D`, (9) and (1) force `Q` to be regular along
that component. No assumption about which boundary components map to
finite or infinite target values was used.

The function `x` on the generic affine curve is integral-fiber finite of
degree `deg_y P=d`: in the chosen coordinates the coefficient of `y^d`
in `P-t` is a nonzero constant. Equivalently its function-field degree
is `d`. Its only poles on `Cbar_eta` are the `q_D` and their orders are
`h_D`. Taking the degree of its pole divisor proves (3).

For a component where `Q` has a pole, (7) and (9) yield

    n_D<=2h_D-s_D<=2h_D-1.

A component where `Q` is regular contributes zero, also at most
`2h_D-1`. Multiplying by all `f_D` and summing proves (5). Retaining the
chosen-center orders gives the optional sharper bound

    μ<=sum_D f_D max(2h_D-s_D,0).

## Exact endpoint

Finite `P-c` denominator removal was already complete in the input.
The calculation here controls the remaining generic horizontal pole
orders and supplies the exact obstruction `k_D=-1`. It does not remove
the other possible horizontal orders or force their weighted sum in (2)
to be one. In particular, (5) alone has no implication that the generic
fiber has genus zero.

A proposed next step asserting that the horizontal bound by itself makes
the full relative Brieskorn module finite would still lack a proof. That
module is a quotient by relative exact differentials; the pole orders of
the specific function `Q` are not pole bounds for all its cohomology
classes or for all iterated Gauss-Manin derivatives. The precise local
pole spaces already retained in `docs/keller-gauss-manin-poles.md` remain
unexcluded. No finite-jet, bijective-connection, or standalone-curve
argument is used to replace that missing implication.

All displayed calculations are derived here. Standard inputs are smooth
resolution of a plane rational map, the degree of a function's pole
divisor, and separable local coordinates on a horizontal divisor. The
only project theorem used to pass from the relative Liouville class to
`Q` is the already proved polynomial descent named at the start. No
external source theorem, code, or proof prose was imported; no historical
novelty claim is made. This is a two-dimensional differential calculation,
not a claimed exclusion of the project's three-variable control.


## Degree growth under Keller iteration

Let F be a polynomial plane Keller self-map, let μ be its function-field
degree, and put D_n=deg(F^n), the maximum of the two component degrees.
The field tower gives deg_field(F^n)=μ^n: the pullback field embedding
identifies each successive extension with the original extension.
Choose an invertible target-linear coordinate change after F^n, and let
P_n be its first component. It is again a Keller coordinate and has
geometrically irreducible generic fiber. Its degree is at most D_n.
Applying (5) to this actual Keller pair gives

    μ^n <= 2 deg(P_n)-r_(infty,n) <= 2D_n.

These coordinate changes are linear; no degree-increasing Kaliman
reduction is used. Submultiplicativity D_(n+m)<=D_n D_m implies existence
of λ_1(F)=lim D_n^(1/n) by the subadditive limit theorem for log D_n.
Taking n-th roots therefore yields

    μ <= λ_1(F).

In particular, if μ>1 then μ<λ_1(F)^2. This degree-growth consequence
does not exclude a noninvertible Keller map. Any further eigenvaluation
argument must verify its own hypotheses and supply the missing exclusion.

The initial fast screen identified the stronger special-fiber hypothesis
in the old preamble. A focused check of the complete proof and its existing
independent audit removed that unused dependency. The iteration argument
uses only the actual Keller pair, generic fiber, and original-plane pole
calculation; it does not use the reduced-fiber condition ν_P=0.
