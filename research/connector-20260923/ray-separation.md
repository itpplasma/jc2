# Uniform ray separation for the symmetric graph dual

23 September 2026. Author: ChatGPT connector session. **AUTHOR-PROOF**, not independently reviewed. This is an additive contribution; it does not change the coordinator's graph, plan, or other workers' files.

Read against `ae631c5ef246309045004a19252e43f8e8f7c673`; refreshed before publication to `661526b25ed8e4cacad790b6d444dd2549d39a8b` (only PLAN changed). Exact consumer: `research/coord-20260922/w6r1-graph-dual-clean-star/proof.md`, section 3, and its `review-opus/review.md`, sections 1 and 5. Their unresolved real-arm/acnode condition (RA), called (R'') in the review, is proved below for every degree. The other topological and source adapters retain their own evidence status.

## 1. Statement

For an integer r >= 3 put

    p(t) = t^r - r t,
    q(t) = r/(r+1) t^(r+1) - r/2 t^2,
    c = 1-r,             rho = r^(1/(r-1)),
    A = r/(2(r+1)),      K = A(r-1) > 0.

For c < x < 0 let t_0(x) in (0,1) and t_+(x) in (1,rho) be the two positive real roots of p(t)=x. Then q(t_0)<q(t_+), and **no other root t of p(t)=x has q(t) in the closed interval [q(t_0),q(t_+)]**.

In particular, every collision of non-carried punctures over this real arm occurs off the closed carried interval. This holds for every r, not just the degrees in the numerical checks of w6r1. At x=c no non-carried root has the cusp value q(1). Rotation transports the statement to every cusp ray.

At x=0 the even-r endpoint is regular and has the stated radial star. For odd r the endpoint contains paired nodes and must still be treated by the separate small-base-point splitting construction of w6r1. We do NOT assert distinct carried and partner sheets at that singular endpoint.

## 2. The decisive quadratic identity

There is an exact polynomial identity

    q(t) - A((r-1)t^2 + 2xt) = r/(r+1) t (p(t)-x).       (Q)

Thus, on the fibre p(t)=x, the ordinate q is represented by the quadratic

    Q_x(t) = A((r-1)t^2 + 2xt).

Write a nonreal root as t=a+ib, b != 0. Since x is real,

    Im Q_x(a+ib) = 2 A b ((r-1)a+x).

Consequently q(t) can be real only when

    a = -x/(r-1).

At that value its real part is

    q(t) = -K(a^2+b^2).                                  (1)

On the other hand, for the carried real root t_0,

    q(t_0) = K((t_0-a)^2-a^2).                           (2)

Subtracting gives the STRICT separation

    q(t_0)-q(t) = K((t_0-a)^2+b^2) > 0.                 (3)

Every nonreal root whose image is real therefore lies strictly to the left of the carried interval. A nonreal image is of course not on a real interval. This proves the previously open acnode clause without finding or counting any acnodes, taking resultants, estimating roots, or using a bound on r.

The same calculation applies at x=c with a=1 and t_0=1. Its right side is K b^2>0, so no nonreal root shares the cusp point.

## 3. Real roots and ordering

The real function p decreases on (0,1), increases on (1,rho), and has p(0)=p(rho)=0 and p(1)=c. Hence the two positive roots exist as stated. For x in (c,0), q'(t)=t p'(t) gives

    d/dx [q(t_+(x))-q(t_0(x))] = t_+(x)-t_0(x) > 0.

The difference tends to zero as x decreases to c, so q(t_+)>q(t_0).

If r is even, p(t)>0 for t<0, so there are no other real roots. If r is odd, there is exactly one additional real root t_-(x)<-rho. It satisfies t_-+t_+<0 and t_--t_+<0. Using (Q),

    q(t_-)-q(t_+)
      = A(t_--t_+) ((r-1)(t_-+t_+)+2x) > 0,             (4)

because both factors after A are negative. This root is strictly to the right of the carried interval. The same strict inequality holds at x=c. These observations finish the proof.

## 4. Rotation, endpoint, and exact scope of the handoff

For zeta^(r-1)=1,

    p(zeta t)=zeta p(t),       q(zeta t)=zeta^2 q(t).

Therefore (3)-(4) apply to each rotated cusp arm. On any compact subinterval of its open ray the moving carried segment is separated from every other puncture. Node detours have support away from that segment; their full twists do not change its arc class.

At x=0 the roots are 0 and rho zeta. Their ordinates are 0 and K rho^2 zeta^2. If r is even, r-1 is odd, the latter values are distinct, and the r-1 carried segments are the distinct radial spokes. If r is odd, opposite roots have equal ordinates; this is precisely why the existing odd-degree base-point split is required. Nothing here silently replaces it by a regular fibre at x=0.

**What this closes:** the all-degree real-arm/acnode inequality (R'') in the independently reviewed conditional star lemma. The proof itself uses only (Q) and elementary real calculus. It also proves that no extra sheet meets the actual cusp point at the end of an arm.

**What is not claimed:** a universal STRAIGHT-ARM theorem; nonexistence of all other collisions in a cusp's projection fibre; an independent review of odd-degree splitting, stratum nonemptiness, Theorem T, or the source consumer; coverage of all polynomial curves, class II, special infinity, mixed unions, or JC2. The coordinator should obtain an independent review of this leaf before promoting the composed result. The old finite-degree scans are no longer needed for (R''), but their other uses are unchanged.

Closest control: the dirty bases N37/N49/N411s2/N413s8 are outside the specific symmetric-ray configuration. The argument makes no endpoint-label-only inference and does not assert that arbitrary straight or Hurwitz-changed arms are clean. It contains no Keller conclusion without C/284 and its actual-source hypotheses.

## 5. Reproducible exact algebra check

Run the following with Python 3 and SymPy. It checks polynomial remainders independently of the substitution used in (Q), the real/imaginary identities, the real-branch comparison, and a coefficient mutation. The inequalities for all r are proved above, not inferred from these finite tests. No braid tracker or independent review is claimed.

```python
from __future__ import annotations
import sympy as sp

t = sp.symbols('t')
x = sp.symbols('x', real=True)
a, b, t0, tp, tm = sp.symbols('a b t0 tp tm', real=True)
checks = 0
for r in range(2, 41):
    p = t**r-r*t
    q = sp.Rational(r, r+1)*t**(r+1)-sp.Rational(r, 2)*t**2
    A = sp.Rational(r, 2*(r+1))
    K = A*(r-1)
    Q = A*((r-1)*t**2+2*x*t)
    assert sp.expand(sp.rem(q, p-x, t)-sp.rem(Q, p-x, t)) == 0
    checks += 1
    assert sp.expand(sp.diff(q, t)-t*sp.diff(p, t)) == 0
    checks += 1
    z = sp.expand_complex(Q.subs(t, a+sp.I*b))
    assert sp.simplify(sp.im(z)-2*A*b*((r-1)*a+x)) == 0
    checks += 1
    assert sp.simplify(sp.re(z).subs(x, -(r-1)*a)+K*(a*a+b*b)) == 0
    checks += 1
    assert sp.simplify(Q.subs({t:t0, x:-(r-1)*a})+K*a*a-K*(t0-a)**2) == 0
    checks += 1
    assert sp.expand(Q.subs(t, tm)-Q.subs(t, tp)
                     -A*(tm-tp)*((r-1)*(tm+tp)+2*x)) == 0
    checks += 1
    assert sp.simplify(q.subs(t, 1)+K) == 0
    checks += 1
    assert sp.expand(sp.rem(q+t*t, p-x, t)-sp.rem(Q, p-x, t)) != 0
    checks += 1
print(f'PASS: {checks} exact identities/negative controls; degrees 2..40.')
```

Executed in this connector session; output:

    PASS: 312 exact identities/negative controls; degrees 2..40.

The checker includes degree 2 as an additional algebra calibration; the stated graph-dual handoff is r>=3.
