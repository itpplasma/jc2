# UFC vertical specialization: canonical intersections at a critical value

24 September 2026. **AUTHOR-PROOF WITH SCOPE; source-level bound remains OPEN.**

## Exact source and claim

Fix one actual polynomial Keller pair \(F=(P,Q):\mathbb A^2_{x,y}\to
\mathbb A^2\), with \(dP\wedge dQ=dx\wedge dy\). Let
\(f=\pi:X\to\mathbb P^1_P\) be a smooth projective resolution of the
\(P\)-pencil that is an isomorphism over the same \(U=\mathbb A^2\). Write
\(\eta=d_{X/P}Q\) as a rational section of
\(\omega_{X/P}=\omega_X\otimes f^*\omega_{\mathbb P^1}^{-1}\), and use the
complete divisor identity
\[
\operatorname{div}(\eta)=\sum_D k_DD-\sum_E(q_E+1)E+\sum_Vc_VV.
\tag{LC}
\]
Here \(D\) runs over every horizontal boundary curve where \(Q\) is finite,
with \(k_D=\operatorname{ord}_D(dx\wedge dy)\); \(E\) runs over every
horizontal \(Q\)-pole, with \(q_E=-\operatorname{ord}_E(Q)>0\); and \(V\)
runs over every vertical boundary curve, with \(c_V=\operatorname{ord}_V(\eta)\)
in the relative dualizing line.

Let \(p\in\mathbb A^1\) be a critical value of \(P|_{D_0}\) for a marked
finite-valued dicritical \(D_0\). Decompose the complete fibre as
\[
F_p=f^*(p)=\sum_{A\in\mathcal A_p} A+\sum_{V\in\mathcal V_p}m_VV.
\tag{1}
\]
The \(A\)'s are closures in \(X\) of the irreducible components of
\(P^{-1}(p)\cap U\); each has multiplicity one because \(dP\ne0\) on \(U\).
The \(V\)'s are all boundary components over \(p\), with fibre multiplicities
\(m_V\ge1\). This decomposition retains the affine-fibre closures and every
vertical boundary component.

## Special-fibre intersection identity

For every irreducible component \(C\in\mathcal A_p\cup\mathcal V_p\),
intersecting (LC) with \(C\) and applying adjunction gives
\[
\boxed{\sum_D k_D(D\cdot C)-\sum_E(q_E+1)(E\cdot C)
+\sum_{V\in\mathcal V_p}c_V(V\cdot C)
=2p_a(C)-2-C^2.}
\tag{VS}
\]
Indeed, \(\operatorname{div}(\eta)\cdot C=\deg(\omega_{X/P}|_C)\), while
\(f^*\omega_{\mathbb P^1}^{-1}\cdot C=0\); adjunction on the smooth surface
therefore gives \(\deg(\omega_{X/P}|_C)=K_X\cdot C=2p_a(C)-2-C^2\).
This remains valid when \(C\) is singular, using its arithmetic genus.
Vertical curves over other base values are disjoint from \(C\), so only
\(\mathcal V_p\) appears in (VS).

For a boundary vertical component \(V\in\mathcal V_p\), the fibre relation
\(F_p\cdot V=0\) is
\[
m_VV^2+\sum_{\substack{W\in\mathcal V_p\\W\ne V}}m_W(W\cdot V)
+\sum_{A\in\mathcal A_p}(A\cdot V)=0.
\tag{2}
\]
Thus the exact coefficient equation is
\[
\boxed{\sum_{W\in\mathcal V_p}c_W(W\cdot V)
+\sum_Dk_D(D\cdot V)-\sum_E(q_E+1)(E\cdot V)
=2p_a(V)-2-V^2,}
\tag{3}
\]
where
\[
-V^2=\frac{\sum_A(A\cdot V)+
\sum_{\substack{W\in\mathcal V_p\\W\ne V}}m_W(W\cdot V)}{m_V}.
\tag{4}
\]
Equations (3)–(4) are the requested specialization constraint on the actual
vertical coefficients, with all horizontal and vertical boundary components
retained.

At a point \(b\) on the normalization of \(D_0\) with
\(P|_{D_0}(b)=p\), put \(e_b=\operatorname{ord}_b(P|_{D_0}-p)\). The local
intersection of that branch with the complete fibre has multiplicity \(e_b\):
\[
e_b=\sum_{A\in\mathcal A_p}\iota_b(D_0,A)
+\sum_{V\in\mathcal V_p}m_V\iota_b(D_0,V).
\tag{5}
\]
Here \(\iota_b\) denotes the intersection order along the normalized branch.
The term of \(D_0\) in (VS) is \(k_{D_0}(D_0\cdot C)\). Formula (5) records
where the critical contact is carried. It does not assume that the branch point
lies on a vertical boundary curve; it may lie on an affine-fibre closure \(A\).

## What the affine nonvanishing adds

On the whole affine fibre \(P=p\), the Keller identity makes \(dQ\) nowhere
zero along the tangent direction. For each \(A\in\mathcal A_p\), let
\(\widetilde A\) be its smooth projective normalization and let
\(q_A=Q|_{\widetilde A}:\widetilde A\to\mathbb P^1_Q\). This is a nonconstant
finite map; all its ramification lies over
\(S_A=\widetilde A\setminus\nu_A^{-1}(U)\), where \(\nu_A:\widetilde A\to X\)
is the normalization map. Writing \(d_A=\deg q_A\),
\(r_A=\#q_A^{-1}(\infty)\), and \(g_A=g(\widetilde A)\), Riemann–Hurwitz
therefore gives the special-fibre identity
\[
\boxed{\sum_{\substack{z\in S_A\\q_A(z)\ne\infty}}(e_z-1)
=d_A+r_A+2g_A-2.}
\tag{RH-p}
\]
This is genuine source information at each finite \(p\): unlike generic-fibre
RH-P, it includes each special affine component and its actual boundary marks,
including contacts with vertical boundary curves. It follows from polynomiality
and the nowhere-vanishing differential on the entire affine fibre. It does not
determine the \(c_V\)'s or provide a uniform bound on \(k_{D_0}\).

In fact, multiplying (VS) by the fibre multiplicities and summing over every
component \(C\subset F_p\) makes all vertical terms vanish, since
\(V\cdot F_p=0\). The horizontal intersections become \(D\cdot F_p=d_P(D)\)
and \(E\cdot F_p=d_P(E)\). The result is precisely the generic RH-P degree
identity
\[
\sum_Dd_P(D)k_D-\sum_E(q_E+1)d_P(E)=2\sum_i(g_i-1).
\tag{6}
\]
So the special component equations contain a new distribution of the relative
canonical class, but their weighted total contains no vertical correction.

## Exact no-go residual and scope

Choose any complete-fibre component \(C\) with \(D_0\cdot C>0\); such a
component exists because \(D_0\) maps nonconstantly to the base. Rearranging
(VS) gives the exact residual
\[
k_{D_0}(D_0\cdot C)=2p_a(C)-2-C^2
-\sum_{D\ne D_0}k_D(D\cdot C)
+\sum_E(q_E+1)(E\cdot C)-\sum_{V\in\mathcal V_p}c_V(V\cdot C).
\tag{7}
\]
Consequently, a uniform bound on \(k_{D_0}\) from this specialization route is
equivalent, for such a component \(C\), to a uniform upper bound on the
right-hand boundary residual in (7) after division by \(D_0\cdot C\). The
generic RH-P identity, the generic relative Picard classes, and the rational
strong-common control do not specify that residual: restriction to the generic
fibre forgets every vertical divisor, while (3) relates the vertical
coefficients to the remaining special-fibre data without bounding them.
This is the exact unresolved source adapter at UFC_SIGN. The calculation
proves no bound and does not show that arbitrary \(c_V\)-vectors occur on
actual sources.

Thus polynomiality adds real specialization content—(VS), (5), and (RH-p)—
but the implication “generic RH-P plus specialization automatically bounds
\(k_{D_0}\)” is not established. Proving it requires precisely the missing
source-global bound on (7), using the same polynomial pair and its complete
boundary. No JC2 or sign conclusion follows.

## Package fields

- **Exact first gap:** control the right side of (7), uniformly for actual
  polynomial Keller sources, from the full vertical coefficient vector and
  marked incidence at every critical finite \(P|_{D_0}\) value.
- **Cheap falsifier:** resolve the already-used rational strong-common
  full-J family at \(n=2,3\) over \(p=4t_0/3\), \(t_0^4=3\), enumerate the
  \(A,V,m_V\), and compute \(c_V\). Any consequence claimed from only the
  relative-divisor/fibre-intersection identities must survive those cases;
  this tests only the weaker lattice implication, not polynomial-source
  claims.
- **Next test:** compute (VS)–(5) for an actual source at one critical value,
  retaining each normalization branch, all \(A\)'s, all \(V\)'s, and all
  horizontal \(D,E\); seek a source-specific estimate on the residual (7).
- **Non-claims:** no actual-source bound on \(k_{D_0}\) or \(c_V\), no
  polynomial realization of the rational control, and no G09/JC2 result.

## Provenance

The input source is pinned in freeze.json; the result and candidate patch are
content-hashed there. Only this package directory is owned by this work.
No PLAN/proof-graph edit, commit, or push was made.
