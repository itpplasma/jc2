# Two-output coordinate-ring check for the retained m=9 prime

24 September 2026. **NO NEW EXCLUSION.** The two target coordinates impose a
single polynomial factor condition on the actual plane prime, and the Keller
Jacobian makes its smooth-locus conormal map an isomorphism. Neither condition
currently contradicts the retained adapter or controls the global polynomial
extension from its normalized residue map.

## Exact two-output equation

Keep the actual map \(F=(P,Q):\mathbb A^2_{x,y}\to\mathbb A^2\) with
\(P,Q\in\mathbb C[x,y]\) and \(P_xQ_y-P_yQ_x=1\). For
\(\nu_3(z)=(z^2,z^3+z)\), the image curve has equation
\[
H(U,V)=V^2-U(U+1)^2=0.
\]
Indeed, substituting \(U=z^2,V=z^3+z\) gives zero. Thus every actual
retained affine prime \(B\subset X=\mathbb A^2\) over \(\Gamma_3\), with
irreducible equation \(b(x,y)\), satisfies
\[
 b\mid H(P,Q)=Q^2-P(P+1)^2\quad\text{in }\mathbb C[x,y].
\]
On its normalization the two restrictions are coupled by one and the same
function \(q\): \(P|_B=q^2\), \(Q|_B=q^3+q\), up to the fixed affine
target changes in the source packet. This is stronger bookkeeping than
treating the outputs as unrelated scalar ledgers, but follows directly from
the given actual target restriction.

At the generic point of a retained \(B\), \(F\) is étale. Since the generic
point of \(\Gamma_3\) is smooth, the pullback equation has multiplicity one
along \(B\): writing \(H(P,Q)=b^m h\), one has \(m=1\). For any smooth
point of \(B\cap X\) mapping to the smooth locus of \(\Gamma_3\),
\(d(H\circ F)=F^*(dH)\) is nonzero and annihilates the tangent to \(B\).
Because \(dF\) is invertible, this identifies the conormal line of \(B\)
with the pullback conormal line of \(\Gamma_3\). Equivalently the local
factor \(h=H(P,Q)/b\) is a unit there, and the restriction map is unramified
at generic points. This is an affine smooth-locus fact; it does not constrain
the missing boundary point beyond the already-reviewed local Jacobian
calculation.

## Why this does not close the retained case

At the marked point \(p_i\in M_i\), the adapter already proves the sharper
actual local data \(\epsilon_B=1\), \(I(B,M_i)=1\), and residue ramification
\(e_{p_i}(q_B)=3\). There is no conflict with generic étaleness: \(p_i\) is
on the compactified residue curve at the boundary of \(X\), not a point of
the affine étale locus. The degree-three ramification belongs to the
normalization map of \(B\to\Gamma_3\), while the two-dimensional map remains
étale at every point of \(B\cap X\).

The coordinate-ring inclusion supplied by the residue map is
\[
\mathbb C[q^2,q^3+q]\ \subseteq\ A_B:=\mathbb C[x,y]/(b)
\ \subseteq\ \mathbb C(\widetilde B),
\]
with the right inclusion interpreted through normalization. It does not say
that \(q\in A_B\), and the equation \(H(P,Q)=0\) on \(A_B\) does not recover
the missing normalization coordinate. The pole/zero data
\(v_{p_i}(x)=-2, v_{p_i}(y)=3, v_{p_i}(q-\alpha_i)=3\) are compatible with
this local ring map; no polynomial identity in \(x,y\) beyond the factor
condition above has been deduced from them.

The precise unproved bridge for a source-polynomiality attack is therefore:
exclude, or construct inside the fixed source chart, an irreducible
\(b\in\mathbb C[x,y]\) and polynomial pair \((P,Q)\) with
\[
J(P,Q)=1,\qquad H(P,Q)=b h,\qquad
(P,Q)|_{\widetilde B}=\nu_3(q_B),
\]
whose normalization has the specified marked place(s) and whose global
finite-normalizer completion carries every other divisor/contact. Replacing
this bridge by an abstract map \(q_B\), by a single-output polynomial
restriction, or by the factor divisibility alone is insufficient. This is
the exact actual-source extension/incidence question left by the parent
ledger, not a consequence of its curve-level controls.

## Checked scope

This check uses the reviewed retained adapter
`m9-incidence/residue-extensions/result-retained-classification-20260924.md`
and its independent audit, together with the all-root ledger in
`m9-all-source-obstruction/profile-exhaustion/result.md`. It preserves
\(P,Q\) as one original pair and introduces no new source realization,
degree bound, contact bound, or counterexample. In particular it does not
transfer the missing-prime boundary order \(\epsilon_B\ge4\) to a retained
prime, for which the adapter gives \(\epsilon_B=1\).
