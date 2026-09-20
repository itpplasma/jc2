# Astra clean-room: quartic componentwise-residue control

2026-09-20. **AUTHOR-DERIVATION; fresh Luna review required.** This packet
does not prove JC2 and is not a polynomial Keller counterexample.

## Candidate mechanism and exact control

The filtered E/C0 route asks whether componentwise exactness of every
polynomially weighted omitted-branch residue forces the aggregate obstruction
to vanish. Astra proposes the following localized control:

\[
q=w^4+sw,\qquad E=s+4w^3,\qquad
B_* = \mathbf C[s,w,E^{-1}],\qquad t=s+q^2,
\]
with literal source coordinates
\[
x=E^{-1},\qquad y=-E^3w,
\]
so that
\[
q=-x^2y-3x^{12}y^4,\qquad
s=x^{-1}+4x^9y^3,\qquad dt\wedge dq=dx\wedge dy.
\]
Take
\[
f=\frac{w^3}{E^3}=-x^{12}y^3.
\]
The claimed generic \(t\)-fibre has genus two, two \(q\)-poles of orders
three and one, and \(f\) meets the corresponding infinity bounds. The missing
normalization point has \(e=2\) and \(v_E(f)=-3=1-2e\).

On the missing normalization Astra records
\[
T(w)=-4w^3+9w^8,\qquad Q(w)=-3w^4,\qquad
r(w)=-\frac1{12T'(w)},\qquad r\,dt=-\frac1{12}dw.
\]
Thus for every \(a\in\mathbf C[t,q]\),
\[
a(T(w),Q(w))r(w)\,dt
\]
is exact on the affine \(w\)-line. Nevertheless the claimed aggregate
functional is
\[
\Lambda(f)=-\frac1{12}\operatorname{Tr}_{\mathbf C(w)/\mathbf C(t)}
\frac{Q'(w)}{T'(w)^2},
\]
with nonzero critical-value residue \(a^2/60\) at each \(a^5=1/6\).

## Candidate conclusion and control scope

If the replay passes, it falsifies the implication
\[
\bigl[\forall a,b:
a(t,\alpha_b)r_b\,dt\in d(k_b)\bigr]
\Longrightarrow
\sum_b\operatorname{Tr}_{k_b/\mathbf C}(\alpha_b'r_b)=0.
\]
The distinction from an actual polynomial Keller source is explicit: \(t\)
contains \(x^{-1}\), and the full source is localized; the pre-localization
polynomial map has nonconstant Jacobian \(E\). No source-global vanishing is
claimed.

## First unsupported implication

The packet does not derive any theorem forcing the aggregate functional to
vanish for \(B=\mathbf C[x,y]\) with both target coordinates polynomial. The
quartic computation is only a falsifier of componentwise-residue exactness as
a sufficient source-global bridge.

## Required Luna replay

Check \(dt\wedge dq=dx\wedge dy\), the two infinity expansions, the trace and
residue formulas, the critical-value residue, and the uncancelled Laurent term
in \(t^{13}f\). Keep finite missing points, residue fields, zeros of the
discriminant, and all infinity branches separate.
