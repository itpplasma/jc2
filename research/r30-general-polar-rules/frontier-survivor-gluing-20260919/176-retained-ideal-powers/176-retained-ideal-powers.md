# Retained-prime ordinary power products

20 September 2026. **EXACT-COMPUTATION-SCOPED; source-faithful non-Keller
control.** This packet extends the one-step retained-ideal pullback only to
ordinary products. It deliberately makes no symbolic-power or Keller-source
claim.

## Literal normalization

Use the same polynomial-plane control and normalization as packet 175:
\[
 U=x,\qquad V=y+xy^2,\qquad W=xy,
 \qquad N=\mathbf C[U,V,W]/(W^2+W-UV).
\]
The retained primes are
\[
 R_U=(U,W),\qquad R_B=(2W+1),
\]
and the missing prime is \(E_U=(U,W+1)\). The target pullback has retained
orders \(1\) and \(2\), with \(B=2W+1\).

## Exact ordinary products

For each tested \(1\le k\le4\), define the ordinary product
\[
 J_k=R_U^kR_B^{2k}.
\]
The displayed generators are exactly
\[
 J_k=\bigl(B^{2k}U^{k-i}W^i:0\le i\le k\bigr).
\]
The identity
\[
 B^2-4VU=1
\]
shows that \(R_U\) and \(R_B\) are comaximal; hence these ordinary products
also equal the corresponding ordinary intersections. The checker verifies the
comaximality of every tested power in the quotient ring by an exact Groebner
calculation.

At the actual missing prime \(E_U\), the \(i=k\) generator has residue
\((-1)^k\), so \((J_k)_{E_U}=N_{E_U}\). Relabelling \(E_U\) as retained
replaces \(W^i\) by \((W+1)^i\); every mutated generator vanishes at \(E_U\).
On the exact chart
\[
 x=z,\qquad y=-z^{-1}+w,
\]
the actual central restrictions contain \((-1)^k\), while the mutated
restrictions generate \((z^k)\). Thus the power-level mutation remains
detectable.

## Scope boundary

This is an exact ordinary-power adapter for one literal non-Keller source. It
does not identify ordinary powers with symbolic powers, does not construct an
arbitrary Keller normalization, and does not yield a source-uniform
positive-essential obstruction or a JC2 conclusion. The first unsupported
bridge remains
\[
\text{ordinary retained products on one non-Keller normalization}
\Longrightarrow
\text{the actual symbolic retained ideal of every Keller source}.
\]

Replay with:

```text
python3 research/r30-general-polar-rules/frontier-survivor-gluing-20260919/176-retained-ideal-powers/check_retained_ideal_powers.py
```
