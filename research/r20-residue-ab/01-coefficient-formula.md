# Explicit Lagrange-inversion formula for [tau^(B-A)]X

17 September 2026. Status: **AUTHOR-PROOF** for `r` general (the `eta_1`
formula) and fully closed-form for `r=2, M=1` (the target coefficient
itself). First unsupported step: none for the stated scope; the recursion
for `M>=2` or `r>=3` targets is stated but not carried out to a single closed
polynomial (see Section 3). Verified against two independent oracles in
`check_residue_ab.py` (sequential symbolic solve; numeric Newton
root-finding on the untransformed equation).

Continues `00-branch-expansion.md`: `t=tau^r`, `z=alpha+tau*eta(tau)`,
`X(tau)=Z(tau)=alpha+tau*eta(tau)`, `eta(0)=w`, `w^r=-p_1(alpha)/C'(alpha)^r`,
`G(tau,eta)=0` as in eq (**) there.

## 1. First-order Lagrange-Burmann step (general r)

Write `c1=C'(alpha), c2=C''(alpha)/2` (so `C(alpha+zeta)=c1*zeta+c2*zeta^2+...`)
and `q0=p_1(alpha), q1=p_1'(alpha)` (so `p_1(alpha+zeta)=q0+q1*zeta+...`). The
standard first-order implicit-function formula

    eta_1 = - [dG/dtau](0,w) / [dG/deta](0,w)

applies because `dG/deta(0,w)=r*c1^r*w^(r-1)!=0` (00-branch-expansion.md
Sec 3). Direct differentiation of (**) gives

    dG/dtau(0,w) = r*c1^(r-1)*c2*w^(r+1) + q1*w,
    dG/deta(0,w) = r*c1^r*w^(r-1),

so

    eta_1 = -(r*c1^(r-1)*c2*w^(r+1) + q1*w) / (r*c1^r*w^(r-1)).

Using `w^r=-q0/c1^r` (so `w^(2-r)=-c1^r*w^2/q0`) this simplifies to the
closed form

    eta_1 = w^2 * [ p_1'(alpha)/(r*p_1(alpha)) - C''(alpha)/(2*C'(alpha)) ].   (dagger)

This is *Lagrange inversion at first order*: `eta_1` is an explicit rational
function of the edge jet `(c1,c2)` and exactly one native row's jet
`(q0,q1)=(p_1(alpha),p_1'(alpha))`, nothing deeper. Verified against an
independent sequential `sympy.solve` of `G=0` order-by-order (distinct code
path, no shared formula) and against direct numeric Newton root-finding on
the *original*, untransformed two-variable equation `C(z)^r+p_1(z)t=0`, for
`r in {2,3,5}` and multiple random complex coefficient draws
(`check_residue_ab.py`, checks 1-3).

## 2. The r=2, M=1 target: fully explicit

By the Corollary of `00-branch-expansion.md` Sec 4, the smallest A<B step
(`M=B0-A0=1`) has target `[tau^r]X = eta_(r-1)`. For `r=2` this is exactly
`eta_1`, so (dagger) with `r=2` already **is** the target coefficient.
Substituting `w^2=-q0/c1^2` into (dagger):

    [tau^(B-A)]X = eta_1
      = (1/(2*C'(alpha)^3)) * [ p_1(alpha)*C''(alpha) - p_1'(alpha)*C'(alpha) ].   (‡)

Hence, writing `Delta := p_1(alpha)*C''(alpha) - p_1'(alpha)*C'(alpha)`:

    Res_gamma(x dy) = -B*[tau^(B-A)]X = -B*Delta / (2*C'(alpha)^3).             (§)

`Delta` is an explicit, degree-(1,1) bilinear combination of the native row
`p_1(z)` (evaluated and differentiated once at `alpha`) and the edge `C(z)`
(differentiated once and twice at `alpha`) — nothing about `p_2,p_3,...` or
about `Q` appears anywhere in (‡)/(§).

## 3. General M, general r: the recursion exists but is not fully unrolled

For `M>=2` the same Newton-Puiseux/implicit-function machine determines
`eta_(rM-1)` from `eta_0,...,eta_(rM-2)` and the successive Taylor
coefficients of `p_1,...,p_M` and `C` by repeated implicit differentiation of
`G(tau,eta)=0` (the general Lagrange-Burmann/Faa-di-Bruno coefficient
extraction for an implicitly defined power series); each step is an
elementary, finite, purely algebraic computation, and `check_residue_ab.py`'s
sequential-solve oracle already reaches `eta_2,eta_3,eta_4` symbolically for
`r=2` as calibration. What is *not* done here is writing the general
`(r,M)` result as a single closed polynomial formula (the expression grows
combinatorially, as ordinary Lagrange-Burmann coefficients do); this is a
named scope limit of "as explicit as possible," not a logical gap — the
Theorem of `00-branch-expansion.md` Sec 4 already proves the dependency
(which rows) unconditionally for every `M`, only the closed-form
*expression* is worked out fully for `M=1`.

## 4. Fibre-level independence, restated exactly

As noted in `00-branch-expansion.md` Sec 3, the `c*t^a` term of `f` first
enters `G` at order `tau^(r(a-1))`, and `a=r*delta>=r` for all admissible
`(r,delta)`, so `r(a-1)>=r(r-1)>=r>r-1`, strictly beyond the order needed for
`eta_(r-1)`. **Formula (‡)/(§) is independent of the choice of fibre level
`c`.** This holds for every `r>=2`, not only `r=2`.

OPEN (verdict in `02-verdict.md`).
