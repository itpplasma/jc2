# Independent audit: retained extension and connecting class

## Frozen candidate and scope

Candidate source: `main@550ac6f129992f4705db18320180806a97db298e`.
The author packet is untracked in the shared checkout. The reviewed files
were frozen by SHA-256:

| file | SHA-256 |
|---|---|
| `01-retained-extension-and-connecting-class.md` | `a23a872d312d56be4da319dec54940519a74f3d5e23c0e16994efa8d46c80042` |
| `check_retained_extension.py` | `02c2be09fce16e399f08b38757414b1d16abed2d3e99c0e00ecd2347ed9e89c9` |
| `handoff.md` | `58af3be2815f74632abf27a325bcadc650798a69bc6e0cbf73fb879c683eb6b2` |

The cited WM, SF, A0, and earlier whole-plane control files were verified at
the exact SHA-256 values recorded by the handoff. This audit covers the
connecting-map direction, the all-index whole-plane family, its complete
normalization and retained factor, the top-form/class calculation, and the
interior-critical coframe defect. It does not promote Route A or make any
claim about an actual Keller source.

## Verdict

VERDICT: PASS (scoped hostile control)

REVIEWED SCOPE: The packet correctly proves, at its stated one-prime
whole-plane control scope, that the absence of a globally retained-regular
logarithmic correction yields a nonzero trace-kernel class rather than a
vanishing collar coefficient. For every integer `a>=2`, the polynomial
family has a smooth complete finite normalization, one missing residue-one
prime of normal index `a`, a globally regular top form with no global regular
primitive, and an explicit disjoint interior critical divisor showing why it
is not Keller.

FIRST BAD BRIDGE: none inside this scoped control.

## 1. Connecting-map direction

Let `C^bullet=Omega^bullet(B)`, `I^bullet=Tr(C^bullet)` and
`N^bullet=ker(Tr:C^bullet->I^bullet)`. The trace commutes with `d`, so these
are complexes and

\[
0\to N^\bullet\to C^\bullet\to I^\bullet\to0
\]

is exact by definition of `I`. Polynomial de Rham exactness on
`B=C[x,y]` gives `H^1(C)=H^2(C)=0`; hence the long exact sequence gives the
isomorphism

\[
\delta:H^1(I^\bullet)\xrightarrow{\sim}H^2(N^\bullet).
\]

For the displayed source form `lambda_a=-x^(a-1)y dx`, its differential is
`omega_a=x^(a-1)dx wedge dy`, and the total field trace is

\[
\operatorname{Tr}(\lambda_a)=-dU/U,\qquad
\operatorname{Tr}(\omega_a)=0.
\]

The connecting map sends `[Tr(lambda_a)]` to `[omega_a]`, because the lift
of `Tr(lambda_a)` is `lambda_a` and its differential is `omega_a`. The class
`[-dU/U]` is nonzero in `H^1(I)` by its nonzero residue at `U=0`; no
rational exact differential has a nonzero transverse residue. Therefore
`[omega_a]` is nonzero. The direction is not reversed: no retained-regular
closed logarithmic correction is precisely an obstruction, not a reason for
the coefficient to vanish.

Equivalently, if a trace-zero polynomial one-form `eta` satisfied
`d eta=omega_a`, then `lambda_a-eta=dH` on `A^2`; tracing would make
`-dU/U=d Tr(H)`, impossible by residues. This direct argument independently
confirms the connecting calculation.

## 2. Complete smooth normalization and retained factor

For `P=y`, `Q=x^(a+1)y+x`, the generic equation is

\[
F(X)=U X^{a+1}+X-V=0.
\]

The projective model

\[
Y=\{UT^{a+1}+TS^a-VS^{a+1}=0\}
 \subset A^2_{U,V}\times P^1_{[T:S]}
\]

has the two affine charts

\[
S\ne0:(x,U),\quad V=Ux^{a+1}+x;
\qquad
T\ne0:(t,v),\quad U=t^a(-1+tv),\ V=v.
\]

Both charts are affine planes, so `Y` is smooth and normal. The projective
fibres are finite because the middle term `TS^a` prevents the binary form
from vanishing identically; proper plus quasi-finite gives a finite map to
`A^2_{U,V}`. The first chart is exactly the original `A^2_{x,y}`, so this
finite smooth birational model is the complete integral normalization.

The complement of the first chart is exactly `M={t=0}=A^1_v`. Over
`U=0`, the projective fibre factors as

\[
TS^a-VS^{a+1}=S^a(T-VS).
\]

The factor `T-VS` is the retained point `(x,y)=(V,0)`; the point `[1:0]`
is the single missing point. Since `U=t^a(-1+tv)`, the missing point has
normal index `a` and residue degree one. The field degree is `a+1`; the
total trace includes the retained factor, not only the polar branch.

## 3. Differential/top-form and all-index trace calculation

On the missing chart, direct substitution gives

\[
\lambda_a=(-1/t+v)dt,\qquad
\omega_a=-dt\wedge dv.
\]

Thus `omega_a` is regular on the complete smooth normalization (it has the
retained zero divisor `(a-1){x=0}` on the source chart), while the chart
primitives differ by `-dt/t`. If a global
regular primitive existed, subtracting its polynomial primitives on the two
affine charts would make `dt/t` rationally exact, contradicting its residue.

For independent trace verification, write the monic equation as
`X^(a+1)+X/U-V/U`. Newton sums give `Tr(X^a)=-a/U`. A Bezout inverse of
the derivative modulo this equation, followed by the same Newton trace
functional, gives for the original derivative `F'`:

\[
\operatorname{Tr}(X^{a-1}/F')=0,\quad
\operatorname{Tr}(X^a/F')=1/U,\quad
\operatorname{Tr}(X^{2a}/F')=-1/U^2.
\]

Implicit differentiation then yields

\[
\operatorname{Tr}(\lambda_a)=-dU/U,
\qquad \operatorname{Tr}(\omega_a)=0.
\]

The full degree-`a+1` trace is used; the retained sheet is included in the
Newton/Bezout calculation.

## 4. Exact non-Keller coframe defect

The Jacobian is

\[
J(P,Q)=-1-(a+1)x^a y=-F'(x).
\]

Its affine critical divisor is

\[
C_{\rm crit}: y=-1/((a+1)x^a),
\]

which is a copy of `C^*`, disjoint from the nonproper line `U=0`. Its target
image satisfies

\[
(a+1)^{a+1}UV^a+a^a=0.
\]

The critical root is simple. In the target coframe,

\[
\lambda_a=
 \frac{U x^{2a}}{F'(x)}dU
 -\frac{U x^{a-1}}{F'(x)}dV.
\]

Both numerators are nonzero on `C_crit`, so these coefficients have genuine
simple poles there. This is the precise failure of the polynomial Keller
coframe: `lambda_a` is regular as a source polynomial form, but its target
coframe coefficients are not. For a genuine Keller pair `J=constant`, this
denominator is absent.

The control also has

\[
\omega_a=(x^{a-1}/J(P,Q))\,dP\wedge dQ,
\]

so its top coefficient is not in the source polynomial ring. It must not be
identified with the actual SF scalar `K0` class or transferred to the Keller
sector.

## 5. Independent execution and controls

The author checker was replayed independently:

```text
PASS_FINITE_RETAINED_EXTENSION_CONTROL
Python 3.14.6 SymPy 1.14.0
indices: 2 <= a <= 8; exact field: Q(U,V)
checks: 827 {...}
Non-Keller controls only; no source exclusion or independent review.
```

I also ran the independent Newton/Bezout/chart oracle in this review
directory with `PYTHONDONTWRITEBYTECODE=1`:

```text
{"checks": 156, "indices": "2<=a<=7", "mutations": 24, "python": "3.14.6", "status": "PASS-INDEPENDENT-RE-CONTROL", "sympy": "1.14.0"}
```

The independent oracle uses Newton sums and a modular Bezout inverse rather
than the supplied multiplication matrices. It checks chart normalization,
the retained/missing fibre factor, the regular top form and logarithmic
transition, all-index trace identities, the critical image and simple
coframe poles, plus exact-residue and constant-Jacobian mutations. These
finite checks support the displayed formulas; they are not an all-degree
proof by enumeration.

## Conditional suffix and limits

CONDITIONAL SUFFIX THAT SURVIVES: The packet is a valid hostile control for
any Route-A argument that uses only whole-plane polynomiality, one-prime
boundary/index data, extension at retained primes, regular exact volume,
scalar Euler information, and the absence of a logarithmic correction. It
also correctly records that the connecting class is nonzero and that the
first Keller-specific producer remains open.

UNNECESSARY DEPENDENCIES: The WM weighted identity is not needed to establish
the all-index family itself; it explains the consumer. The A0/Keller coframe
identification is not used to transfer the control into SF; the control uses
only the trace-image complex and explicitly keeps that distinction.

NON-CLAIMS: No Keller pair, no trace regularity, no target descent, no
universal source exclusion, no R1 conclusion, no JC2 result, and no claim
that the non-Keller class is the actual SF scalar module class.

REOPENING CONDITION: Any stronger Route-A conclusion must use the global
constant-Jacobian polynomial coframe (or an equivalent source-global
condition excluding `C_crit`) and must preserve the full trace including the
retained factor and target-infinity data.
