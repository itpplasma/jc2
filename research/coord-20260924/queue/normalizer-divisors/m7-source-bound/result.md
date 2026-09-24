# m=7 source-normalizer line-divisor budget

24 September 2026. **AUTHOR-PROOF; fresh independent review requested.**
This narrows the m=7 source-to-target bridge. It gives exact restrictions
on the actual normalizer, but no actual-source intersection upper bound or
row-8c exclusion.

## Exact claim and carrier

Fix one hypothetical original polynomial Keller pair
\(F=(P,Q):\mathbb A^2_{x,y}\to\mathbb A^2_{P,Q}\), with \(J(P,Q)=1\),
its actual finite normalizer \(\pi:Y\to\mathbb A^2_{P,Q}\), and the same
original plane as the retained open subset of \(Y\). Assume the reviewed
split first-free chart and same-output complete active-projection condition:
\[
t=xy,\quad x=(1+ts)t^{-2},\quad y=t^3(1+ts)^{-1},\quad
P=t^{-2}[s(s-1)]^2+O(t^{-1}),\quad n_P(W)\ge2
\]
for every active image \(W\). Retain every active component and every
missing prime. The two actual first-exceptional primes \(M_0,M_1\) lie over
\(s=0,1\). Each has \((e,f)=(3,1)\) and \(a_{M_i}=v_{M_i}(xy)=1\);
its image \(\Gamma_i\) is active with \(n_P(\Gamma_i)=2\), and
\(\Gamma_0\ne\Gamma_1\). Let \(\Gamma_3\) be any further actual active
component, distinct from both, with Chau normalization
\[
\nu_3(\xi)=(p(\xi),q(\xi)),\qquad
\deg p=2n,\quad \deg q=3n,\quad
\operatorname{lc}(q)^2/\operatorname{lc}(p)^3=\lambda^2.
\]
Use the common target frame of the source. Under the reviewed simultaneous
gluing, write the actual marked equations as
\[
g_i(X,Y)=(Y-\theta X-\zeta)^2-
 \lambda^2(X-\beta_i)(X+\alpha+\beta_i/2)^2.
\]
The m=7 stratum is \(d:=\beta_1-\beta_0\ne0\) and
\(A:=\alpha+3(\beta_0+\beta_1)/4\ne0\). Set
\[
K=\alpha^2+\alpha(\beta_0+\beta_1)
  +\tfrac14(\beta_0^2+\beta_0\beta_1+\beta_1^2),\quad
x_*=-K/A,\quad c=\lambda^2dA\ne0.
\]
Then the exact source-frame identity is
\[
\boxed{g_1-g_0=c(X-x_*)}. \tag{1}
\]
This is a necessary condition on the same actual pair, not an admission
claim for arbitrary row 8c. On \(\widetilde\Gamma_3\), it gives
\(h_1-h_0=c(p-x_*)\), of degree exactly \(2n\), and therefore
\(\max_i d_i\ge2n\). This is the m=7 lower bound; the unavailable
\(5n\) inference is not used.

## Actual finite-normalizer identities

For each actual missing prime \(B\subset Y\setminus\mathbb A^2\)
dominating \(\Gamma_3\), let
\(q_B:\widetilde B\to\widetilde\Gamma_3\simeq\mathbb A^1\) be the
induced finite map and \(\delta_B=\deg q_B=f_B\). Put
\[
h_i=g_i(p,q),\qquad d_i=\deg h_i,
\]
with degree zero allowed for a nonzero constant. Since \(\Gamma_3\) is
distinct from \(\Gamma_i\), neither \(h_i\) is identically zero. Finite
pullback gives, with all multiplicities,
\[
\deg\operatorname{div}_0((g_i\circ\pi)|_{\widetilde B})
   =\delta_B d_i.                                           \tag{2}
\]
Equation (1) separately gives the m=7 line-divisor identity
\[
\deg\operatorname{div}_0((P\circ\pi)|_{\widetilde B}-x_*)
   =\deg q_B^*\operatorname{div}_0(p-x_*)=2n\delta_B,
\]
and this is exactly the zero divisor of
\((g_1-g_0)\circ\pi|_{\widetilde B}\), up to the unit \(c\). It is not
either divisor in (2): its points can have a nonzero common value of
\(g_0\) and \(g_1\).

The actual source determines the full divisor on the right of (2). On a
common smooth resolution near its finite support, write
\[
\operatorname{div}_0(g_i\circ\pi)=\sum_D m_{i,D}D.
\]
The sum includes retained-source components, every missing prime, and all
exceptional components of the total transform. Restriction to
\(\widetilde B\) gives
\[
\delta_Bd_i=
 \sum_{b\in\widetilde B}\sum_{D\ni b}m_{i,D}I_b(\widetilde B,D)
 =3I_{i,B}+T_{i,B},\qquad T_{i,B}\ge0.                 \tag{3}
\]
Here \(I_{i,B}\) is the intersection with the strict transform of the
named \(M_i\), and \(T_{i,B}\) retains every other term, including
exceptional terms created while resolving an intersection with \(M_i\).

For this m=7 carrier the coefficient three follows directly from the
actual source chart. On \(M_i\), put \(s=i+tw\). Then
\[
dx\wedge dy=-\frac{t^2}{1+t(i+tw)}dt\wedge dw.
\]
The actual restriction \(P|_{M_i}=v^2+\beta_i\) has nonzero \(w\)-derivative
generically. With \(Z=g_i(P,Q)=t^ku\), the target Jacobian of the coordinates \((P,g_i)\) with respect to \((P,Q)\) is \(\partial_Qg_i\), a unit generically on the
reduced cubic. Thus \(dP\wedge dZ\) has exact \(t\)-order two. Its source
expansion has leading term
\(-kP_w(0,w)u(0,w)t^{k-1}\), so \(k-1=2\) and
\(\operatorname{ord}_{M_i}(g_i\circ\pi)=3\). This proves the only
coefficient isolated in (3); it does not identify \(M_i\) with all
components of the pullback.

## Full-source bound and its limit

The independently reviewed positive-\(xy\) capacity identity uses the
whole original polynomial \(P\):
\[
C(P):=W(P)-\deg P(x,0)-\deg P(0,y)
 =\sum_{Z\text{ missing},\ a_Z=v_Z(xy)>0}
     a_Z f_Z n_P(W_Z).
\]
The actual \(M_0,M_1\) contribute \(2+2=4\). Every actual prime \(B\)
over \(\Gamma_3\) has \(f_B=\delta_B\) and \(n_P(\Gamma_3)=2n\).
Keeping all other primes in the sum therefore yields the genuine source
bound
\[
\boxed{C(P)\ge4+2n\sum_{B\to\Gamma_3,\ a_B>0}a_B\delta_B.} \tag{4}
\]
Equivalently, the total positive-\(xy\) weight of the m=7 line divisors
on these primes is at most \(C(P)-4\). Formula (4) does not bound primes
with \(a_B\le0\), and \(C(P)\) is not bounded by the reviewed chart.
Most importantly, (4) controls \(\delta_B\) only through the sign and
weight \(a_B\); it does not bound \(d_i\) or the residual \(T_{i,B}\).
The exact source ledger (3) has no reviewed estimate on those terms.

## Exact curve-level hostile control

The following control falsifies an equation-only identification of the
line divisor with either cubic-intersection divisor. Take
\[
(\lambda,\theta,\zeta,\alpha,\beta_0,\beta_1)=(1,0,0,0,0,1),
\quad (p,q)=(z^2,z^3+z).
\]
The marked cubics are
\(g_0=Y^2-X^3\) and
\(g_1=Y^2-(X-1)(X+1/2)^2\). They are distinct and in the m=7 stratum
(\(A=3/4\)); the birational third curve has degrees \((2,3)\), common
leading ratio one, and \(z=q/(p+1)\). Direct substitution gives
\[
h_0=2z^4+z^2,\qquad h_1=2z^4+\tfrac74z^2+\tfrac14,
\qquad h_1-h_0=\tfrac34z^2+\tfrac14.
\]
Both cubic-intersection divisors have degree four. The two zeros of the
line divisor satisfy \(z^2=-1/3\), where \(h_0=h_1=-1/9\), so neither
point is a cubic intersection. This exactly shows that the m=7 target
equations and the \(2n\) line-divisor count alone do not identify or upper
bound either \(d_i\). It is only a target-curve control: it has no
original-plane Keller pair, full finite normalizer, or actual prime
incidence, and is not an actual-source counterexample.

## Exact scope, first gap, and next test

**Closest hostile control:** the curve above is the exact m=7 target profile.
The reviewed CAP support control has \(C(P)=8\) under its stated
multichart support conditions, but fails the Keller condition. It cautions
against treating those support conditions as an upper capacity bound. Neither
control is an actual Keller source.

**First gap:** there is no reviewed source theorem identifying the zero
scheme of \((P-x_*)|_{\widetilde B}\) with zeros of either \(g_i|_{\widetilde B}\),
or bounding the complete residual \(T_{i,B}\) in (3). Etaleness gives
multiplicity one at an existing retained-source point; it supplies neither
such a point above each boundary value nor an exhaustive divisor map from
\(F^{-1}(g_i=0)\) to \(\nu_3^*(g_i=0)\). The source still has to supply,
for every actual \(B\), the full incidence of \(B\) with \(P=x_*\) and
with every retained, missing, and exceptional component over both marked
cubics, together with \((a_B,\delta_B)\). This is the first missing input;
no actual-source obstruction follows from (1)–(4).

**Cheapest falsifier of the proposed bridge:** in the exact m=7 curve
control, test the two roots \(z^2=-1/3\) of \(g_1-g_0\); both cubic
restrictions equal \(-1/9\), not zero. A proposed implication that these
line-fibre points are cubic intersections is already false at the target
curve level. This does not falsify a stronger theorem using the full
original source.

**Next test:** for each actual \(B\to\Gamma_3\), derive the complete common-
resolution incidence table for \(P-x_*\), \(g_0\circ\pi\), and
\(g_1\circ\pi\). Keep the known coefficient-three \(M_i\) term separate,
then prove a source estimate on \(T_{i,B}\) or exhibit a relation between
its zero scheme and the P-line divisor. Record every sign \(a_B\) so CAP
(4) applies to exactly its stated positive-\(xy\) sector.

**Consumer:** `NORMALIZER_DIVISOR_BRIDGE`, specifically the m=7 affine
intersection/residue-degree budget. This does not close the m=9 consumer or
unrestricted row 8c.

**Disposition and sharpness:** NARROWED, not source-refuted. Before: L2,
unknown residue-map degrees and nonmarked intersections. After: L3, the m=7
line divisor, actual full-normalizer pullback equation, coefficient-three
term, and positive-\(xy\) residue-degree cap are explicit. Information
removed: the proposed identification of the m=7 P-line divisor with either
cubic-intersection divisor is false at the target-curve level. The actual
source residual remains open; wall: unknown.

**Non-claims:** no actual Keller source is built or refuted; no upper bound
on \(d_i\) is proved; no all-prime correspondence, m=9 result, arbitrary
row-8c admission/exclusion, or JC2 conclusion follows.

## Pinned sources and ownership

The working base is recorded in `freeze.json`. Exact source carrier and
reviewed scope come from:

- archived split application, Theorem RM proof, and its independent review
  at commit `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`;
- `research/coord-20260924/strategy-execution/ROW8C-MULTICHART-GLUING/`
  result and independent review;
- `research/coord-20260924/strategy-execution/row8c-intersection-budget/`
  result and PASS-WITH-SCOPE review;
- `research/coord-20260924/row8c-actual-adapter/` and
  `row8c-global-active-support/` proof/review pairs;
- `research/coord-20260924/strategy-execution/row8c-third-component-geometry/`
  result and independent review, including its local Chau application audit.

Owned output: `research/coord-20260924/queue/normalizer-divisors/m7-source-bound/`.
No PLAN, proof-graph, source, or unrelated worktree path is changed.
