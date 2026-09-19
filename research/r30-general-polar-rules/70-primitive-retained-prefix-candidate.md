# Primitive retained-prefix primary order — bounded candidate

19 September 2026. **EXACT-COMPUTATION-SCOPED; candidate only.** Companion
checker: `check_primitive_retained_prefix.py`.

This note starts from the literal low-jet kernel in note 64 and separates the
canonical toric slice from translated-prefix slices. It makes no
source-to-chart, Keller, or JC2 claim.

## Candidate and base-cover bookkeeping

For positive `a,b,k` and `r>=2`, put

```text
M=a*r,  N=(k+b)*r,  D=M+N,
P_*=y^(k*r)*(x^a*y^b-1)^r+x.
```

In the rectangle `0<=i<=M`, `0<=j<=N`, use the exact canonical jet map

```text
T(R)(t,w)=R(t^b,t^(-a)+t^(a*(k-1))*w)
```

and let `K` be the kernel of every `(t^e*w^h)` row with `e<=b`, as in note
64. The bounded candidate is

```text
gcd(a,b)=1,  Delta in K,  [x^M*y^N]P=1:
    I_primary(P;[0:1:0]) = M*(D-k-1)-b,                 (C)
```

provided the displayed projective polar degrees remain `(M-1,M)` and the
retained residual is nonzero. This is a candidate, not a uniform theorem.

The only base-cover correction needed to compare the jet parameter with the
projective coordinate is explicit. If `g=gcd(a,b)`, `abar=a/g`, `bbar=b/g`,
and `s=t^g`, then

```text
(t^b,t^(-a)+t^(a*(k-1))*w)
 = (s^bbar,s^(-abar)+s^(abar*(k-1))*w).
```

At the projective branch `sigma=t^a=s^abar`. Therefore, for any projective
resultant `R(sigma)`,

```text
ord_t R(t^a) = a*ord_sigma R,
ord_s R(s^abar) = abar*ord_sigma R,
ord_t = g*ord_s.                                    (BC)
```

Thus one divides a pulled-back jet valuation by `a` (or by `abar` on the
primitive base) to recover the projective order. There is no extra factor in
`(C)` when `g=1`. A translated prefix with powers not divisible by `g` need
not factor through this base cover at all.

For the undeformed sparse seed, the candidate value is not guessed: the
normalized projective chart is

```text
Phi=(X^a-sigma^(a+b))^r+X*sigma^(D-1).
```

Its two polar factors reduce to the factors in note 09, and their exact
resultant valuations add to `M*(D-k-1)-b`. The proposed repair is therefore
to retain this sparse value on the primitive canonical kernel; the new
content here is only the bounded full-kernel replay below. The nonprimitive
member and the translated slice show why this extension cannot be inferred
from the sparse calculation alone.

## Canonical full-kernel controls

The checker constructs one specialization using every nullspace basis vector
of `K` with a nonzero exact coefficient, verifies the retained rows by direct
substitution, and computes the exact `X`-resultant of

```text
Phi(sigma,X)=sigma^D P(X/sigma,1/sigma),
F=Phi_X,
G=D*Phi-sigma*Phi_sigma-X*Phi_X.
```

The outputs are:

```text
(a,b,k,r)       dim K   nonzero Delta terms   I_primary   formula
(2,1,2,2)          12          20                 27          27
(2,1,2,3)          27          45                 71          71
(2,1,2,4)          48          80                135         135
(3,2,2,2)          22          32                 64          64
(2,9,10,2)         64         104                115         115
```

The canonical chart has exactly `b^r*w^r+t^b` among terms of exponent
`e<=b` in every row of this table. All five specializations have stable
polar degrees and gcd one for both affine gradients and the two projective
polars. These are independent exact controls, not a proof that all primitive
kernel members satisfy `(C)`.

## Why the nonprimitive obstruction is not only a parameter error

The note-64 member at `(a,b,k,r)=(2,2,2,2)` has projective order `32`, while
the old expression gives `34`. Its canonical jet is a pullback through
`s=t^2`; the checker verifies `ord_t=64`, `ord_s=32`, and hence recovers the
projective order by `(BC)`. The base-cover conversion explains how to read a
jet valuation, but it does not repair the order mismatch: the complete
nonprimitive kernel deformation genuinely changes `34` to `32`. This is why
the primitive restriction in `(C)` is a falsifier-driven repair candidate,
not a claimed all-positive-parameter formula.

## Translated prefix is a different coefficient slice

For the q=3 control from notes 58--60,

```text
P=x^4*(y^6+1)-2*x^3*y^4-2*x^2*y^5+x*(2*y^3+2)+y^4+y,
```

the translated graph `y=t^(-2)+t+t^2*w` has retained prefix
`w^2+t+O(t^2)` with no negative powers; its primary projective polar order is
`27`. On the canonical graph
`y=t^(-2)+t^2*w`, the same polynomial instead has leakage
`t^(-2)-2*w*t^(-1)+...`, so it is not in the canonical kernel. Consequently
the five canonical controls do not test this translated family, and the
translated q=3 control does not certify the primitive canonical candidate.
Any theorem combining the two slices needs a separate affine jet map and a
new degree/rank analysis. The checker records only this explicit control.

## Status and replay

```text
python3 research/r30-general-polar-rules/check_primitive_retained_prefix.py
```

The primitive uniform statement, arbitrary translated-prefix extension,
source/Keller applicability, and any uniform-primary-27 statement remain
**OPEN**. A fresh independent Luna review is required before promoting `(C)`
as a load-bearing input.
