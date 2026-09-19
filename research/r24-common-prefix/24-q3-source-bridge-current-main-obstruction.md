# R27 candidate — q=3 source-to-chart bridge obstruction at current main

19 September 2026. **CANDIDATE / NO STATUS PROMOTION.** This note is a
source-faithful handoff for the open `R27_Q3_SOURCE_TO_CHART_BRIDGE` and
`R27_Q3_SUBMERSION_COUPLED` dependencies at main
`6e83060a`. It does not edit `PLAN.md` or `docs/proof-graph.yaml`, and it
does not turn the fixed-cell all-partition synthesis into an arbitrary-source
statement.

## Frontier packet

**TERMINAL CLAIM.** For every literal RNS Keller source in the smallest
`q=3, ell=0, r=2` passport sector, produce legal polynomial source/target
operations reaching the packet-13 chart

```text
(u,v;r)=(2,3;2),  Delta=4,
C(Z)^2 = gamma^2 Z^(-4)(Z-alpha)^2,  gamma*alpha != 0,
Z = alpha + T^4 W,  A(W)=W^2,  lambda != 0.
```

Here `lambda` is the first direct transverse scalar. If the passport
convention builds the direct `m=1` row and its nonzero scalar into the words
`q=3, ell=0`, those are inputs rather than consequences; otherwise they are
separate obligations of the bridge.

**ESTABLISHED INPUTS.** Notes 01--03 establish, at their literal hypotheses,
the maximal-span squarefree-face Laurent-root construction, a common prefix
`Z=h(T)+T^Delta W` with `deg h <= Delta-1`, the transverse recurrence, and the
leakage/self-interaction dichotomy. Note 20/21 prove a legal diagonal
normalization after the displayed face and direct-row hypotheses are already
available. The current all-partition synthesis (notes 56/57) consumes the
literal normalized packet-13 family and explicitly retains the bridge as
open.

**FIRST GAP.** The unsupported implication is

```text
literal q=3, ell=0, r=2 RNS passport source
  => maximal-span square face + normalized corner
     + direct nonzero m=1 row + h(T) constant.
```

Notes 01--03 do not prove this implication. In particular, their common
prefix is not asserted constant, and their leakage equations do not by
themselves force a nonzero order-one scalar. A polynomial approximate root in
the original rectangle is not a legal target shear or a source automorphism.

**FALSIFIER FOR THE BRIDGE.** An exact `J(P,Q)=1` pair with the claimed
literal RNS rectangles and passport data, but with a non-maximal/unspecified
face, `lambda=0`, or some nonzero coefficient of `h(T)-alpha` before any
legal normalization, falsifies the corresponding universal bridge claim.
The control below is deliberately weaker: it falsifies only the inference
from support, face shape, and approximate-root data alone. It is not a Keller
counterexample.

**FORBIDDEN INFERENCES.** The fixed-cell partition table does not construct
the source bridge; diagonal scaling does not remove a nonconstant prefix; a
P-only control does not refute the full Keller equations; and a finite exact
checker does not prove a universal passport reduction.

## 1. What diagonal scaling can and cannot do

Assume the four source-side data needed by packet 13 are already present. Let

```text
C(Z) = gamma (Z-alpha)/Z^2,
sigma = a^2 b = alpha,
mu = (gamma^2 a^4 b^6)^(-1),
nu = (mu*a*b)^(-1),       a,b,alpha,gamma != 0,
```

and set

```text
Ptilde(x,y)=mu P(a*x,b*y),
Qtilde(x,y)=nu Q(a*x,b*y).
```

The map is a legal invertible diagonal source change plus target scaling;
`J(Ptilde,Qtilde)=1`, the rectangles are unchanged, and the P-corner is
one. In the new toric chart,

```text
T=t/(a*b),  Z=alpha*z,
t^8 Ptilde(t*z,t^(-2)z^(-1)) = z^(-4)(z-1)^2 + O(t).
```

Therefore `z=1+t^4 W` has zeroth row `A(W)=W^2`. If the old direct row
is `lambda*T`, then

```text
lambda_tilde = mu*(a*b)^(-1)*lambda,
```

so `lambda != 0` is preserved. This is a valid conditional bridge for the
face and direct-row data; it does not supply them.

Now retain the general prefix allowed by note 02,

```text
h(T)=alpha+h1*T+h2*T^2+h3*T^3,  (Delta=4).
```

The same legal diagonal map sends it to

```text
h_tilde(t)=alpha^(-1) h(t/(a*b))
          =1 + h1/(alpha*a*b) t
              + h2/(alpha*(a*b)^2) t^2
              + h3/(alpha*(a*b)^3) t^3.
```

Every multiplier is finite and nonzero. Thus

```text
h_tilde,k = 0  <=>  h_k = 0,  k=1,2,3.
```

The diagonal family reaches the literal packet-13 chart **if and only if**
the source already has a constant common prefix. It rescales a nonconstant
prefix but cannot annihilate it. Removing `h(T)-alpha` would require a
`T`-dependent recentering of `Z`; since `T=(XY)^(-1)` in the `(1,2)` toric
chart, that recentering is generally rational rather than a legal polynomial
source operation.

## 2. Exact native support control for the prefix

Put

```text
H=y^2(x^2 y-1),
K=H+y+xy,
P_ctrl=K^2+K+x.
```

Then `P_ctrl` is an actual polynomial in the `[0,4] x [0,6]` rectangle with
northeast coefficient one. In the literal toric chart,

```text
T^4 K = C(Z)+T^2 Z^(-1)+T^3,
C(Z)=(Z-1)/Z^2.
```

Consequently the selected root of `T^8 P_ctrl` has finite face root
`Z=1`, but its common root prefix is obtained from

```text
u/(1+u)^2 + T^2/(1+u) + T^3 = 0,
Z=1+u,
```

and begins

```text
h(T)=1-T^2-T^3+O(T^4).
```

The prefix is genuinely nonconstant despite literal support, normalized
corner, and maximal-span square face. `P_ctrl` is P-only and has no claimed
Keller mate; it therefore does not falsify JC2 or the full Keller bridge. Its
precise role is to show that the hypotheses actually used by the source and
normalization notes, absent a new use of `J(P,Q)=1`, cannot justify dropping
the prefix.

The same packet has an independent free-coefficient warning: in the literal
packet-13 reconstruction the direct scalar is

```text
lambda=b1+d0.
```

The rectangle and face equations leave `b1,d0` free. Setting `b1=d0=0`
therefore gives a legal normalized coefficient member with `lambda=0`; it is
outside the nonzero leakage packet, but shows that nonvanishing is not a
consequence of support and face normalization alone.

## 3. Failure criterion and next distinct action

The missing source theorem must prove, from the actual Keller/RNS hypotheses,
the four native facts

```text
(i) maximal-span square face and nonzero finite root;
(ii) legal corner normalization;
(iii) direct m=1, lambda != 0 (unless definitional);
(iv) h1=h2=h3=0, or an explicit polynomial operation removing them.
```

A successful proof of (iv) must be source-faithful: a formal Laurent
recentring or local parameter change is insufficient. Conversely, the next
falsification target is an exact critical-point-free Keller source with the
literal q=3 passport and at least one nonzero `h_k`; its certificate must
include the Jacobian identity, rectangle support, face/root expansion, and
prefix coefficient. Until one of these two events occurs, the fixed-cell
all-partition exclusions remain conditional consumers only.

## Checks and evidence

At current main `6e83060a`, the following bounded exact checks passed:

```text
python3 research/r24-common-prefix/review_20260919_sonnet_q3_normalization_bridge.py
  ALL CHECKS PASS
python3 research/r24-common-prefix/check_global_prefix.py
  PASS: 660/660 exact checks
python3 research/r24-common-prefix/check_terminal_newton.py
  PASS: 78/78 exact checks
python3 research/r24-common-prefix/check_terminal_self_interaction.py
  8/8 PASS
python3 research/r24-common-prefix/check_q3_arbitrary_depth_shadow.py
  status PASS, assertions 39
```

The first checker independently verifies the diagonal formulas and the
if-and-only-if prefix transformation law. `check_global_prefix.py` verifies
the native control's support and root recurrence. The terminal checks are
context controls for the inherited leakage boundary, not a source bridge.
All are finite exact computations; none proves the universal RNS-to-chart
implication.

## Candidate verdict

**MODE / RESULT:** FALSIFY + REPAIR / exact obstruction to the diagonal-only
bridge; the full source-to-chart theorem remains open.

**SURVIVING CONDITIONAL SUFFIX:** Once (i)--(iv), `lambda!=0`, root
separation, submersion/reduced-fiber hypotheses, and the fixed 24-unit budget
are supplied, the reviewed packet-13 all-partition synthesis applies at its
literal scope.

**NON-CLAIMS:** no source-to-chart theorem, no q=3 all-passport result, no
collision or leakage-zero closure, no `r>2`/`ell=1` result, no polynomial
inverse, and no unrestricted JC2 conclusion.

**NEXT ACTION:** seek either a source-faithful proof of `h1=h2=h3=0` (or an
explicit legal polynomial replacement for the chart) from the full Keller
equations, or an exact critical-free q=3 passport witness with nonconstant
prefix. Fresh independent Luna Max review is required before any promotion.
