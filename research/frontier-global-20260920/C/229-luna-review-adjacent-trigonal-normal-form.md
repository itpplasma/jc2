# Independent review: adjacent trigonal cusp normal form

Date: 2026-09-21.  Scope: only the degree `(3,3m+2)` normal form and lawful
target transport.  Canonical residual-node enumeration and C218's source
adapter are not reviewed here.  No repository or Git state was changed.

## Frozen inputs

* Candidate `/home/ert/proj/jc2-scratch.WuqWEE/codex-adjacent-trigonal-
  normal-form.md`, SHA-256
  `6c51d85304df5b66c65eeac1147c248c657241cb475ca1541292c6d62f54955d`.
* C214 balanced normal-form source,
  `research/frontier-global-20260920/C/214-balanced-trigonal-normal-form.md`,
  SHA-256 `4ca6e5c25f3a243cb3bca9bfe6e9400cd346ccf208354a2817e75ebd8bf39fc8`.
* C215 review of the fixed-`p` local-D argument,
  `.../C/215-luna-review-balanced-trigonal-normal-form.md`, SHA-256
  `b3921e2f6f3aee12ca7254872c37f736518718c7baee3701f8839496b0dc1853`.

## Verdict

**VERDICT: PASS, scoped to the stated complex normal form and polynomial target
transport.**  The adjacent cusp order changes only the final local exponent:
the `A_(2m)` branch lowers to odd exponent one after `D^m`, while the
`A_(2m+2)` branch lowers to odd exponent three.  This is exactly enough to
force the final quadratic to have its critical point at `t=1`.

No unsupported bridge remains in this scope.  The C218 paragraph is correctly
conditional; applying its real theorem to a complex member would separately
require a real form preserved by the parameter/target changes.

## Normalization and first coordinate

Let `A=C[p_0,q_0]` inside `C[t]`.  The parameter `t` is integral over
`C[p_0]` (use the monic equation obtained from `p_0(X)-p_0(t)`), hence
`C[t]` is finite over `A`.  The field degree of the parametrization divides
both `deg p_0=3` and `deg q_0=3m+2`; their gcd is one, so the map is
birational and `A^1` is the normalization of the image.

At a unibranch singular image point the normalization differential vanishes.
The two distinct parameters therefore give two distinct roots of the
quadratic `p_0'`, which are simple and exhaustive.  An affine parameter change
sends them to `0,1`; an affine first-target change then gives

    p=t^3/3-t^2/2,       p'=t(t-1).

The second coordinate remains a polynomial of degree `3m+2`.  These changes
are invertible and do not use an injectivity claim stronger than birationality.

## Fixed-`p` local exponents and polynomial division

At either critical parameter choose the analytic coordinate `w` with
`p-p(c)=w^2`.  The fixed-`p` `A_(2r)` branch calculation reviewed in C215
gives

    q(w)=E(w^2)+w^(2r+1)U(w^2),   U(0) != 0.

Thus at `0` the first odd exponent is `2m+1`, and at `1` it is `2m+3`.
Since

    D=(1/p')d/dt=(1/(2w))d/dw,

one application preserves the even part and lowers the first odd exponent by
two, with nonzero leading coefficient.  For every `j<m`, both first odd
exponents of `D^j q` are at least three.  Hence its `t`-derivative vanishes
at `0` and `1`; since `p'=t(t-1)` is squarefree, that derivative is divisible
by `p'`.  Induction proves `D^j q` is polynomial for `j<=m`.

Each division lowers degree by exactly three.  Therefore

    R=D^m q

is a genuine quadratic with nonzero leading coefficient.  At `t=1` the
remaining odd exponent is exactly three, so `R'(1)=0`.  Consequently

    R=a(t-1)^2+b,       a != 0.

The smaller branch has remaining odd exponent one; no further division at
`j=m` is needed.

## Integration and canonical form

With `Q_0=(t-1)^2` and

    Q_(j+1)(t)=integral_0^t p'(z)Q_j(z) dz,

we have `D Q_(j+1)=Q_j`, so `D^m Q_m=Q_0`.  Thus
`D^m(q-aQ_m)=b`.  Integrating successively using `D f=f'/p'` gives

    q=aQ_m+A(p),       deg A <= m.

At each step the integration constant is a scalar; no unproved rational
kernel assertion is needed.  The triangular target map

    (u,v) -> (u,(v-A(u))/a)

has polynomial inverse `(u,v)->(u,av+A(u))` and constant nonzero Jacobian.
It sends the parametrized image exactly to `(p,Q_m)`.  It is therefore a
lawful polynomial target transport, including postcomposition of a Keller
map: source degree and generic field degree are unchanged, and an affine
nonproper divisor is carried to its exact image under the isomorphism.

## Scope boundary / first gap

The normal-form proof has no first bad bridge under its stated complex
hypotheses.  The following remain explicitly outside this PASS:

1. proving that `(p,Q_m)` has exactly the claimed residual ordinary nodes;
2. proving no additional endpoint preimages or infinity defects;
3. applying the real C218 corridor theorem when the original coefficients or
   normalizing affine changes are not defined over `R`;
4. any Keller-source exclusion beyond lawful target transport.

**REOPENING CONDITION:** require an independent canonical-geometry proof for
the residual singularities and a real-structure adapter before composing with
C218.  This report does not promote either producer.
