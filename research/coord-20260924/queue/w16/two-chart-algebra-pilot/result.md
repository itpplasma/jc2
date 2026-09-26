# W16 two-chart intersection and conductor pilot

24 September 2026. Scoped theorem plus mechanism no-go. No graph, plan, ledger,
commit, or push changes. The selected chart is the reviewed `q=1, e=2,
n=3, beta(w)=w` chart; this is a permitted instance of the retained-chart
adapter and the exact chart of the reviewed one-prime control. No Keller pair
with these data is asserted to exist.

## Scope assembly and marked chart

Use the original source plane `X=Spec S`, with `S=C[s,t]`, and the partial
normalization `V=X union M`. In the selected chart the Kummer coordinate ring
is `T=C[c,u]` and

    s=u^(-1),       t=u^3*c-u^2,       c=s^3*t+s.

Here `q=1`, so `Frac(S)=Frac(T)=C(s,t)=C(c,u)`; the requested intersection is
in one function field. The overlap is `D(s)=D(u)`. The source-open `X` retains
the line `s=0`, on which `u=1/s` has a pole. The chart `T` contains `u=0`,
which maps to the missing line `M`; these are distinct marked divisors.

The general same-field theorem below covers every `q=1` chart in the
adapter's scope, with arbitrary `e>=1` and `beta`. For `q>1`, the reviewed
adapter places the source image in the Kummer-cover field and only
`u^q=1/x` is guaranteed to lie in the source field. I do not identify those
fields or transfer this same-field calculation to `q>1`.

The source adapter is scoped to an actual Keller pair
`R=C[P,Q] subset S=C[x_0,y_0]`, its actual finite normalization `Y`, and a
missing prime `M` for which `V=X union M` is connected, affine, normal, with
`M_red=A1`; it does not require `V` smooth. In this scope it gives original
source coordinates, a whole-chart morphism `lambda`, polynomial
`A=P o lambda`, `B=Q o lambda`, and in ordered coordinates `(u,c)` the exact
`J_(u,c)(A,B)=-q*kappa*u^(e-1)`. For the selected chart this is
`J_(u,c)=-kappa*u`, equivalently `J_(c,u)=kappa*u`. If a chart theorem then
makes `u` integral over the literal `C[A,B]`, normality of the original
source ring applied to `u^q=1/x` gives the retained-reciprocal contradiction.
The adapter supplies chart admission and the exact Jacobian; it does not
supply this integrality theorem. Mixed nonconstant-leading composite-GCD
faces and the remaining constant-leading nondividing composite-GCD pairs
are still uncovered, so universal degree coverage and the full
`W16_SCOPE_ASSEMBLY` consumer remain open.

For clarity, the actual-source adapter's q=1 polynomial/Jacobian transfer is
direct. `P,Q in R` are regular on `Y`, hence on `V`; composing with the actual
whole-chart morphism `lambda:A^2_(c,u)->V` gives `A,B in T`. On the dense
source overlap, `s=u^(-1)` and `t=u^n(c-beta(1/u))`, so

    Jac_(c,u)(s,t)=u^(n-2)=u^(e-1).

The actual Keller identity `Jac_(s,t)(P,Q)=kappa` therefore gives the full
polynomial identity `Jac_(c,u)(A,B)=kappa*u^(e-1)`, not just its boundary
jet. The reviewed singular-source result is the geometric adapter that
supplies `lambda`, `n=q+e`, and polynomiality for possibly singular `V`; this
calculation shows exactly how its stronger actual-source Jacobian hypothesis
passes to the selected chart. In the general q=1 algebra below, `n=e+1`.

## General same-field intersection for q=1

Take any admitted `q=1` chart with `n=1+e>=2` and arbitrary
`beta(s) in s*C[s]`. In the common field `K=C(s,t)=C(c,u)` the chart map is

    u=s^(-1),       c=s^n*t+beta(s),
    T=C[u,c],       S=C[s,t].

For `G(u,c)=sum_j p_j(u)c^j`, its source expression has coefficient of
`t^ell`

    a_ell(s)=s^(n*ell) * sum_(j>=ell) binom(j,ell)
                           p_j(1/s)*beta(s)^(j-ell).

Therefore the exact intersection is

    S intersect T = {G in C[u,c] : a_ell(s) in C[s] for every ell}.  (1)

Equivalently, `a_ell=s^(n*ell)*G_c^[ell](1/s,beta(s))`, with Hasse
derivatives. The condition is all-degree and coefficientwise: it checks the
whole source-open ring, not only the retained boundary or a finite jet.
For nonzero `G` in the intersection, `deg_c(G)=deg_t(G)=d` and the leading
source coefficient `a_d(s)=s^(n*d)*p_d(1/s)` has `s`-degree at most `n*d`.
Since `q=1`, the source-open and chart overlap is `D(s)=D(u)` and their
union is the partial open `V=X union M`; thus (1) is also `O(V)`.

The two natural conductors vanish for every such `n,beta`:

    {f in I : f*S subset I}=0,       {f in I : f*T subset I}=0,
    I=S intersect T.                                             (2)

For nonzero `f`, let `d` be its `t`-degree and `a_d(s)` its leading
coefficient. A chart expression with top term `p_d(u)c^d` gives
`a_d=s^(n*d)*p_d(1/s)`. Hence `deg_s(a_d)<=n*d`, while `ord_s(a_d)` is
finite and nonnegative. For sufficiently large `k`, `s^k*f` has leading
coefficient degree greater than `n*d`, so it cannot lie in `T`; and `u^k*f`
has leading coefficient of negative `s`-order, so it cannot lie in `S`.
Thus no nonzero element of `I` multiplies either chart ring into `I`.

## Explicit intersection in the reviewed control chart

For the whole linear-beta subfamily `beta(s)=s`, with any `n>=2`, (1) has the
closed form

    S intersect T = C[t, s*t, s^2*t, ..., s^(n-1)*t, c].       (3)

Each displayed generator is in both rings. For the reverse inclusion, if
`F` has `t`-degree `d`, its leading coefficient has degree at most `n*d` by
(1). For each `0<=r<=n*d`, write `r=n*k+delta`, with `0<=delta<n`; when
`k=d`, necessarily `r=n*d` and `delta=0`. If `k<d`, the element

    c^k * (s^delta*t) * t^(d-k-1)

has `t`-degree `d` and leading coefficient `s^r`; for `k=d`, use `c^d`.
Subtract a linear combination to remove the leading coefficient, then
induct on `d`. At `d=0`, the intersection is `C[s] intersect C[s^(-1)]=C`.
This proves (3) in every degree.

The reviewed control is the specialization `n=3`. In the common field put
`h=s*t`, `j=s^2*t`, and `g=s^3*t+s=c`. Then (3) reads

    I=S intersect T=C[t,h,j,g].

In chart variables its generators are
`t=u^3*c-u^2`, `h=u^2*c-u`, `j=u*c-1`, `g=c`. This is the coordinate ring
of the reviewed partial surface; its relations include
`h^2=t*j`, `t*g=h*(j+1)`, and `h*g=j*(j+1)`. The description preserves both
marked opens and is the full polynomial intersection.

In particular, (2) applies to the control specialization. Any conductor
formed solely from its source/chart pair is also the one for an actual source
with the same `q=1,n,beta` data.

## Exact source-output class and full Jacobian

For source polynomials `P,Q in S`, their chart pullbacks are in `T` exactly
when `P,Q in I=S intersect T`. The chart transition has

    Jac_(c,u)(s,t)=u^(n-2),
    Jac_(c,u)(P o theta,Q o theta)
        =u^(n-2) * Jac_(s,t)(P,Q) o theta.                 (4)

The substitution `S -> C[c,u,u^(-1)]` is injective. Since `theta` is
dominant, the full identity
`Jac_(c,u)(A,B)=kappa*u^(n-2)` is equivalent to
`Jac_(s,t)(P,Q)=kappa`. Thus at the algebraic chart level the exact
monomial-Jacobian members are precisely the source Keller pairs whose two
outputs lie in `I`, subject to the separate actual-normalizer admission.
The explicit intersection computes that source polynomiality condition; it
does not establish that this restricted Keller-pair class is empty. If a
member existed, it could not be an automorphism: automorphy would put
`s` in `C[P,Q] subset I`, but `s=1/u` is not in `T`.

## Retained-pole and arbitrary-jet control

The reviewed polynomial control uses this exact source and chart. For `m>=1`
set

    k=s^2*t+1=c*u,  v(k)=k^2*(k-1),  p(k)=k*(3*k-2),  a=-4/27,
    S_m(k)=(3*k+1)/4 * sum_(i=0)^(m-1) (v(k)/a)^i,
    q_m(k)=(k-1)*S_m(k),
    P_m=g*(3*k-2)=s*p(k),  Q_m=t*S_m(k).

Both outputs belong to the exact intersection (3):
`P_m=g*(3*j+1)` and `Q_m=t*S_m(j+1)`. Their Kummer-chart outputs are

    A_m=c*(3*c*u-2),       B_m=u^2*q_m(c*u).

The full source and chart Jacobians, in the stated orders, are

    J_(s,t)(P_m,Q_m)=1-(m+1)*(v(k)/a)^m,
    J_(c,u)(A_m,B_m)=u*[1-(m+1)*(v(c*u)/a)^m].             (5)

For every `m`, the source determinant in (5) is nonconstant, so this is a
non-Keller control. Nevertheless `J_(c,u)/u = 1 mod u^(2m)` coefficientwise
in `C[c]`; every fixed finite jet order is matched by choosing `m` large.
The reviewed proof also establishes that all target polynomial moments vanish
for this same family, that its boundary map is `(-2c,0)`, and that `u` is
not integral over the literal `C[A_m,B_m]`. The nonintegrality follows
source-faithfully: `C[A_m,B_m]` lies in the normal source ring `C[s,t]`,
while `u=1/s` is in its fraction field but not in that ring.

This is a direct control against deriving target integrality from the exact
intersection, its pair-only conductors, normality of the partial surface,
all target moments, or any fixed number of boundary jets. It is not a
counterexample to the exact W16 hypothesis because its full Jacobian is not
constant. For an actual Keller source the missing stronger adapter is exactly
the globally proved monomial Jacobian above, not boundary agreement alone.

Separately, the reviewed rational retained-pole model has full source
Jacobian one and a chart expression regular near `u=0`, but its second output
has a double pole on the retained source curve `3k-2=0`; hence it is not in
`S` and not in (3). It cannot be combined with the polynomial arbitrary-jet
family. It confirms why source-open membership must be checked on all of `X`,
not inferred from the `u=0` chart.

There is also an exact no-go for the ordinary target-relative ring conductor.
For any dominant pair with `R=C[A,B] subset I` and
`[Frac(I):Frac(R)]>1`, its conductor

    (R:I)={r in R : r*I subset R}

is zero: if `r` were nonzero, then every `i in I` would equal `(r*i)/r` in
`Frac(R)`, forcing `Frac(I)=Frac(R)`. For the control family this is not just
a conditional warning. Put `k=c*u` and write

    A=c*(3*k-2),  B=u^2*q_m(k),
    H_m(k)=k^2*(3*k-2)^2*q_m(k).

On the dense open `A*(3*k-2)!=0`, the inverse rational formulas are
`c=A/(3*k-2)` and `u=k*(3*k-2)/A`, so `C(c,u)=C(A,k)`, while
`B=H_m(k)/A^2`. Since `deg(q_m)=3*m-1`, `deg(H_m)=3*m+3`; therefore the
generic field degree is `[C(c,u):C(A,B)]=3*m+3` and `(R:I)=0` for every
`m>=1`. Thus the standard target-relative conductor vanishes on the same
nonintegral arbitrary-jet control. This rules out conductor saturation that
uses only the ordinary conductor of `R` in the common chart/source ring. It
does not rule out a coefficient/key-form invariant using the exact constant
source Jacobian; no such invariant is proved here.

In fact the ordinary target conductor also vanishes conditionally on every
hypothetical *actual* Keller chart in this q=1 class. The full source
Jacobian makes the source map etale and its function-field degree `mu`
finite. If `mu=1`, the birational etale morphism `A2_source -> A2_target`
is quasi-finite, so Zariski's Main Theorem makes it an open immersion. Its
image cannot be a proper open subset isomorphic to `A2`: a divisorial
complement gives a nonconstant unit, while a codimension-two complement has
the full polynomial ring of global functions by Hartogs and is incompatible
with the open subset being a proper affine scheme. Thus `mu=1` would force
an automorphism. But an automorphism gives `R=S`, whereas this chart has
`R subset I subset S` and `s=1/u notin T`, so `I!=S`. Therefore every
hypothetical actual Keller chart in this q=1 class has `mu>1` and
`(R:I)=0`. This is conditional on an admitted actual chart; it asserts no
such nonautomorphic Keller source exists. An independent Luna audit checked
this conductor claim and the control degree calculation; see
`review-target-relative/result.md` and its freeze.

An independent `gpt-6-luna` max audit rederived the concrete `n=3` ring,
pair-only conductors, control membership, both determinants, and
nonintegrality; it found no error. Its scope is the concrete control, not the
general arbitrary-`beta` formula above. The separate exact SymPy calibration
matches the generated-span dimensions through source total degree 8 and checks
the displayed identities for `m=1,...,4`; it is calibration only. See
`review-control/audit.md`, `review-control/calibrate.py`, and
`review-control/calibrate.log`.

## Consumer, first gap, and stopping point

The exact intersection gives `C[A,B] subset I`; it supplies no monic equation
for `u` over `C[A,B]`, no polynomial expression for the source coordinates in
`A,B`, and no degree invariant with a proved strict decrease. The first
unsupported bridge is the target-dependent implication

    actual V and exact J_(c,u)=kappa*u,  A,B in I
       ==> u integral over the literal C[A,B]

(or a separately proved lawful descent/exclusion). The control rules out
replacing the exact Jacobian premise by the reviewed jets/moments and the
source/chart algebra alone. A nonstandard target-relative key-form
saturation lemma remains possible, but it must use data beyond the ordinary
conductor, which vanishes on the control and on every hypothetical actual
chart in this q=1 class. The independent concrete control audit did not check
the `R`-relative conductor; the separate Luna check recorded above does.
This package has not proved a key-form implication.

No primitive analytic compactification was constructed. No graph contraction
was assumed, and no analytic negative-definite contraction was treated as
algebraic. Mondal Theorem 4.1 was not invoked. No chart class was excluded,
no degree coverage was promoted, and the four polynomial inverse compositions
in `docs/target.md` remain unconstructed here.

## Next falsifiable test

For the exact same-field chart `s=u^(-1)`, `t=u^3*c-u^2`, prove or refute a
stated target-relative key-form/conductor lemma using the full identity
`J_(c,u)=kappa*u`, the actual-open normalization, and the literal ring
`C[A,B]`. The lemma must output a monic equation for `u`, a legal polynomial
descent with an explicitly decreasing invariant, or exclusion of a named
whole degree class. First replay its proposed hypotheses on (5); any version
using only intersection/conductor data, moments, or finite jets already fails
that control test.
