# R9-08 prediction checkpoint: 3-adic Newton polygon route for the v=0 Laguerre pair

Status: PREDICTION BEFORE COMPUTATION. No p-adic exclusion is claimed here.

For the v=0 next band,

`theta^2=k-1/3=(3k-1)/3`, `k>=2`.

Let `K=Q(theta)` and let `v` be the valuation at the prime above 3 normalized by

`v(3)=2`.

Because `3k-1` is a 3-adic unit,

`v(theta)=-1`.                                                   (1)

Every element of K is `a+b theta`, `a,b in Q`. The two summands have valuation parities

`v(a)=2 v_3(a)` even,
`v(b theta)=2v_3(b)-1` odd.                                     (2)

Therefore, when both are nonzero,

`v(a+b theta)=min(2v_3(a), 2v_3(b)-1)`                           (3)

with NO hidden cancellation. This parity separation is the key advantage over archimedean root-location arguments.

For

`B=L_s^(theta-s)(delta)`, `A=L_s^(theta-s-1)(delta)`, `s=2k-2`,

its explicit coefficients are

`[delta^j]B=(-1)^j binom(theta,s-j)/j!`,
`[delta^j]A=(-1)^j binom(theta-1,s-j)/j!`.                       (4)

Before reduction by `theta^2`, the numerator factors in each binomial have valuation -1, so absent a cancellation introduced by the contiguous combination, their raw valuations are controlled exactly by factorial 3-adic valuations.

The contact polynomial is

`C0=[2delta(3k-2)+2k-theta]B+2theta A`.                          (5)

The origin polynomial is

`O0=3(4k-3)delta B^2(delta B-theta A)-k`.                        (6)

## Falsifiable predictions

P3A. The Newton polygon of C0 at v has a small number of slopes admitting a closed formula in terms of `v_3(j!)`; in particular every root delta of C0 has valuation in an explicit finite set depending arithmetically on k, not on any complex-root geometry.

P3B. For each allowed valuation of delta, the valuation of the nonconstant term

`3(4k-3)delta B^2(delta B-theta A)`

in O0 is different from `v(k)=2v_3(k)`, so O0 cannot vanish. If equality occurs for some k-stratum, refine to the first residue in the ramified local field rather than abandon the route.

P3C. Because rational and theta parts have opposite parity, all coefficient-valuation calculations can be certified using exact integer valuations; no floating point, modular lifting, or positivity is needed.

## Controls

- A p-adic proof must cover both embeddings automatically; they define the same ramified place.
- If a Newton edge has multiple terms of the same valuation, its residual polynomial must be retained; slope data alone do not prove root existence or nonexistence.
- `k` divisible by 3 is a separate valuation stratum because `v(k)>0`.
- No finite scan will be promoted to an all-k theorem.

## Persistence decision

**INVENT A NEW PATH / FOLLOW THROUGH.** Next executable step: compute exact coefficient valuations of C0 for a moderate range of k using arithmetic in the quadratic basis `1,theta`, identify the Newton-polygon pattern, and then prove that pattern directly from (4) and Legendre's formula for `v_3(n!)`. Only after the polygon is proved will O0 valuations be used terminally.
