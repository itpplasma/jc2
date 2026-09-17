# Every split subbranch has a finite target limit

17 September 2026. Status: **AUTHOR-PROOF**. This removes the pole-order part
of `R20_HGEN_GAP` without assuming total ramification. It does not produce a
graph component; the exact remaining obstruction is isolated in note 02.

## 1. Local data, with the parameter term retained

Use the notation of `research/r20-dicritical/`. After exchanging the source
variables, `v>u`. Put

    d=rv,                 n=Aru,
    delta=Bd-n=r(Bv-Au)>0.

At a nonzero root `alpha` of `C(X)` of multiplicity `mu`, set `z=X-alpha`.
The shared-face theorem gives

    Phi(X,tau;p)=Phi_0(X,tau)-p*tau^delta,
    Phi(X,0;p)=C(X)^r,
    k=ord_z Phi(alpha+z,0;p)=r*mu.                    (1)

Here `Phi=tau^(-n)F_p(tau^A X,tau^B)`, exactly as in R20. The coefficient of
`p` is not a generic perturbation: it is the literal term coming from
`-p*t^d`. Also `deg C=u`, so `1<=mu<=u`.

Fix a generic `p` and any Puiseux subbranch of (1). After normalization write

    tau=sigma^e,       X=alpha+z(sigma),              (2)

where `e>=1`. Every subbranch is retained. No assertion is made that the sum
of the indices is one or that one branch carries the whole `k`-cluster.

## 2. Exact chart identity

Let

    F_p(x,t)=t^d(P(x,t^(-1))-p),
    x=tau^A X,         t=tau^B,
    F_p=tau^n Phi.

Differentiate first at fixed `x`. On `Phi=0` (equivalently `P=p`),

    P_y=(1/B) tau^[n-B(d-1)](A X Phi_X-tau Phi_tau).  (3)

Indeed `F_t=-t^(d-2)P_y` on the fibre, while

    B tau^(B-1)F_t
      =tau^(n-1)(tau Phi_tau-A X Phi_X).

Now differentiate `Phi(X(sigma),sigma^e;p)=0`. Since `alpha!=0`, the common
factor

    A X+(sigma/e)dX/dsigma

has nonzero constant term `A alpha`. It occurs both in (3) and in
`dx/dsigma`, so it cancels without a genericity assumption. Using
`dQ=-kappa dx/P_y` gives the exact identity

    dQ/dsigma
      =-kappa*e*B*sigma^[eA-1-e(n-B(d-1))]/Phi_X.    (4)

This is the split-cluster replacement for R20's face-only order calculation.
It retains the full polar `Phi_X`, including every contact with another
subbranch.

## 3. Parameter sensitivity and the polar order

Let

    q=ord_tau(partial X/partial p)                    (5)

on the chosen algebraic Puiseux root. The polynomial in (1) is separable over
`C(p)((tau))`: a common root of `Phi` and `Phi_X` would be algebraic over
`C((tau))` from `Phi_X=0`, while `Phi=0` would make the transcendental `p`
algebraic over that field. Implicit differentiation is therefore legitimate,
and

    Phi_X * partial X/partial p = tau^delta.

Consequently

    ord_sigma(Phi_X)=e(delta-q).                     (6)

Substitution into (4), followed by `delta=Bd-n`, yields the exact per-branch
formula

    ord_sigma(dQ/dsigma)=e(q+A-B)-1.                 (7)

The source ramification index `e`, the face multiplicity `k`, and the target
image degree are three different integers. Formula (7) does not identify
them.

## 4. Newton contact bound, for every subbranch

We prove

    q >= delta/k.                                    (8)

Take a second generic parameter `p'`, algebraically independent of `p`.
Weierstrass preparation at `(alpha,0)` factors the `p'` fibre as a unit times
its `k` local Puiseux roots `z_1(p',tau),...,z_k(p',tau)`, counted with
multiplicity. Evaluating it at the chosen root `z_i(p,tau)` gives

    (p-p')tau^delta
      = unit * product_j (z_i(p,tau)-z_j(p',tau)).    (9)

Thus the sum of the `k` contact orders on the right is exactly `delta`.

The first coefficient of `z_i(p,tau)` which is nonconstant over `C` occurs
at order `q`: differentiating an algebraic coefficient in characteristic
zero does not change that first order. Among the `p'` roots there is a root
with the same preceding, parameter-independent Newton choices, and its
contact with `z_i(p,tau)` is exactly `q`. Every other `p'` root separates at
that order or earlier. Therefore every factor in (9) has contact at most `q`,
and

    delta <= k*q,

which is (8). This is the Newton-polygon statement that the parameter point
`(0,delta)` cannot acquire a first parameter-dependent slope smaller than
`delta/k` while the local monic point `(k,0)` is retained. It applies after
arbitrary parameter-independent intermediate splittings, so hierarchical
clusters are included.

## 5. Finiteness

Because `k=r*mu`,

    delta/k=(Bv-Au)/mu
             >=(Bv-Au)/u
             =B(v/u)-A
             >B-A.                                  (10)

The last inequality is exactly `v>u`. By (8), `q+A-B>0`. Its denominator
divides the ramification index `e`, hence `e(q+A-B)` is a positive integer.
Formula (7) now gives

    ord_sigma(dQ/dsigma)>=0.                          (11)

So `Q` has a finite limit on **every** normalized subbranch of every split
nonzero-root cluster. This includes all zero coefficients beyond the face,
all intermediate Newton splittings, and both `A<B` and `A>=B`.

The conclusion is only finiteness. The limit belongs a priori to an algebraic
extension of `C(p)`. Note 02 explains why replacing "algebraic" by
"single-valued polynomial" is the next unsupported step.

## 6. Controls

For the recorded split polynomial

    P=x^2 y^4-6xy^3+(9+x^3)y^2,

one has `A=B=1`, `delta=k=2`, and

    Phi=(X-3)^2-p*tau^2+X^3*tau^3.

Both index-one branches first depend on `p` at `q=1`, so (7) gives order zero
for `dQ/dsigma`, exactly as predicted. This repairs the earlier statement that
the full polar could be replaced by the face derivative: here the other
branch contributes to `Phi_X`.

The formal `r=1` boundary obeys the same valuation theorem. It does not enter
the RNS hard core and cannot trigger the `r>=2` target-degree contradiction.
The standing rational controls retain finite affine poles because they fail
the original polynomial support hypotheses used in (10); no pole-removal
claim is made for them.
