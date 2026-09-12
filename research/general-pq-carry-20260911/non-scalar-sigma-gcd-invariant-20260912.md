# Non-scalar Sigma transport: the exact gcd invariant and a resonant obstruction

12 September 2026. Evidence-only lane D. Original unrestricted JC2 remains
OPEN. This note does not edit the project dashboard or proof graph.

## 1. Information target

The scalar coincidence `k=rho` gives `G | K_rho` after the lower transport
rows are removed. The target here is the strongest analogous divisibility
that follows at a general non-scalar order `k != rho`, and an exact test of
whether it can still force the factor cut `T | D` on resonant primes.

Work in `C[x,w]` with the exact identity

    3 H B = L_H(Z) + K,

where

    L_H(Y)=(x H_x-delta H)Y_w-H_w*xY_x+k H_w Y,
    H=G+O(x),  Sigma in x^rho C[x,w],  Z(0,w)=0,

and `B,K` have no coefficients below `x^rho`. Assume `G` is nonconstant and
primitive (the gcd of its irreducible multiplicities is one). Repeated and
zero-resultant factors are retained.

## 2. Exact non-scalar invariant

Let `m<rho` be the first nonzero `x`-coefficient of `Z`, say `z_m(w)`. The
first transport equation is

    -delta G z_m' + (k-m)G' z_m = 0.                    (1)

Primitivity and unique factorization imply that a nonzero polynomial solution
has

    z_m=c G^ell,
    ell=(k-m)/delta in Z_{≥0}.                          (2)

The corresponding term is an exact kernel:

    L_H(x^m H^ell)=0  whenever k=m+delta*ell.           (3)

Subtracting these tangent modes successively removes every coefficient below
`rho` without changing the exact transport equation. The residual term is
`x^rho z_rho+O(x^(rho+1))`, and its order-`rho` equation is

    3G B_rho=-delta G z_rho'+(k-rho)G'z_rho+K_rho.       (4)

Therefore, when `k != rho`,

    K_rho+(k-rho)G'z_rho = 0 mod G,

and hence the exact coefficient-free necessary condition is

    **gcd(G,G') divides K_rho.**                         (5)

This is also the exact solvability condition for the single congruence (4)
modulo `G`; no stronger divisibility can be extracted from that congruence
without using additional information about `z_rho` or later rows. At `k=rho`
the `G'z_rho` term disappears, recovering the stronger scalar condition
`G | K_rho`.

## 3. Resonant family defeating factor-lattice extensions

For integers `a>=1` and `L>=4a+1` with `gcd(L,28a)=1`, set

    delta=28a,  rho=36a,  k=32a,
    T=w^(8a),  S=1,
    D=w^(4a)(1+w^L),  G=D T^3=w^(28a)(1+w^L).

The saturated leading data retain the square and cubic relations

    G=D T^3,  r=D,
    n=(gamma^2/6)D T^2,  q=gamma D T,
    gamma^3=36,

and the exact transport correction is

    K_rho/G=(20 gamma^2 a L/3) w^(L-4a-1).             (6)

Consequently `G | K_rho`, and also

    gcd(G,G')=w^(28a-1) | K_rho.                         (7)

More strongly, by taking `L` sufficiently large, any prescribed fixed power
`gcd(G,G')^M` divides `K_rho`. Nevertheless

    ord_w(T)=8a > 4a=ord_w(D),

so `T` does not divide `D`, and neither does `T*rad(T)`. The resonant prime is
therefore invisible to `G | K_rho`, to the exact gcd invariant, and to every
fixed-power derivative-gcd strengthening of it.

The source chart is primitive because `gcd(L,28a)=1`; with

    x=z^(L+28a),  w=z^(28a)t,

the source deck action `z -> zeta z`, `t -> zeta^L t`,
`zeta^(L+28a)=1` fixes both `x` and `w`. Thus this is source-compatible leading
data, not an arbitrary coefficient specialization. It remains only a leading
hostile control: no full Keller branch, plane descent, or JC2 counterexample
is asserted.

## 4. Scope and falsifier

The invariant (5) is valid under the stated pre-scalar transport hypotheses,
primitive nonconstant `G`, and exact lower-mode subtraction. It does not prove
those hypotheses for unrestricted JC2 data. The family above falsifies the
candidate implication

    non-scalar transport divisibility => T | D

and any repair using only a fixed power of `gcd(G,G')`. A successful extension
must use genuinely new data: the opposite endpoint, higher jets, source
characters, affine divisor regularity, or original-plane membership.

Non-claims: no unrestricted producer theorem, no Keller pair, no polynomial
descent, and no terminal JC2 result.

Replay: `check_non_scalar_sigma_gcd_invariant.py`.

## 5. Two independent Sigma orders repair the factor cut

There is one clean conditional repair of the resonant obstruction. Keep the
same fixed saturated data and suppose that `G | K_rho` is available for two
distinct orders `rho_1` and `rho_2`. At a prime `pi | T`, with

    d = ord_pi(D),  t = ord_pi(T),
    c_rho = (rho-delta)d + (3rho-4delta)t,

the resonance equation `c_rho=0` is affine in rho with nonzero slope
`d+3t`, because `t>0`. Hence a given `T`-prime is resonant for at most one
Sigma order. At least one of the two orders is nonresonant, and (16) then gives

    ord_pi(K_rho/G) = d-t-1.

The assumed divisibility makes this order nonnegative, so `d >= t+1` at every
prime of `T`. Consequently

    T * rad(T) | D.                                    (21)

This is a family-level transport repair, but it is conditional on producing
two independent `G`-divisible Sigma rows for the same factor data. The current
single-row equations do not provide that premise, and the resonant family in
Section 3 shows why one row cannot be substituted for it.
