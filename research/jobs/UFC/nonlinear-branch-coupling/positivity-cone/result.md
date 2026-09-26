# Effective cone of a complete fibre versus the component-equation space

25 September 2026. **SCOPED GEOMETRIC LEMMA / NO NEW UFC_SIGN RESTRICTION.**

## Claim and carrier

Fix one smooth projective surface (X), a morphism (f:X\to\mathbb P^1), and a fibre
\[
F_p=\sum_{i=1}^r m_i C_i,\qquad m_i\in\mathbb Z_{>0},
\]
with distinct irreducible components (C_i). In the Keller-pencil application the affine closures (A\subset\mathbb A^2) have (m_A=1), and the remaining (C_i=V) are all boundary components. Put (G_{ij}=C_i\cdot C_j\), and form the support graph with an edge (i-j) when (G_{ij}>0). The argument is blockwise and does not require assuming that the full fibre is connected.

The result characterizes the effective divisors on the fibre support that are numerically orthogonal to every component of that support. It does not characterize all effective divisors on (X), nor all canonical coefficient vectors in (VS).

## Fibre-kernel cone

Since (F_p=f^*(p)), (F_p\cdot C_i=0), so (Gm=0). For each connected support block (B), write (x_i=m_i z_i). The diagonal equations (Gm=0), together with (G_{ij}\ge0) for distinct components, give
\[
 x^{\mathsf T}G_Bx
 =-\sum_{i<j\,\in B}G_{ij}m_im_j(z_i-z_j)^2.
\]
Thus (G_B) is negative semidefinite and, by connectedness,
\[
 \ker(G_B:\mathbb Q^B\to\mathbb Q^B)=\mathbb Qm_B.
\]
Consequently the real cone of effective supported divisors (N=\sum_{i\in B}n_iC_i), (n_i\ge0), satisfying (N\cdot C_j=0) for all (j\in B), is exactly
\[
 \{n\in\mathbb R_{\ge0}^B:G_Bn=0\}=\mathbb R_{\ge0}m_B.
\]
Its integral points are (t m_B) with (t\ge0) and (t m_B\in\mathbb Z^B). If (B) contains an affine component, (m_A=1), so this integral semigroup is precisely \(\mathbb Z_{\ge0}m_B\). On a boundary-only block, the primitive integral ray generator is (m_B/\gcd_i(m_i)). In particular, the actual complete fibre coefficients are positive integral data, but they are not free parameters in the component equations.

## Relation to (VS) and its rational solution space

For the complete component equations, let \(\mathcal A_p\) and \(\mathcal V_p\) be the affine and vertical components, let (M=G_{*,\mathcal V_p}\), and set (b=s-H) with all terms as in the frozen specialization packet. Then (VS) is (Mc=b). Its rational compatibility space is
\[
 \operatorname{im}_{\mathbb Q}M=(\ker M^{\mathsf T})^\perp,
\]
whereas integer solvability is the generally smaller lattice condition (b\in M\mathbb Z^{|\mathcal V_p|}). For a connected block containing affine components, the vertical principal block (G_{VV}) is negative definite (a zero-energy vector would have to be proportional to (m_B), and its affine coordinates vanish); hence (M) has independent columns and a compatible rational (c) is unique. This is the component-equation solution space, not the effective fibre-kernel cone above.

These spaces live in different coordinates and encode different facts. The cone concerns coefficients (n_i\ge0) of divisors supported on the fibre, together with (Gn=0). In (VS), (b_C=2p_a(C)-2-C^2-H_C) is a signed adjunction-minus-horizontal vector, and (c_V=\operatorname{ord}_V(\eta)\in\mathbb Z) is a coefficient of a rational section of the relative dualizing line. Neither (b) nor (c) is asserted to be an effective divisor vector. Therefore positivity of the fibre multiplicities gives no coefficientwise sign for (b), (c), or (k_{D_0}); only the incidence matrix and its compatibility/lattice conditions follow without another source identity.

The matrix-only example already recorded in the congruence packet makes the distinction explicit. For
\[
G=\begin{pmatrix}-2&2&0\\2&-3&1\\0&1&-1\end{pmatrix},\quad m=(1,1,1),\quad
M=G_{*,\{V_1,V_2\}},
\]
the effective fibre-kernel cone is the ray \(\mathbb R_{\ge0}(1,1,1)\), while rational component compatibility for (b=Mc) is the plane (b_A+b_{V_1}+b_{V_2}=0), and integer solvability further imposes (b_A\equiv0\pmod2). For example (b=(1,-1,0)) lies in that rational plane but is not in (M\mathbb Z^2); it is also not an effective fibre divisor vector. This is only a linear-algebra illustration, not a claimed fibre or Keller-source realization.

## Disposition

The effective-cone analysis sharpens the geometric scope: actual fibres force a positive integral kernel vector and negative-semidefinite component matrix, with the effective kernel cone a ray on each connected support block. It does **not** shrink the rational affine compatibility set for (b) by positivity, because that set is not a cone of effective divisors. The SNF congruences are the exact additional consequence of integer solvability of (VS) on a fixed model, but by themselves do not bound the marked gradient order. A sign result would need a source-valid relation linking (b) or (c) to an effective divisor or another positivity theorem while retaining all horizontal and vertical terms. No such relation is established here; there is no UFC_SIGN or JC2 conclusion.

## Provenance

The relevant frozen inputs are listed with hashes in `freeze.json`; checkout base was `833717f0135066a6b0e11a473b77b2f3be62327a`. This packet adds no code, tests, graph/queue/PLAN edit, promotion, commit, or push. The matrix illustration inherits the explicit non-realization caveat of the congruence packet.
