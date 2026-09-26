# Factor-by-factor source filling for the complete nonproper divisor

26 September 2026. **NARROWING; actual factors and their based images remain unknown.**
Consumer: `ROW8C_GEOM_CONSUMPTION`; assigned capsule:
`ROW8C_GEOMETRY/m9-all-source-obstruction/nodal-monodromy`.

Fix the actual (hypothetical) plane Keller map (F=(P,Q):\mathbb A^2\to\mathbb A^2),
with (J(P,Q)=c\in\mathbb C^*\), and its complete reduced nonproper-value divisor

\[
 S=\bigcup_{\ell=1}^r V(d_\ell),
\]

where the (d_\ell\) are pairwise nonassociate irreducible equations. This includes
every retained and missing affine prime; source infinity is not included in (S).
For each component form the actual polynomial pullback and its factorization

\[
 d_\ell(P,Q)=u_\ell\prod_{j=1}^{n_\ell} f_{\ell j}(x,y),
 \qquad u_\ell\in\mathbb C^*.
 \tag{1}
\]

Every product in (1) is nonempty: (F) is dominant, so a nonconstant (d_\ell)
cannot pull back to a constant. The factors (f_{\ell j}) are pairwise distinct
and occur with multiplicity one. Indeed, (dF) is invertible everywhere, and
at the generic smooth point of a target component the target equation is a local
coordinate. Its pullback is therefore a local coordinate transverse to each
source component. Each (V(f_{\ell j})) maps dominantly to (V(d_\ell)), since
(F) is quasi-finite (the invertible differential makes its fibers discrete).
This uses the unchanged exact Jacobian and actual (P,Q), not a replacement
source or a target-only curve model.

Let
\[
 X^\circ=\mathbb A^2\setminus\bigcup_{\ell,j}V(f_{\ell j})=F^{-1}(U),
 \qquad U=\mathbb A^2\setminus S.
\]
Choose one (x_0\in X^\circ), put (u_0=F(x_0)), and use this as the common
source/target base frame. For every factor choose a smooth point (p_{\ell j})
away from the other factors and a path \(\sigma_{\ell j}\) in (X^\circ\) from
(x_0) to a small normal circle at (p_{\ell j}). The based source meridian is
\[
 m_{\ell j}=\sigma_{\ell j}\,\partial N(V(f_{\ell j}))\,\sigma_{\ell j}^{-1}.
 \tag{2}
\]
All paths start at the same (x_0); their images under (F) start at the same
(u_0). The image loop is the correspondingly transported positive meridian of
(V(d_\ell)), so (2) is exactly a fixed-sheet lift in the source-cover
stabilizer, with its conjugator determined by (F\circ\sigma_{\ell j}).
The factors, points, and paths must be the actual ones; target group words alone
do not specify them.

General position in the smooth surface \,\(\mathbb A^2\) gives the exact
filling presentation
\[
 \pi_1(X^\circ,x_0)\big/\big\langle\!\big\langle
 m_{\ell j}:1\le\ell\le r,\ 1\le j\le n_\ell
 \big\rangle\!\big\rangle
 =\pi_1(\mathbb A^2,x_0)=1.
 \tag{3}
\]
Equivalently, under the degree-\(\mu\) covering (X^\circ\to U), the sheet
stabilizer is the group on the left before filling, and (2) lists precisely
the source-divisor meridians whose filling kills it. Thus an exact proposed
action plus an actual factor/path assignment can be rejected by any nonzero
quotient character after these meridians are killed. A zero abelianization alone
does not certify (3).

## Limit of this construction

Equations (1)--(3) make the source filling subgroup concrete in terms of the
actual polynomial pair and the complete divisor, and enforce one common based
frame. They do not compute any (f_{\ell j}), any access-path image, or any
permutation from the currently available carrier: neither (P,Q) nor the full
component list/equations of (S) are specified in the capsule. In particular,
the known degree-27 character computation fills the candidate's 18 fixed nodal
meridians, but it does not identify those with all factors (1) for an actual
source; it remains a rejection of that abstract descended action only. Filling
every fixed sheet of every target meridian is a permissive superset of (2), and
the resulting character test is useful for a candidate, but it cannot prove a
uniform exclusion of all admitted actions without the actual factor/path data.

**Disposition:** exact general source-filling identity and multiplicity-one
factorization established; actual factor list, common-path permutation images,
and a uniform nonzero character remain blocked by missing source data. No m=9
exclusion or JC2 conclusion is claimed.
