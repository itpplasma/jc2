# The A<B branch expansion in the RNS frame

17 September 2026. Status: **AUTHOR-PROOF** for the stated scope (alpha a
simple root of the edge polynomial, transversal first row below the edge,
smallest step B0-A0=1); first unsupported step for that scope: none within
Sections 1-4 below (the dependency theorem is a direct Newton-Puiseux/Hensel
argument). The restriction to a simple root with a transversal next row is a
named scope limit, not a gap in the proof given.

Builds on, without modifying: `research/general-pq-carry-20260911/r16/c0-terminal-referee/checkpoint-13-slope-one-and-liouville.md`,
`research/r17/slope-one-support-wedge/02-wedge-terminal-theorem-or-control.md`,
`research/r17/slope-one-support-wedge/03-unequal-slope-boundary-and-handoff.md`,
and the RNS ansatz of `research/r17-rns-terminal-solver-20260917/00-working-packet.md`.

## 1. RNS frame and a convenient chart

Fix `u,v>=1, u!=v, 1<r<s, gcd(r,s)=1, beta,kappa in C*`, `H=x^u y^v`,

    P = H^r + U,   Q = beta*H^s + V,

with `U,V` supported in the closed RNS rectangles (00-working-packet.md).
Fix a primitive normal `(A0,B0)`, `gcd(A0,B0)=1`, with the common face weight
`delta = B0*v - A0*u > 0` (03-unequal-slope-boundary-and-handoff.md, Sec 1).
"A<B" means `A0<B0` (the actual branch exponents are `A=e*A0, B=e*B0` for the
branch's own ramification `e`, so `A<B` iff `A0<B0`, for any `e>0`).

To avoid a spurious degeneracy in the general Bezout chart (Remark below),
take the specific representative `A0=1`, `B0>=2` an integer with `B0*v>u`
(always available), Bezout pair `(n0,m0)=(1-B0,1)`, so `A0*n0+B0*m0=1` holds
and `m0=1`. The chart of note 03 Sec 1 becomes

    x = t*z,   y = t^(-B0) z^(1-B0),   t=x^(1-B0) y^(-1), z=x^(B0) y.

*Remark (why m0=1 matters).* In general `x=t^(A0) z^(m0)`, so the branch
function `X(tau)` defined by `x=tau^A X(tau)` equals `Z(tau)^(m0)`, where
`Z` is the Weierstrass/Puiseux root constructed below. Raising a power series
to a fixed nonzero integer power `m0` is a standard, strictly triangular
operation (the coefficient of `tau^k` in `Z^(m0)` depends only on
`Z_0,...,Z_k`), so every dependency statement below transfers unchanged from
`Z` to `X`; only the final closed-form numbers pick up the extra elementary
step. Choosing `A0=1` makes `m0=1` achievable exactly, so here `X=Z`
identically and no translation step is needed. This is a chart choice, not a
restriction on `(u,v,r,s)`.

Put `a=r*delta`, `P=t^(-a) p(t,z)` with `p` a genuine polynomial (native
rectangle conditions of note 03 Sec 1, eq (3)-(4), guarantee this).

## 2. Native rows and the edge

Because `P` is a polynomial, `p(t,z)` is a *finite* polynomial in `t`:

    p(t,z) = C(z)^r + p_1(z) t + p_2(z) t^2 + ... + p_L(z) t^L.      (*)

`p_0 = C(z)^r` is the edge (checkpoint-13 Sec 1: `C` has a nonzero root by
hypothesis). Each `p_j(z)` (`j>=1`) is obtained, via note 03 eq (3)
(`h = n0(i-a)+B0 j`, `k = -m0(i-a)+A0 j`, here `n0=1-B0, m0=A0=1`), from the
native `U`-coefficients lying on the line "t-order exactly `j`", i.e.
weighted one level below the edge for `j=1`, two levels for `j=2`, etc. This
row decomposition uses only `U` (rows of `P`); it never touches `V` — `X(tau)`
below is a function of the branch of `{P=c}` alone, independent of `Q`.

## 3. The branch, under a scope-limiting hypothesis

Fix a nonzero root `alpha` of `C`. **Assume `alpha` is a simple root of `C`**
(`C(alpha)=0, c1:=C'(alpha)!=0`) **and the transversality hypothesis
`q0:=p_1(alpha)!=0`.** (This is the named scope limit; Section 4 explains why
it is generic and where it fails.)

At `(t,z)=(0,alpha)`, `f(t,z):=p(t,z)-c*t^a` (any fixed fibre level `c`) has
`f(0,z)=C(z)^r`, a zero of order exactly `r` at `z=alpha`. Write `z=alpha+zeta`
and expand `f(t,alpha+zeta) = c1^r*zeta^r + O(zeta^(r+1)) + q0*t + O(t*zeta,t^2)
- c*t^a`. Since `a=r*delta>=r>=2` (as `r>=2, delta>=1`), the `c*t^a` term is
of strictly higher order than both leading terms and is irrelevant to every
claim below — **the branch data through the target order does not depend on
which fibre level `c` was chosen.**

The Newton polygon of `f(t,alpha+zeta)` in `(t,zeta)` has exactly one edge,
from `(0,r)` to `(1,0)`; `gcd(r,1)=1`, and both endpoint coefficients
(`c1^r` and `q0`) are nonzero by hypothesis. By the standard Newton-Puiseux
theorem this edge is irreducible: substituting `t=tau^r`, `zeta=tau*eta(tau)`
resolves it into a single unramified branch. Concretely,

    G(tau,eta) := tau^(-r) f(tau^r, alpha+tau*eta)
                = eta^r (c1+c2*tau*eta+...)^r + p_1(alpha+tau*eta)
                  + p_2(alpha+tau*eta)*tau^r + ... - c*tau^(r(a-1))     (**)

is a genuine formal power series in `(tau,eta)` (no negative or fractional
powers), with `G(0,eta)=c1^r*eta^r+q0`. Its `r` roots `w` (any `r`-th root of
`-q0/c1^r`) are simple, since

    dG/deta (0,w) = r*c1^r*w^(r-1) != 0

(`c1!=0`, and `w!=0` because `q0!=0`). By the formal Implicit Function
Theorem there is a **unique** `eta(tau) in C[[tau]]` with `eta(0)=w` solving
`G(tau,eta(tau))=0`, obtained order by order by differentiating `(**)`.

Fix such a root `w` and set `t=tau^r`, `z=Z(tau)=alpha+tau*eta(tau)`,
`X(tau)=Z(tau)` (Section 1 Remark). This is the branch of Section 3.1
promised by the general framework; it has ramification `e=r`, so the actual
exponents are `A=r*A0=r`, `B=r*B0`.

## 4. Which native rows determine which coefficients

**Theorem.** For `k>=0`, the coefficient `[tau^k]eta` is determined by, and
only by, `p_0=C^r, p_1,...,p_(floor(k/r)+1)` — i.e. by the edge and by the
native rows of `P` through `floor(k/r)+1` steps below it. No coefficient of
`Q` enters.

*Proof.* In `(**)`, `p_j(alpha+tau*eta)` appears multiplied by `tau^(r(j-1))`
(the `t^j*tau^(-r)` bookkeeping of (*)). So `G(tau,eta)`, expanded as a power
series in `tau` with `eta` held as an independent formal variable, has its
`tau^m`-coefficient depending on `p_1,...,p_(floor(m/r)+1)` only (`p_1` enters
at `tau^0`, `p_2` at `tau^r`, `p_3` at `tau^(2r)`, ...; the `c*t^a` term
enters no earlier than `tau^(r(a-1))`, always beyond every order used here —
Section 3). The Implicit Function Theorem determines `eta_0,...,eta_k`
recursively from `G` truncated at `tau^k` (each new order uses one more
derivative of `G` and the previously solved lower `eta_i`'s), so `eta_k`
depends on exactly the rows entering by order `tau^k`, i.e. through
`p_(floor(k/r)+1)`. Rows `p_(floor(k/r)+2), p_(floor(k/r)+3), ...` do not
appear in the truncation and hence cannot affect `eta_k`. QED.

**Corollary (target coefficient).** The task's target is `[tau^(B-A)]X`, and
here `B-A = e(B0-A0) = r*(B0-A0)`. Writing `M:=B0-A0>=1` (the "how far into
A<B" parameter), `[tau^(rM)]X = eta_(rM-1)`, which by the Theorem is
determined by exactly the rows `p_1,...,p_M` — **`M` native rows below the
edge, no more, no fewer.** For the smallest step `M=1`, the entire target
coefficient is a function of `p_1(z)` and `C(z)` alone (their Taylor jets at
`alpha`); `p_2,p_3,...` are irrelevant.

**Answer to "what determines the next coefficients":** the edge `C(z)` alone
fixes only `X(0)=alpha` (`M=0`). Each further native row `p_j` of `P`, taken
one at a time via the standard Newton-Puiseux/implicit-function recursion,
unlocks exactly the next block of `r` Puiseux coefficients of `X`; row `p_M`
is first needed, and is exactly sufficient, to reach `[tau^(rM)]X`. This
mechanism is purely a property of `P` (the branch of `{P=c}`); `Q` enters the
argument only through the external claim `Res_gamma(x dy)=0` (checkpoint-13
eq (1)), never through the value of the coefficient itself.

## 5. Scope and status

**AUTHOR-PROOF** for: `alpha` a simple root of `C`; `p_1(alpha)!=0`
(transversal next row); target step `M=B0-A0` general in the dependency
Theorem, explicit closed form given only for `M=1` (Section 6/01). Not
addressed here: `alpha` a multiple root of `C`, or `p_1(alpha)=0` (a
different, non-generic Newton polygon with possibly several distinct
ramification indices; the single-edge/Hensel argument above does not apply
and would need a genuine multi-step Newton-polygon analysis). These are named
scope limits, not silent gaps.

OPEN (this note only establishes the branch-expansion mechanism; the verdict
is in `02-verdict.md`).
