# Luna Max review — primitive retained-prefix general formula

19 September 2026. **PASS WITH SCOPE.** This is an independent audit of the
untracked candidate `80-primitive-retained-prefix-general-formula.md` and its
checker. It does not edit `PLAN.md`, `docs/proof-graph.yaml`, or any
authoritative status.

## Frozen packet

The reviewed main is

```text
6ace4da3d9b47b532adf9c424e345157005c5a91
```

The exact reviewed input hashes are

```text
c88f016cb75d7966cbb018a3ccafbc3f822c4417f60aeafd99f7583fccb0ebc8  80-primitive-retained-prefix-general-formula.md
85e5da040787b85c57044d4b811eeb43240b3fe59d2695322fd021cdf2e901e5  check_primitive_retained_prefix_general.py
```

## Replay

```text
python3 research/r30-general-polar-rules/check_primitive_retained_prefix_general.py
PASS primitive canonical retained-prefix general formula
symbolic six-parameter cell: {'kernel_dimension': 6, 'primary_order': 9,
 'leading_coefficient': -4, 'next_coefficient': -8*q1}
scope: primitive literal canonical kernel; source/Keller bridge OPEN
```

The five fresh exact controls return orders `7, 26, 219, 134, 34` with the
claimed leading coefficients; the checker also replays the full moment and
divisibility certificate and the six-parameter cell.

## Kernel and strict-edge audit

For weight `e=b i-a j`, primitivity gives the progression
`(i,j)=(i0+a*l,j0+b*l)`. A raw monomial substitutes as

```text
t^e Y^j0 (Y^b)^l,       Y=1+t^(a*k)w.
```

Thus the complete weight group is `t^e Y^j0 B_e(Y^b)`. The row with index
`(e+a*k*h,h)` is the degree-`h` binomial moment in `l`; after removing the
unit `Y^j0` and using the local coordinate `Z=Y^b`, the moments are exactly
the condition `(Z-1)^(H+1) | B_e(Z)`, where
`H=floor((b-e)/(a*k))`. The candidate correctly handles short lines: if the
nominal H reaches the number of line points minus one, the first full binomial
Vandermonde block kills the entire line before any absent high-h rows are
invoked.

For a surviving line, put `m=H+1` and `n=a*k*r+e`. Lines with
`e<=b-a*k*r` are killed. For the other lines,
`e>b-a*k*m`, hence

```text
n > a*k*(r-m)+b >= (a*k*r+b)*(r-m)/r.
```

For `e>b`, directly `n>=a*k*r+b+1`. Therefore every deformation term is
strictly above the Newton edge joining `S^r` and `t^E U`, with
`E=a*k*r+b`. This establishes the strict inequality used later, including
the `a*k<=b` boundary; it is not a genericity assertion.

The corner group is killed, so the top coefficient remains one and the polar
degrees stay `M-1` and `M`.

## All-root recurrence audit

In the cover `sigma=t^a, X=t^(a+b)U`, the candidate's chain rule gives

```text
Phi=t^L f,
F=t^(L-a-b) f_U,
G=t^L/a * g0,
g0=a*r*k*f-t*f_t+b*U*f_U.
```

At `t=0`, `f_U=a*r*U^(a-1)(U^a-1)^(r-1)`. Its roots split into the
`a-1`-fold cluster at zero and `a` root-of-unity clusters of degree `r-1`;
the unit leading coefficient excludes a root at infinity. At zero,
`g0=a*r*k*(-1)^r` is a unit.

For a root-of-unity cluster, the kernel divisibility supplies
`f=S^r+t^E U+Delta_hat` with each deformation term strictly above the edge.
If a polar branch has `lambda=ord_t(S)<E/r`, the base derivative in `f_U` is
the unique lowest term. Equality `lambda=E/r` is also impossible for the
same reason, so every branch has `lambda>E/r`. Consequently
`f=t^E U+higher` and on `f_U=0`

```text
g0=(a*r*k-E)t^E U+higher = -b*t^E U+ higher.
```

Weierstrass preparation supplies all `r-1` roots in each cluster with
multiplicity; the degree count shows that no branch is omitted. This is an
all-root norm argument, not a single-branch sample, and collisions do not
require discriminant division.

## Resultant scaling and coefficient

The degree-aware change of variable gives exactly

```text
Res_X(F,G)(t^a)
 = a^(-(M-1))*t^((a+b)M(M-1))*Res_U(f_U,g0).
```

The norm order is `a*(r-1)*(a*k*r+b)`, so division by `a` yields
`M*(D-k-1)-b`. The sparse norm coefficient before conversion is

```text
M^M * (a*r*k*(-1)^r)^(a-1)
  * product_(zeta^a=1)(-b*zeta)^(r-1).
```

After the factor `a^(-(M-1))`, this is precisely the candidate's

```text
(-1)^(M^2-1) r^(M-1) M^a b^(a(r-1)) k^(a-1).
```

Since `M^2-1` and `M-1` have the same parity, this is also the canonical
coefficient from the companion mechanism, rewritten using `M=ar` and with
the fixed sparse coefficient of `x` equal to one.

## Scope comparison and verdict

This candidate is a narrower, largely redundant presentation of the
canonical primitive theorem: it fixes the `x` coefficient to one, assumes
the primitive literal kernel, and proves the same order/leading coefficient
through explicit moment lines and a Newton-edge recurrence. It does not
extend the theorem to nonzero arbitrary lambda, translated/nonconstant
prefixes, nonprimitive one-chart kernels, opposite polar contributions, or
actual RNS/Keller sources. The nonprimitive `(2,2,2,2)` failure remains
outside its hypotheses.

```text
VERDICT: PASS WITH SCOPE
REVIEWED SCOPE: moment/divisibility kernel; short-line rank handling; strict
  Newton-edge inequality; all polar root clusters and multiplicities;
  resultant scaling; and the leading coefficient.
FIRST BAD BRIDGE: none inside the stated primitive canonical-kernel theorem.
CONDITIONAL SUFFIX: the displayed order and coefficient are valid for every
  Delta in the literal primitive kernel with the fixed sparse x coefficient.
OPEN NEXT BRIDGE: arbitrary RNS/Keller source => this canonical kernel, and
  translated-prefix/source-mate applicability. The candidate does not supply
  that bridge.
NON-CLAIMS: no source/Keller theorem, no translated-prefix theorem, no
opposite-face budget, no global submersion, and no JC2 conclusion.
```
No mathematical repair was required. The candidate's explicit P-only and
canonical-kernel scope is accurate and should remain attached to the formula.
