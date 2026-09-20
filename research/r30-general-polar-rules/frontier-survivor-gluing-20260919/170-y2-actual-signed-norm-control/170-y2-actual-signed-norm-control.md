# Y2 actual signed-norm control

20 September 2026. **EXACT-COMPUTATION-SCOPED; independent Luna review
pending.** This packet tests the remaining proposed effective sign inequality
against the same literal source record used for Y1. The source is deliberately
non-Keller; the result is a negative control, not a JC2 argument.

## Literal source and normalization

Take

\[
 F(x,y)=(U,V)=(x,y+xy^2),\qquad J(F)=1+2xy\ne1.
\]

Put \(W=xy\). The finite smooth normalization is

\[
 N=\operatorname{Spec}\mathbb C[U,V,W]/(W^2+W-UV).
\]

Over \(U=0\) the two boundary primes are

\[
 R=(U,W)\quad\text{(retained)},\qquad
 E=(U,W+1)\quad\text{(missing)}.
\]

The target factor \(h=V\) has the literal source factorization

\[
 V=y(1+xy)=\rho_1\rho_2,
 \qquad \rho_1=W/U,\quad \rho_2=W+1.
\]

## Exact signed valuations and norms

At the generic point of \(E\), \(V\) and \(W\) are units and the defining
relation gives

\[
 W+1=UV/W.
\]

Consequently

\[
 (\operatorname{ord}_E\rho_1,\operatorname{ord}_E\rho_2)=(-1,+1).
\]

At the generic point of \(R\), both factors are units, so the row is
\((0,0)\). Since \(V\) has target order zero along both components over
\(U=0\), the weighted row sums for \(h=V\) are \((0,0)\).

The conjugate point in the quadratic normalization is \(W'=-W-1\), and
\(WW'=-UV\). Therefore

\[
 \operatorname{Norm}(\rho_1)=-V/U,
 \qquad
 \operatorname{Norm}(\rho_2)=-UV,
 \qquad
 \operatorname{Norm}(\rho_1)\operatorname{Norm}(\rho_2)=V^2.
\]

Thus the corrected divisor, residue-degree, scalar norm, and reflexive
volume-style identities can all hold while a missing boundary row contains
opposite signs. The exact checker derives these identities from the defining
equation and rejects mutations of the source record and valuation row.

## Scope and first unsupported bridge

This source is not Keller, so it cannot refute a theorem that genuinely uses
\(J(P,Q)=1\). It does refute deriving an effective sign inequality from the
necessary N1--N6 identities, source polynomiality, and the existence of a
retained/missing normalization split alone. Any successful Y2 theorem must
add a Keller-specific input, such as a retained-ideal condition, a global
volume/Jacobian constraint, or a source-plane realizability statement that is
not present in this control.

The first unsupported implication remains

\[
 \text{signed norm/class identities for an actual source}
 \Longrightarrow
 \text{an effective sign, retained-ideal, or }J=1\text{ exclusion}.
\]

This packet does not claim a universal Y2 closure, a source adapter for a
hypothetical Keller map, or any JC2 conclusion.

Replay:

```text
PYTHONDONTWRITEBYTECODE=1 python3 \\
  research/r30-general-polar-rules/frontier-survivor-gluing-20260919/170-y2-actual-signed-norm-control/check_y2_actual_signed_norm_control.py
```

Expected output: `PASS_EXACT_ACTUAL_SIGNED_NORM_CONTROL_WITH_SCOPE`.
