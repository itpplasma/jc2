# R27 q=3 source-to-chart bridge audit

19 September 2026. **AUTHOR-PROOF / OPEN candidate; bounded repair only.**
This note audits the first unsupported implication behind
`R27_Q3_SMALLEST_POLAR_BUDGET`. It does not edit `PLAN.md`,
`docs/proof-graph.yaml`, the route ledger, or any status field.

## Frozen packet and exact scope

The audit was run from main commit

```text
487014800e3b27c5afc04bff05a3b4a8efaeba83
```

The loaded notes/checkers and SHA-256 digests were:

```text
01-global-polynomial-prefix.md             64c351aa8b245feac6bf38e5e731d507a479d1b45f1c590658adb19fe045cd4b
02-terminal-newton-and-controls.md         e68c968812010aea9b282cbf504e5873d404701a31092f2aa1c5491a1625ae6b
02-terminal-transverse-dichotomy.md        e1dfdd31110482b21de01ae5b90ff6057dc5c2618ffe54e1dfd3a2c5f695dfa0
03-terminal-self-interaction-and-resonance.md
                                             3ef78a4b44be842cbc0ac28b74fdadb71d87df72a13c6deb2d2e60ff1433b4d7
13-q3-smallest-source-polar-budget.md      1a969cc39a047430d1649a533f6774cde43f5b34105a2d813d23a9fd235240c4
19-q3-smallest-polar-budget-luna-review.md 457a9960daec57538fd73defe606d627d9efbb96cba81d727b300688448877f9
20-q3-normalization-bridge-review.md       8a2d4fcbfc0dd0fe74cda0fcee0aab7393fbb2667135144c7630bbd6c9dfac24
21-q3-normalization-bridge-luna-review.md  1e97e95581251f10e8ef57887d430561357ac023c9ac9b51e7f765f2a03c1381
check_global_prefix.py                     c2ecc972cd19d0954402b45896e1b68253bdd2c89c62139e36705595c3715fda
check_terminal_newton.py                   1af2b0b57360cb3552829c94b08c0dbfbe3c5407796e7ca5f33513f0575c4320
check_terminal_self_interaction.py         26eb63805e084a7e18fda6a68a5bcfa23e4109c5c5d30eff305de0fd277e9567
check_q3_smallest_polar_budget.py          a0e42faf470b2be9e22cf012527bc5b6d86193f9139b6a69f5d0ecf90cdb36d0
```

The question is only whether the literal q=3, ell=0, r=2 RNS source
hypotheses used by notes 01--03 construct all hypotheses needed by note 20:

```text
C(Z)^2 = Z^(-4)(Z-alpha)^2,  alpha != 0;
P-corner normalized and nonzero;
the direct m=1 row with nonzero scalar;
and h(T) constant, so Z=alpha+T^4 W is a legal terminal chart.
```

No claim about an unrestricted Keller counterexample is made here.

## First unsupported implication

Notes 01 and 02 do not derive the displayed face from an arbitrary passport
source. They explicitly start with a **maximal-span squarefree face** (note 01,
lines 7--15), and note 02 retains that assumption while writing the common
prefix as

```text
Z=h(T)+T^Delta W,   deg h <= Delta-1.
```

Note 03 studies the resulting terminal equations. Its corrected theorem only
constrains a first leakage row by

```text
2m-1 <= Delta-2
```

and, in the even-Delta homogeneous case, gives a resonance divisibility
condition. It does not prove m=1, a nonzero m=1 scalar, or polynomial removal
of h. Note 20's independent review states the same boundary explicitly:
notes 01--03 do not certify the maximal face, normalized corner, direct m=1
row, or removal of a nonconstant prefix.

Thus the first unsupported bridge is

```text
every literal RNS (q=3, ell=0, r=2) passport source
  => maximal face + normalized corner + lambda != 0 + constant prefix.
```

The normalized packet-13 calculation is a conditional consumer of these
hypotheses, not a proof of them.

## Bounded legal repair once the face is supplied

There is a precise sublemma, weaker than the missing source reduction. Assume
the literal (2,3;2) rectangle and

```text
C(Z)^2 = gamma^2 Z^(-4)(Z-alpha)^2,
gamma*alpha != 0,
```

and let the first direct terminal scalar be nonzero. For `a,b != 0`, set

```text
sigma = a^2 b = alpha,
mu = (gamma^2 a^4 b^6)^(-1),
nu = (mu*a*b)^(-1).
```

For

```text
Ptilde(x,y) = mu P(a x,b y),
Qtilde(x,y) = nu Q(a x,b y),
```

the chain rule preserves `J=1`, and the P-corner is one. In the new toric
chart, `T=t/(ab)` and `Z=alpha z`; hence

```text
t^8 Ptilde(t z,t^(-2)z^(-1))
  = z^(-4)(z-1)^2 + O(t).
```

The direct chart `z=1+t^4 W` therefore has zeroth row `A(W)=W^2`. If the old
direct scalar is `lambda*T`, the new one is

```text
lambdatilde = mu*(a*b)^(-1)*lambda,
```

so nonvanishing is preserved. This extends note 20's formula to an
unnormalized P-corner; it still assumes the face and direct row.

The same calculation proves that diagonal scaling cannot remove the prefix.
If the old roots have

```text
Z=h(T)+T^4 W_old,
```

then the new prefix is

```text
hnew(t) = alpha^(-1) h(t/(a*b)).
```

If `h(T)=alpha+c T^k+...` with `c != 0`, then
`hnew(t)=1+c*alpha^(-1)*(a*b)^(-k)t^k+...`; it is still nonconstant. A
recentring would require `Z -> Z-(h(T)-alpha)`. Since
`T=(XY)^(-1)` in the `(1,2)` chart, this is generally a rational, not a
polynomial, source-coordinate operation.

## Exact native control for the prefix obstruction

The existing global-prefix checker contains an exact polynomial control. Put

```text
H = y^2(x^2 y-1),
K = H+y+xy = x^2 y^3+xy-y^2+y,
Pctrl = K^2+K+x.
```

`Pctrl` lies in `[0,4] x [0,6]`, has northeast coefficient one, and in
`x=T Z`, `y=T^(-2)Z^(-1)` one has exactly

```text
T^4 K = C(Z)+T^2 Z^(-1)+T^3,
C(Z)=(Z-1)/Z^2.
```

The selected root of `T^8 Pctrl` consequently begins

```text
L(T,Z)=C(Z)+T^2 Z^(-1)+T^3+O(T^4).
```

The fibre parameter first enters at order `T^8`, so the common finite root
prefix is obtained from `L(T,h(T))=0`. At `Z=1+u`, the first two equations are

```text
u/(1+u)^2 + T^2/(1+u) + T^3 = 0,
```

and give

```text
h(T)=1-T^2-T^3+O(T^4),
```

which is genuinely nonconstant. This is an exact native polynomial control;
the 660/660 checker replay verifies its root recurrence and support bounds.
It is deliberately **not** a Keller pair (`Pctrl` is the P-only control in
note 01), so it is not a counterexample to JC2. Its precise use is narrower:
literal rectangle support, a normalized maximal face, and polynomial
approximate-root data do not imply that the common prefix can be discarded.
The full constant-Jacobian equations or a new legal source operation are
still needed.

## The direct m=1 condition is independent

In notes 01--03, `Delta=2v-u` is even but is not fixed to four by the generic
sector assumptions. If the passport convention supplies
`q=(Delta-1)/m`, then q=3 gives `Delta=3m+1`; the notes permit, for example,
`Delta=10,m=3` (take `u=2,v=6` or `u=4,v=7`). Thus q=3 alone does not select
m=1. In the smallest packet-13 cell one separately assumes `Delta=4`, after
which this arithmetic forces m=1; it still does not prove the nonzero scalar.

Indeed, packet 13's reversible coefficient family has

```text
lambda = b1+d0.
```

The face and rectangle equations leave `b1` and `d0` as free coefficients, so
`lambda=0` is an exact legal member of the normalized coefficient family;
`lambda != 0` is an additional simple-root/leakage hypothesis. If “q=3,
ell=0,m=1” is defined to include `lambda != 0`, then m=1 is definitional,
not a consequence of notes 01--03. Either reading leaves the passport-to-
lambda bridge open.

## Verdict and surviving suffix

**MODE / RESULT:** FALSIFY + REPAIR / the source-to-chart implication is not
established; no Keller counterexample was constructed.

**FIRST GAP:** literal RNS passport source `=>` maximal-span face, normalized
corner, direct nonzero m=1 row, and removable constant prefix.

**REPAIR:** diagonal scaling legally normalizes the face/corner and preserves
the direct scalar once those data are already supplied; it preserves, rather
than removes, a nonconstant prefix.

**SURVIVING CONDITIONAL SUFFIX:** note 20, then packet 13's 27/30/24 polar
budget, remains valid under the four displayed hypotheses, `lambda != 0`, and
the stated submersion/common-component conditions.

**NON-CLAIMS:** the exact native control is not Keller; no q=3 passport
source reduction, prefix-removal theorem, partition exclusion, or JC2
conclusion follows.

## Reproducibility commands

```text
python3 research/r24-common-prefix/check_global_prefix.py
python3 research/r24-common-prefix/check_terminal_newton.py
python3 research/r24-common-prefix/check_terminal_self_interaction.py
python3 research/r24-common-prefix/check_q3_smallest_polar_budget.py
```

Observed outputs were respectively `PASS: 660/660 exact checks`,
`PASS: 78/78 exact checks`, `8/8 PASS`, and `PASS R27 smallest-q3 polar
budget`. These are finite exact controls only; no new checker was added.
