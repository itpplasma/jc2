# Minimal degree normalization for an actual Keller pair

25 September 2026. **AUTHOR PROOF, scoped; independent review pending.**
This resolves the existence and elementary degree-reduction part of
`UFC/shear-invariant-budget/minimal-output`. It gives no sign theorem.

## Claim and source carrier

Let
\[
 F=(P,Q):\mathbb A^2_{x,y}\longrightarrow\mathbb A^2,
 \qquad P_xQ_y-P_yQ_x=c\in\mathbb C^*.
\]
Let \(\mathrm{Aut}_1(\mathbb A^2)\) be the polynomial target automorphisms
with determinant one. They act by postcomposition, so the original source
\(\mathbb C[x,y]\), its open set \(U=\mathbb A^2\), and the Jacobian
identity stay fixed. Define
\[
 m(F)=\min_{A\in\mathrm{Aut}_1(\mathbb A^2)}
 \bigl(\deg(A_1\circ F)+\deg(A_2\circ F)\bigr).
\]

**Theorem.** The minimum is attained without a genericity assumption. For a
minimizer \(F_*=(P_*,Q_*)\), order the two coordinates by degree using the
determinant-one target map \((u,v)\mapsto(v,-u)\), and put
\(d=\deg P_*\le e=\deg Q_*\). Then either \((d,e)=(1,1)\), or
\[
                    2\le d<e,\qquad d\nmid e.
\]
In the first case \(F_*\), and hence \(F\), is a polynomial
automorphism. Thus if the same source has \(\mu=[\mathbb C(x,y):
\mathbb C(P,Q)]>1\), every sum-minimizing target representative has
\(2\le d<e\) and \(d\nmid e\).

## Proof

Every target automorphism preserves dominance of \(F\), so both output
coordinates are nonconstant and each degree sum is an integer at least two.
The orbit is nonempty (it contains the identity), hence its degree sums have
a least element. This proves attainment. The signed swap above has determinant
one and preserves the sum, so take \(d\le e\).

Write \(P_d,Q_e\) for the highest homogeneous parts. If \(d+e>2\), the
homogeneous part of degree \(d+e-2\) of the Jacobian is
\[
 (P_d)_x(Q_e)_y-(P_d)_y(Q_e)_x.
\]
It must vanish because the full Jacobian is the constant \(c\). For binary
homogeneous forms this implies
\[
                 P_d=aH^{d/g},\qquad Q_e=bH^{e/g},
                 \qquad g=\gcd(d,e),
\]
for a homogeneous form \(H\) and nonzero constants \(a,b\). One direct
verification is to write the forms as \(x^d p(y/x)\) and
\(x^e q(y/x)\). Vanishing of the bracket gives
\((q^d/p^e)'=0\); factorization then gives the displayed common-power form.

Suppose \(d\mid e\) and \((d,e)\ne(1,1)\). Then \(d+e>2\),
\(g=d\), and \(Q_e=\lambda P_d^{e/d}\) for some
\(\lambda\ne0\). The legal target shear
\[
                  (u,v)\longmapsto(u,v-\lambda u^{e/d})
\]
has determinant one and replaces \(Q_*\) by
\(Q_*-\lambda P_*^{e/d}\). Its degree is strictly less than \(e\),
while \(P_*\) is unchanged. This strictly lowers the degree sum, contrary
to minimality. Therefore divisibility is excluded outside \((1,1)\).
If \((d,e)=(1,1)\), the map is affine linear with nonzero determinant, so
it is invertible. Target composition preserves the generated subring
\(\mathbb C[P,Q]\), its fraction field, and \(\mu\); hence \(\mu=1\)
in that case. The asserted degree conditions for \(\mu>1\) follow.

## Relation to the shear-budget gap

This gives a well-defined, same-source representative that cannot be
improved by a degree-lowering polynomial target shear. It adds global output
degree information to the reviewed full-normalizer contact adapter. That
adapter fixes the actual divisor valuation and gives
\(k_{D_0}=e_0-1\le\mu-1\), but a legal target shear can make the projection
degree \(d_0=\deg(P|D_0)\), and thus its all-fibre contact budget, arbitrarily
large on the same source.

The present normalization does not bound \(d_0\), an individual
\(D_0\cdot A\), or \(\Gamma_A\). Global total degree and degree on a
boundary normalization are different quantities; no transfer between them
has been proved. It also does not assert that a degree-minimal representative
minimizes the degree of \(P|D_0\). The source carrier for the theorem is one
actual polynomial Keller pair and its full target-automorphism orbit; the
consumer remains `UFC_SIGN`.

**First meaningful continuation.** On the degree-minimal representative,
derive a source-valid relation between \((d,e)\), the full-normalizer residue
degree \(f_0\), and the marked projection degree \(d_0\), retaining every
horizontal polar divisor and every component of each selected fibre. A bound
on \(d_0\) or on the complete residual would be new information; the current
argument supplies neither.

## Checks and limits

- The normalizing maps used here are target automorphisms of determinant one;
  they preserve the original source and the subring \(\mathbb C[P,Q]\).
- The degree drop is strict because the top homogeneous parts cancel and the
  unchanged coordinate has degree at most \(e\); for \(d=e\), the degree
  sum still falls when the second coordinate drops.
- No genericity, finite search, or computational test is used. The proof is
  elementary and awaits an independent mathematical review.
- No bound on boundary contact, no control of the sign of \(\Gamma_A\), no
  exclusion or realization of a positive-gradient source, and no JC2
  conclusion is claimed.
