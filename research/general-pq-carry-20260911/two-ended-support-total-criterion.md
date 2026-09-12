# Total two-ended support criterion for the square normal defect

12 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted JC2 remains OPEN.

This is a family-level consequence of the two-ended support theorem. It turns
the coefficient-by-coefficient count into a single degree-loss criterion. The
pure-monomial infinity endpoint remains separate, as in
`two-ended-normal-defect-support.md`.

## 1. Setup

Keep a primitive 2:3 square-core branch

    p=2d, q=3d, g=beta*d,
    A=H^2+N, deg_t N<g,

with zero-end hatted normal order `rho_0` and a nonmonomial proper-power
infinity endpoint. Write its rational infinity slope as

    theta=(alpha-sigma)/beta.

The endpoint deck and positivity hypotheses give

    0 <= theta < 1.

For the coefficient with deficit index `k`, the exact two-ended support theorem
allows only

    rho_0-k <= m < -theta*k,

where a Laurent monomial has source exponent

    e=alpha*k+beta*m.

Consequently its number of possible monomials is

    M_k=max(0, k-rho_0-floor(theta*k)),
    g+1 <= k <= 2g.                         (1)

## 2. Monotonicity of the remaining support

Put

    f(k)=k-rho_0-floor(theta*k).

Because `0<=theta<1`,

    f(k+1)-f(k)
      =1-(floor(theta*(k+1))-floor(theta*k)) >= 0.       (2)

Thus the largest possible support count occurs at the top deficit index
`k=2g`. In particular, the single inequality

    **rho_0 + floor(2g*theta) >= 2g**                     (3)

implies `M_k=0` for every `g+1<=k<=2g`. Therefore

    **N=0.**                                             (4)

No coefficient-zero stratum is discarded: (1) is applied to every fixed
coefficient index, including indices whose leading coefficient vanishes.

## 3. Keller consequence

On an actual square-core Keller branch, `N=0` gives `A=H^2`. Since `H` is
nonconstant in `t`, it has a root over an algebraic closure of `C(z)`. At that
root

    A_z=2H H_z=0,
    A_t=2H H_t=0,

so `[A,B]=0`, contradicting the nonzero scalar Jacobian. Hence every actual
branch in the nonmonomial infinity stratum must satisfy the strict residual
inequality

    **rho_0 + floor(2g*theta) < 2g.**                    (5)

This is a genuine family deletion: it removes all branches whose zero-end
normal defect is too deep for their opposite-end slope. It also replaces the
previously informal phrase “the support polytope may be empty” by one exact
top-index test.

## 4. Interaction with the endpoint trichotomy

The support criterion is deliberately not presented as a closure of the
saturated balance core. For an ordinary sub-scalar balance,

    a=3rho<5delta,

so

    rho<5delta/3.                                      (6)

Since `theta<alpha/beta`,

    floor(2g*theta)<2d*alpha.

Therefore

    rho+floor(2g*theta)
      < 5d(beta-alpha)/3+2d*alpha
      = d(5beta+alpha)/3
      < 2d*beta=2g,                                     (7)

where the last inequality is exactly `alpha<beta`. Thus no ordinary balance
can satisfy the support-emptying hypothesis (3). The same calculation applies
to the delayed equality `3rho=5delta`, which also has `rho<2delta`.

The criterion therefore removes only sufficiently deep normal defects outside
these balance orders. The two-ended transport or a non-scalar higher-jet
producer is still required at the saturated balance core.

## 5. Scope

The criterion does not prove (3) for the remaining branches. It does not apply
to the pure-monomial infinity root, where the denominator bound on `theta` is
unavailable, and it does not supply the missing canonical-tail divisibility
producer. The first unsupported implication after this theorem is precisely
the residual strict inequality (5), together with the separate monomial
infinity stratum.
