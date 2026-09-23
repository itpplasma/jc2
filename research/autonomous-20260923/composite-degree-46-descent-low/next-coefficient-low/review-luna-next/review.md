# Independent Luna review: next approximate-root coefficient

**Verdict: INDEPENDENT-PASS-WITH-SCOPE, conditional on the corrected first-coefficient theorem.** Assuming that dependency, whose fresh review is separate and still pending, the stated original-plane Keller hypotheses imply

```text
rad(alpha) | 4p6 - (p7/alpha)^2.
```

At every root of `alpha` of multiplicity `e`, the proof gives
`ord(t2) >= 1-e`. If `alpha` is squarefree, this proves the full
divisibility by `alpha` and polynomiality of `t2`. For repeated roots,
the stronger divisibility is not proved. No inversion, target-ring
integrality, or source exclusion follows.

**First bad bridge: none found within the stated dependency.** The argument
correctly separates the `mu<=0` section case from the positive-pole-face
case and does not differentiate Puiseux-regular quantities in the first
case. The remaining dependency is the fresh review of
`corrected-first-coefficient.md`; this review does not certify that proof.

## Frozen inputs

- Base `53cf1978c801f8b4d43b9276d4b0f0bab1cd9a12` matches checkout `HEAD`.
- `next-coefficient.md` SHA-256 is
  `10a248bdc9fc9ac4c80231c0f7e31a95efae8ad1f5893de5e9c05179f9e70e58`.
- `next-coefficient.patch` SHA-256 is
  `4c6642ff576ef3455f67dbc98003247368c6e9df051a6474c1d12329c9915aef`.
- The proof is explicitly conditional on the corrected first-coefficient
  case split. The earlier first-coefficient reviews do not certify that
  corrected split.

## Independent reconstruction

The polynomial
`T(v)=v^4+(p2/2)v^2+(p3/2)v+p4/2-p2^2/8` is the monic quartic
approximate root of the depressed monic `P`. Under the field substitution
`v=a u+b`, the polynomial part at infinity is preserved: substituting an
affine polynomial in `u` with nonzero field leading coefficient into a
strictly negative Laurent power of `v` leaves only strictly negative
degrees in `u`. Its `u^2` coefficient is therefore the displayed
`t2=(4p6-(p7/alpha)^2)/(8alpha)` in `C(f)`. This is a field calculation;
it does not assert that `v` is an original polynomial coordinate.

At `x=f-r`, put `eta=e/4` and let `mu` be the maximum pole weight of the
depressed coefficients. When `mu<=0`, the cited corrected section
argument gives `ord(b)>=0`. The coefficients of `T`, along with `a` and
`b`, are then Puiseux-regular, so substitution makes the `u^2`
coefficient regular. This case uses no derivative regularity.

For `mu>0`, take `W=x^mu v`, and let `h` be the depressed monic quartic
from the square leading face. Its root at the original section has
multiplicity `ell` in `{1,2,3}` and the coefficient-pole estimate gives
`mu<=ell*eta/(4-ell)`. The leading weighted part of `T` is
`x^(-4mu) h(W)`. Expanding at `W=x^mu b+x^mu a u`, the quadratic
coefficient of this part has order at least

```text
-4mu + 2mu + 2eta = 2eta-2mu,
```

with equality coefficient proportional to `a_lead^2 h''(b0)/2`.
Every lower-weight contribution has strictly larger order; the bound
`ord(b)>=-mu` ensures that substituting the section value does not
promote one of those terms. For `ell<=2`, `mu<=eta` makes this bound
nonnegative. For `ell=3`, `mu<=3eta` makes it at least `-e`. If
`mu<3eta`, it is strictly greater than `-e`; if `mu=3eta`, then
`h''(b0)=0` because `b0` is a triple root, so the equality-order term
vanishes and again `ord(t2)>-e`. Since `t2` is rational in `f`, its
valuation is integral and this strict inequality gives
`ord(t2)>=1-e`. Multiplication by `8alpha` yields `ord(N)>=1`.

The numerator `N` is a polynomial because `p6` and `t=p7/alpha` are
polynomial under the corrected first-coefficient theorem. Applying the
local estimate at each distinct root of `alpha` proves
`rad(alpha)|N`. For squarefree `alpha`, it differs from `rad(alpha)` only
by a nonzero constant, so `alpha|N` as claimed.

## Sharp family and boundary

For `P_e=(f^e u^4+4u^3)^2+f u^6+u`, direct expansion gives

```text
P_e=f^(2e)u^8+8f^e u^7+(16+f)u^6+u.
```

Indeed, expanding the square gives
`f^(2e)u^8 + 8f^e u^7 + 16u^6`; adding `f u^6+u` gives that
polynomial. Hence `alpha=f^e`,
`p7/alpha=8`, `p6=16+f`, and `N=4(16+f)-64=4f`.
Consequently
`t2=N/(8alpha)=1/(2 f^(e-1))`, with valuation `1-e`. This verifies
both the radical divisibility and sharpness of the repeated-root bound,
while showing that full `alpha` divisibility cannot be inferred from
that bound alone. The source's derivative identity is correct:
`P_f(0,u)=u^6` for `e>=2`; separately, `P(0,u)=16u^6+u` and
`P_u(0,u)=96u^5+1`. In particular, `P_f(0,u)` and `P_u(0,u)` have no
common zero, since `P_f(0,u)=0` forces `u=0`, where `P_u(0,0)=1`.
The face
`h=(W-1)^3(W+3)` is depressed, has the required triple root at `1`, and
gives `mu=3e/4`, the equality case. These are exact polynomial
identities for all integers `e>=2`.

This is only a P-only control: no `Q` with constant nonzero Jacobian is
given. It therefore delimits the local inference, not the Keller theorem.
The argument remains on the stated two-variable carrier and makes no
claim for the three-dimensional normalization control. Its consumer is
the radical divisibility result and, in the squarefree case, full next
coefficient divisibility. Repeated-root full divisibility, further
approximate-root coefficients, membership in `C[P,Q]`, and JC2 remain
open.
