# R7 global invariant I: the odd critical map on the source double cover

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF, unreviewed.**
This checkpoint constructs the requested global P1 object. It is an exact
identity for every reduced rational T with the marked origin/infinity shape;
sector emptiness is NOT claimed here.

```text
TERMINAL CLAIM: exclude every c=0,b!=0 mixed normalized GGV solution.
ESTABLISHED: the reviewed rational T and the full differential expression
  J_T=2yT'+T+2yT^2; the preceding worker checkpoint gives exact T-only lift
  recognition in both m strata.
NEW CHECKPOINT: after y=x^2, J_T is exactly the critical differential of one
  odd rational map Z:P1_x->P1_Z. Its degree and all exceptional charts are
  explicit, without choosing or ordering roots.
FIRST GAP: identify the forced ramification divisor of Z for a full solution
  and decide whether the unmarked ramification can survive.
FALSIFIER: failure of (4), cancellation lowering deg Z, or a marked pole at x=0.
FORBIDDEN: assume roots real; count zeros of Z' at poles of Z as ramification;
  use Riemann-Hurwitz before proving the degree and reducedness of Z.
CHECK: check_r7_ggv_odd_critical_map.py; exact symbolic/local oracles.
```

## 1. Input

Let T=N/P in C(y) be reduced, P monic, P(0)!=0, y^2|N, and

    deg P=ell>=3, deg N=ell-1,
    T=theta/y+O(y^-2), theta!=0, 1-2theta!=0.              (1)

Put

    R=1-2yT, D=P-2yN,
    J_T=2yT'+T+2yT^2.                                     (2)

For a normalized c=0 solution these hypotheses are the reviewed origin and
infinity data, with theta^2=d/3. No solution equation is required for the
identities below.

Pass to the double cover pi:P1_x->P1_y, y=x^2. Define

    Z(x)=x R(x^2)/(1-R(x^2)).                              (3)

This is intrinsic to T and the marked source y=0; no root of q, P, or D is
selected.

## 2. Exact critical-map theorem

**Theorem 1.** The function Z is an odd reduced rational map of degree 2ell,
regular as a map at x=infinity, with

    Z=D(x^2)/(2x N(x^2)),
    Z+x=P(x^2)/(2x N(x^2)),
    T(x^2)=1/[2x(Z+x)],
    R(x^2)=Z/(Z+x).                                       (4)

Moreover the full differential expression is exactly

    J_T(x^2)=- Z'(x)/[2(Z+x)^2].                          (5)

Thus away from poles of Z the zeros of J_T, after the explicit correction
2 div(Z+x), ARE the critical divisor of Z. At a pole of Z one must use the
local degree of the map rather than the affine zero order of Z'; (5) retains
that distinction automatically.

Proof. Since 1-R=2yT, (3) immediately gives the first equality in (4); adding
x gives the second, because D+2yN=P. The other two follow by inversion.
For (5), under y=x^2 one has 2y d/dy=x d/dx. Differentiate
T(x^2)=1/[2x(Z+x)]:

 x dT/dx+T+2x^2T^2=-Z'/[2(Z+x)^2].

The left side is J_T(x^2). This proves (5) without using E=0.

Reducedness and degree require a check, not a genericity assertion.
If D(x^2) and xN(x^2) shared a nonzero root x0, then D(x0^2)=N(x0^2)=0,
hence P(x0^2)=0, contradicting gcd(P,N)=1. The factor x cannot divide the
numerator because D(0)=P(0)!=0. Therefore (4)'s first fraction is reduced.
Its numerator has degree 2ell with leading coefficient 1-2theta, while its
denominator has degree 2ell-1 with leading coefficient 2theta. Hence

    deg(Z)=2ell,  Z(x)=[(1-2theta)/(2theta)]x+O(x^-1).     (6)

In particular infinity has local degree one and is unramified. Oddness follows
from the even polynomials D(x^2),N(x^2) and the single factor x downstairs.
QED.

## 3. Local dictionary, with poles treated correctly

The identities also give the following chart-free local translations at every
nonzero alpha in the y-line and either lift x0^2=alpha.

* If T has a pole of order r>=2 at alpha, then Z+x has a zero of order r and
  Z=-x+O((x-x0)^r). Hence Z'(x0)=-1: this point is unramified.
* If T has a simple pole of residue one, then
  Z+x=(x-x0)+O((x-x0)^2). The linear term cancels that of -x in Z; the
  ramification order is read exactly from (5), rather than guessed from the
  pole order alone.
* If T is finite and nonzero, then Z+x is a unit and
  ord_x0 Z'=ord_alpha J_T.
* If T has a zero of order g>=1, then Z is a pole of order g. Its map
  ramification order is g-1, while (5) gives ord_alpha J_T=g-1. Here Z' has
  a pole, not a zero; counting affine critical points would be wrong.

The final assertion follows locally from Z=c u^-g+...: Z' has pole g+1 and
(Z+x)^2 has pole 2g, so the quotient in (5) has order g-1.

These statements include repeated zeros/poles and arbitrary complex alpha.
No discriminant or reality hypothesis appears.

## 4. Why this changes the mixed-sector critical path

The older divisor and moment notes describe poles of T and zeros of J_T in
the y-line. Equations (3)--(6) package ALL of them into the ordinary
ramification theory of one degree-2ell map on P1. Therefore the natural global
fixed quantity requested in the prompt is now

    deg Ram(Z)=2 deg(Z)-2=4ell-2.                         (7)

Equation (7) alone is not an exclusion. The next step is to insert the exact
full-solution local orders into Ram(Z), subtract the forced marked divisor,
and classify the effective residual ramification. That subtraction is done in
the continuation checkpoint, not assumed here.

The large-degree CRT profiles are not certified by this theorem: they satisfy
many local conditions while failing the full residual. The preceding exact
T-only checkpoint detects them by the marked coefficient u_1. Any use of (7)
on a purported full solution must likewise consume the exact J_T orders from
the full residual, not merely polynomiality/local CRT data.

## Verification and first gap

The checker derives (5) twice (direct chain rule and the P,N formula), proves
reducedness/degree on exact families, checks oddness and infinity, and uses
local Laurent models to distinguish finite critical points from ramified poles.
No Groebner basis, finite-degree emptiness search, or independent review is
claimed.

**First gap:** determine Ram(Z) on a full m=0 mixed solution and prove whether
its unmarked part can be nonzero. This theorem provides the global divisor
object; it does not yet claim that its total degree conflicts with the local
GGV data.
