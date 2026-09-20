# Retained-prime pullback at a missing endpoint

20 September 2026. **EXACT-COMPUTATION-SCOPED; source-faithful non-Keller
control.** This packet implements the next Y1/Y2 adapter after the common
record: it pulls the actual retained height-one ideals through a finite
normalization and checks that a missing component is not silently used as a
retained local equation.

## Literal source and normalization

Use the actual polynomial-plane control

\[
 U=x,\qquad V=y+xy^2,\qquad W=xy,
\]

with normalization

\[
 N=\mathbf C[U,V,W]/(W^2+W-UV).
\]

The source is deliberately non-Keller, since its Jacobian is
\(1+2xy\). The target divisor used by the record is

\[
 d=U(1+4UV),
\]

whose pullback to \(N\) is

\[
 d_N=U(2W+1)^2.
\]

The retained primes are

\[
 R_U=(U,W),\qquad R_B=(2W+1),
\]

with orders \(1\) and \(2\), respectively. The prime

\[
 E_U=(U,W+1)
\]

lies over the same target component \(U=0\), but is missing from the affine
source and is not included in the retained divisor.

## Exact one-step localization

The relation gives

\[
 (2W+1)^2-4VU=1,
\]

so \((U,W)\) and \(((2W+1)^2)\) are comaximal. Therefore the first
retained divisorial ideal is exactly

\[
 J_1=(U,W)\cap((2W+1)^2)
    =\bigl(U(2W+1)^2,\;W(2W+1)^2\bigr).
\]

At the missing prime \(E_U\), the second displayed generator is a unit:
\(W(2W+1)^2\equiv-1\). Hence \((J_1)_{E_U}=N_{E_U}\), as required by
retained-prime localization. If \(E_U\) is incorrectly labelled retained,
the mutated ideal \((U,W+1)\cap((2W+1)^2)\) is nonunit at \(E_U\).

The same distinction is visible on the exact missing-end source chart

\[
 x=z,\qquad y=-z^{-1}+w,
\qquad W=-1+zw,
\qquad V=-w+zw^2.
\]

The actual generators restrict at \(w=0\) to \(z\) and \(-1\), so the
actual retained ideal is the unit ideal on the missing branch. The mutated
generators restrict to \(z\) and \(0\), producing the false principal ideal
\((z)\). Thus central-curve substitution alone can manufacture a spurious
retained condition.

## Scope

The checker proves the normalization relation, divisor labels, valuations,
the exact comaximal intersection, missing-point localization, source-chart
pullback and both label/central-curve mutation rejections. It does not prove
that an arbitrary hypothetical Keller source has this normalization, nor
does it produce the source-uniform retained-ideal obstruction needed for
JC2. The first unsupported bridge remains

\[
\text{one literal non-Keller retained-ideal adapter}
\Longrightarrow
\text{a source-uniform Keller positive-essential contradiction}.
\]

Replay with:

```text
python3 research/r30-general-polar-rules/frontier-survivor-gluing-20260919/175-retained-ideal-pullback/check_retained_ideal_pullback.py
```
