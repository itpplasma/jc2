# D0 checkpoint 6: the reflection-odd asymmetric repair still has a critical point

20 September 2026. **AUTHOR-PROOF; fresh independent Luna review required.**
This is a scoped continuation of `D0/03-rational-time-and-asymmetric-repair.md`.
The live base read for this packet is `33a38cdb`; the source packet and the
checker hash are recorded at integration time.
It closes the displayed reflection-odd constructor, not the remaining Poisson
or RNS class. No polynomial Keller counterexample or unrestricted JC2 result
is claimed.

## 1. Exact constructor and claim

Work in

    B_2 = C[q,w,r]/(q^2 r-T),       T=w(w-1).

For integers `b>=2` and nonzero `lambda,mu,sigma`, consider the literal
three-layer element

    F = q^8 r^6 + lambda*r + mu*q^b + sigma*(2*w-1)
      = q^(-4)T^6 + lambda*q^(-2)T + mu*q^b + sigma*(2*w-1).

The reflection-odd term is the proposed repair of the reflection-curve
obstruction in D0/03. The exact critical equations on `q*T != 0` are

    f_b(q,T) = 4*T^6 + 2*lambda*T*q^2 - b*mu*q^(b+4) = 0,
    g(q,T) = (4*T+1)*(6*T^5 + lambda*q^2)^2
             - 4*sigma^2*q^8 = 0.                         (1)

**Theorem RO.** For every `b>=2` and every nonzero
`lambda,mu,sigma`, (1) has a solution with `q*T != 0`. Consequently `F`
has an actual critical point in the smooth chart of `B_2`, and every native
polynomial pullback of `F` has a critical point. In particular no polynomial
mate with nonzero constant bracket exists, whether or not the mate descends to
`B_2`.

The derivation of (1), including the converse from a solution with `q*T!=0`
to a critical point, is the exact calculation in D0/03 Section 6. This note
only supplies the missing all-`b` existence argument.

## 2. No solution is lost at the forbidden boundary

If `q=0`, then `f_b=4*T^6`, so a common zero also has `T=0`.
If `T=0`, then `f_b=-b*mu*q^(b+4)`, so a common zero also has `q=0`.
Thus every common zero outside the origin automatically satisfies `q*T!=0`.

Homogenize `f_b` to degree

    d_b = max(6,b+4)

in projective coordinates `[q:T:Z]`:

    f_b^h = 4*T^6*Z^(d_b-6)
            +2*lambda*T*q^2*Z^(d_b-3)
            -b*mu*q^(b+4)*Z^(d_b-b-4),

and homogenize `g` to degree eleven:

    g^h = (4*T+Z)*(6*T^5+lambda*q^2*Z^3)^2
          -4*sigma^2*q^8*Z^3.                            (2)

At `Z=0`, `g^h=144*T^11`; hence a common point at infinity would have
`T=0`, where `f_b^h=-b*mu*q^(b+4)` is nonzero. There is no common point at
infinity. On `q=0`, the only projective common point is `[0:0:1]`: indeed
`f_b^h=4*T^6 Z^(d_b-6)` and
`g^h=36*T^10(4*T+Z)`. Therefore every intersection other than the origin is
an affine point with `q*T!=0`.

If `f_b` and `g` share a projective component, that component cannot be
contained in `q=0` or `T=0` by the two displayed specializations. Its generic
point already gives a legal solution. It remains to treat the no-common-
component case.

## 3. Exact local intersection multiplicity at the origin

Use `q` as a local parameter and Newton--Puiseux-expand the six roots of
`f_b(q,T)` at `q=0`. Five roots have

    T = c*q^(2/5) + higher terms,
    4*c^5 + 2*lambda = 0,                              (3)

because the edge joining `4*T^6` and `2*lambda*T*q^2` is separated from the
`q^(b+4)` term. The fifth-edge roots are simple because `lambda != 0`. The
remaining root has

    T = (b*mu/(2*lambda))*q^(b+2) + higher terms.         (4)

For every one of the five roots in (3), `T^5` has order two and

    6*T^5 + lambda*q^2 = -2*lambda*q^2 + higher terms,

so `g(q,T)` has exact `q`-order four. For the root (4), `T^5` has order
`5(b+2)>2`, so the same conclusion follows from
`6*T^5+lambda*q^2 = lambda*q^2 + higher terms`. Thus, in the Puiseux
factorization of `f_b`, every root contributes exactly four to the resultant:

    ord_q Res_T(f_b,g) = 5*4+4 = 24.                   (5)

This computation is insensitive to the nonzero values of
`lambda,mu,sigma`; the leading coefficients displayed above cannot vanish.

In the no-common-component case, Bezout gives total projective intersection
number `11*d_b`. The origin is the only point above `q=0`, and (5) is its
local intersection multiplicity. There are no points at infinity. Since

    11*d_b - 24 >= 42 > 0,

there is another affine common zero. By Section 2 it has `q*T!=0`, proving
Theorem RO.

This is an all-parameter argument. The checker below is only an exact replay
of the resultant order and the residual nonconstant factor for small `b`; it
is not used as a substitute for the Puiseux/Bezout proof.

## 4. Native consequence and boundary

For a legal solution of (1), the exact reconstruction in D0/03 gives
`w=(1+sqrt(1+4*T))/2`, `r=T/q^2`, and a nonzero decoder value `D` with
`D^2=w`, followed by `x=q/D` and
`y=(D-1)D^2/q^2`. Since `T!=0`, neither `w` nor `w-1` is zero. The decoder
chain rule transfers `dF=0` to the native polynomial pullback. Hence no native
polynomial mate can have nonzero constant Jacobian.

The first unsupported implication remains the same: an arbitrary minimal
RNS/JC2 source has not been shown to reduce to this asymmetric three-layer
chart. The theorem does not cover two negative plus one positive layer in
general, other than this exact `B_2` profile, nor arbitrary rational mates in
the absence of the separate D0/03 trace argument. It is a constructor closure
and a reusable projective-intersection pattern, not a B0 or JC2 closure.

## 5. Exact replay

Run:

    python3 research/frontier-parallel-20260920/D0/check_reflection_odd_asymmetric.py

The script sets `lambda=mu=sigma=1`, computes the exact resultant for
`b=2,3,4,5`, verifies `q^24` is the exact origin factor, and verifies that
the remaining factor is nonconstant. The all-parameter proof above is the
load-bearing statement; these are finite controls only.
