# Positive source-degree initial defect

20 September 2026. **AUTHOR-DERIVATION, independently reviewed PASS WITH
SCOPE.** Base 10379017a545d2a8f7df6fc04a6d3afb2f9a5d3c. This note records a
source-degree restriction for the fixed \(m=2,e=4\) nonmonic survivor; it is
not a universal endpoint theorem or a JC2 proof.

## Fixed algebra and positive degeneration

Use the reviewed survivor algebra
\[
S=\mathbf C[H,K,L,U,V,W]\subset\mathbf C[x,y],
\]
with
\[
H=y^2-x^3-2x,\quad K=xH-1,\quad L=xK^2,\quad U=yK^3,
\quad V=yHK,\quad W=yH^2.
\]
Give \(x,y\) positive weights \(2,3\), and write \(h=y^2-x^3\). The
all-support normal basis \(x^iy^jH^\ell K^q\), \(j\in\{0,1\}\), \(i\ell=0\),
has distinct highest forms. Its initial algebra is
\[
T=\operatorname{gr}_{(2,3)}S
 =\mathbf C[a,b,c^2,c^3,ac,bc],\qquad a=h,\ b=xh,\ c=yh.
\]
The normalization is
\[
\bar T=\mathbf C[a,b,c]/(ac^2-b^3-a^4).
\]
It is normal, and the precise graded defect is
\[
\bar T/T\simeq \mathbf C\bar c,\qquad \deg\bar c=9.
\]
Here this notation means the graded vector-space quotient; \(T\) is not an
ideal of \(\bar T\). Every homogeneous element of \(\bar T\) except the degree
nine class \(c\) lies in \(T\).

## Keller consequence at this fixed scope

For \(P,Q\in S\) with \(J(P,Q)=1\), let \(d,e\) be their highest positive
weights. Since all nonconstant elements have weight at least six,
\(J(P_d,Q_e)=0\). Unique factorization gives
\[
P_d=\alpha R^{d/g},\qquad Q_e=\beta R^{e/g},\qquad g=\gcd(d,e),
\]
for a homogeneous \(R\in\bar T_g\). Therefore
\[
\boxed{g\in\langle6,8,9\rangle\setminus\{0\}.}
\]
If \(g\ne9\), \(R\in T\). If \(g=9\), \(R\) is proportional to \(c\), and both
coprime exponents are at least two because \(c\notin T\) while
\(c^2,c^3\in T\). The same restriction survives polynomial target
automorphisms because the transformed pair remains in \(S\) with constant
Jacobian.

Thus the fixed survivor excludes gcd values
\(1,2,3,4,5,7,10,11,13,19\), but leaves coprime exponents at least two and
does not exclude an actual Keller pair.

## Controls and boundary

The source pair
\[
P_*=L+H^3,\qquad Q_*=U+H^2W
\]
has highest forms \(c^2,c^3\), so it realizes the exceptional missing root in
the source algebra. It is not Keller: \(J(L,U)=K^4(9K+8x^2+8)\),
\(J(P_*,Q_*)(0,0)=-1\), and on the endpoint its boundary Jacobian is
\(8(2w)^4\). This falsifies any claim that a common initial root must itself
lift to \(T\) or to a polynomial key.

Localized Jacobian-one maps, finite-depth shadows, automorphisms, nodes and
cusps do not carry this fixed source-degree algebra and cannot be substituted
for it. Reflection parity gives a separate conditional law only when the
actual pair is equivariant; it is not a universal route. The Euler pencil
deficit is tautologically the Euler contribution of the added affine line and
gives no contradiction.

## First unsupported implication

\[
\boxed{
P_d=\alpha R^r,\ Q_e=\beta R^s,\ \gcd(r,s)=1,\ r,s\ge2
\Longrightarrow J(P,Q)\ne1
}
\]
is still open, including the exceptional \(R=c\). The scoped result is a
source-global degree restriction and a one-dimensional initial-normalization
defect, not a universal positive-jet exclusion.

## Finite Luna tasks

1. Replay the normal-basis initial algebra and the presentation/normality of
   \(\bar T\), recording the vector-space defect rather than a module quotient.
2. Verify the common-power/Jacobian argument and the numerical-semigroup gaps.
3. Replay \(P_*,Q_*\), \(J(L,U)\), the origin value and endpoint restriction.
4. Test the remaining coprime exponent classes without claiming a degree-box
   exhaustion or a universal theorem.

**Strategic verdict: NEW STRUCTURAL LEMMA WITH CLEAR NEXT BRIDGE.**
