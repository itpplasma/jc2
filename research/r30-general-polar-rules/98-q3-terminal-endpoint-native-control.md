# q=3 terminal endpoint route: nodal residual and native control

19 September 2026. **DISCOVER / EXACT-COMPUTATION-SCOPED / OPEN.** This is
an independent source-bridge attempt based on the terminal Newton coefficient
equations. It is not a repetition of the total-degree top-row or advertised
degree-drop argument. It does not edit `PLAN.md`, `docs/proof-graph.yaml`, or
any status field, and it does not construct a Keller pair.

## Frozen packet and exact scope

The frozen base is

```text
9aaaaaff3babbafce695505b21dedd72354a4ef2
```

The directly relevant inputs and SHA-256 digests are:

```text
research/r24-common-prefix/02-terminal-newton-and-controls.md
e68c968812010aea9b282cbf504e5873d404701a31092f2aa1c5491a1625ae6b

research/r24-common-prefix/22-q3-rns-source-bridge-audit.md
82aa7c68e06fdd54fdc6ffefc8a329296a844b3f716e845fa06e51996ff7ebd3

research/r24-common-prefix/25-q3-source-bridge-current-main-obstruction-luna-review.md
adbcd3861df7b001897f70d02ca4eaeff3aa253e16845f696d3948e7c3346f4c

research/r30-general-polar-rules/96-q3-source-face-applicability-audit.md
096e54ccd78e464130302c996169bf5980f02cec75c2e40c20c708a06cd17a02

research/r30-general-polar-rules/97-q3-source-face-applicability-luna-review.md
a4a9ff2effc289022fc168cd57cba2b0d1012a32f1753667336f2097064e376c

research/r30-general-polar-rules/check_q3_terminal_endpoint_native_control.py
a2c8e5b4c9305eabcdf3a0ab0cabedd77f8d291e039cd2c9e2a48ed97e6d7866
```

The source target is the literal q=3, `ell=0`, `r=2` cell with primitive
weights `(u,v)=(2,3)`, hence

```text
delta = 2v-u = 4,       (r,s)=(2,3).
```

The old source-to-chart gap is the implication from this broad passport data
to a maximal-span face, an attained advertised Q scale/corner, a nonzero
direct residual, and a removable constant prefix. The calculation below
proves one conditional target-side consequence after the terminal chart is
already available, and supplies a native obstruction to endpoint-only
closure. It does not prove that the broad passport supplies the chart.

## 1. Terminal determinant and the inhomogeneous endpoint

Use the terminal toric chart

```text
x=t Z,  y=t^(-2) Z^(-1),  Z=1+t^4 W.
```

Its exact coordinate determinant is

```text
det d(x,y)/d(t,W) = t^2/Z.
```

Consequently, for an actual Keller pair, the transformed Jacobian has a
nonzero inhomogeneous leading term of order two:

```text
J_(t,W)(P,Q) = kappa*t^2/Z = c*t^2 + O(t^3),  c != 0.
```

The notation `c` allows for the nonzero scale introduced by the prior face
normalization; only its nonvanishing is used here.

Assume the terminal quadratic-cubic hypotheses already established in the
terminal Newton analysis. A unit-slope affine-in-W normalization of the
quadratic component, followed by legal constant target shears/translations,
gives, through the required jet,

```text
P = W^2 + a(t) + O(t^4),
Q = b3(t) W^3 + b2(t) W^2 + b1(t) W + b0(t) + O(t^4).
```

At the displayed order the full Jacobian, including every lower cross term,
is the polynomial identity

```text
J_(t,W)(P,Q) =
  -2 b3' W^4 - 2 b2' W^3
  + (3 a' b3 - 2 b1') W^2
  + (2 a' b2 - 2 b0') W
  + a' b1.
```

Equating the nonconstant W-coefficients to zero gives

```text
b3 = beta,
b2 = constant,
b1 = b + (3/2) beta a.
```

The constant b2 is removable by the legal target shear `Q -> Q-b2 P`, and a
constant target translation removes b0. The remaining scalar endpoint is

```text
a'( b + (3/2) beta a ) = c*t^2 + O(t^3).             (E)
```

This uses the full coefficient identity; no lower cross term was erased by a
formal tangent argument.

### Conditional nodal implication

Suppose `b=0` and let `a=a_k t^k+...`, with `a_k != 0`. The first possible
endpoint term is then exactly

```text
(3/2) beta*k*a_k^2*t^(2k-1),
```

whose exponent is odd. It cannot equal the required nonzero term of order
two. Thus, under the terminal chart and quadratic-cubic hypotheses,

```text
b != 0,
a(t) = (c/(3b))*t^3 + O(t^4).
```

The surviving target limit is therefore the nodal, rather than cuspidal,
profile

```text
A(W)=W^2,
B(W)=beta W^3+bW,
b != 0.
```

This is a genuine inhomogeneous endpoint implication beyond a homogeneous
top-row calculation. The coefficient `b` here is a terminal target nodal
coefficient. It must not be identified with the source-packet direct row
`lambda=b1+d0`; the latter remains an independent source hypothesis in the
passport packet.

## 2. Exact source-shaped control against endpoint-only closure

The following native polynomials realize the same literal q=3 rectangle,
corner, terminal scale, and nodal endpoint jet:

```text
H = y^2 (x^2 y - 1),
P = H^2 + x^3/3,
Q = H^3 + H + x^3 H/2.
```

Direct exact expansion gives

```text
supp(P) subset [0,4] x [0,6],  [x^4 y^6]P = 1,
supp(Q) subset [0,6] x [0,9],  [x^6 y^9]Q = 1.
```

Writing `z=x^2 y`, the native Jacobian is exactly

```text
J_(x,y)(P,Q) = z (3z-2) (1+x^3/2).                    (C)
```

It is not constant. In fact `grad P(0,0)=0`, so no Q can make this P part
of a Keller pair. This is therefore a hostile control, not a counterexample
to JC2.

Nevertheless, in the same terminal chart `z=1+t^4 W`, one has

```text
P -> W^2,
Q -> W^3+W,
J_(t,W)(P,Q) = t^2 + O(t^3).
```

Thus the control has a maximal-span-looking native face, both northeast
corners, a constant terminal prefix, and the nonzero order-two endpoint
coefficient. Equation (C) shows that all of these finite endpoint data still
do not imply the global constant-Jacobian equations. The missing information
is not a sign or parity correction: it is the full native row system away
from the terminal leading jet.

## 3. Exact checker replay

The new bounded checker is
`research/r30-general-polar-rules/check_q3_terminal_endpoint_native_control.py`.
It verifies the chart determinant, the complete quadratic-cubic coefficient
identity, the odd-order obstruction when `b=0`, the literal support and
corners of the control, (C), the critical point, and the terminal limits.

Command:

```text
python3 research/r30-general-polar-rules/check_q3_terminal_endpoint_native_control.py
```

Observed output:

```text
PASS (delta,r,s)=(4,2,3) terminal chart determinant
PASS inhomogeneous endpoint forces nodal b != 0
PASS native support/corners and endpoint jet for non-Keller control
scope: terminal endpoint implication plus source-shaped control; no bridge
```

`python3 -m py_compile` and `git diff --check` also pass for the new checker.
This is finite exact algebra only; it is not a full repository gate.

## Verdict and first unsupported bridge

**MODE / RESULT:** DISCOVER / conditional endpoint refinement plus exact
source-shaped obstruction. The terminal ODE route gives the scoped implication
`b=0 =>` odd first self-interaction, hence `b != 0` in the inhomogeneous
`delta=4` endpoint. It does not close the q=3 source bridge.

**FIRST BAD BRIDGE:**

```text
literal q=3, ell=0, r=2 passport source
  => terminal maximal-span face and legal chart hypotheses,
     attained advertised Q scale/corner,
     nonzero source direct residual lambda,
     removable constant prefix,
     and full native Keller row compatibility.
```

The first four items are not derived here. In particular, the exact control
shows that even if the face, prefix, corners, and endpoint jet are supplied,
the global equation `J=1` can fail. The broad passport-to-terminal-chart
implication and the source coefficient relation forcing nonzero `lambda`
remain open.

**SURVIVING CONDITIONAL SUFFIX:** once the terminal face/chart, actual scale,
source direct residual, and full Keller hypotheses are supplied, the nodal
coefficient conclusion above may be used in the recorded `(r,s)=(2,3)`
terminal analysis. It does not exclude `[3,3]` or `[3,2,1]` by itself.

**NON-CLAIMS:** no passport-to-face theorem, no advertised-scale theorem, no
prefix-removal theorem, no Keller counterexample, no q=3 closure, and no JC2
conclusion. The displayed control is explicitly non-Keller.

**NEXT DISTINCT ACTION:** prove a source-level implication to the terminal
chart or derive an independent native coefficient restriction that survives
the control (C), while retaining all lower rows and collision/degree-drop
strata. Endpoint parity alone is insufficient.
