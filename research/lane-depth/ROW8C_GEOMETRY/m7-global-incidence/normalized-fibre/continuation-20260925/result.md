# m=7 line-root incidence and paired residual overlap

25 September 2026. **AUTHOR-PROOF, pending independent review; scoped to the
reviewed actual m=7 carrier and its common embedded resolution.** This derives
a pointwise relation between the common line scheme and both non-marked cubic
residuals. It does not bound that scheme uniformly or close the source class.

## Frozen carrier and notation

Use the immutable target contract
\(R_0=\mathbb C[P,Q]\subset S=\mathbb C[x,y]\),
\(K=\operatorname{Frac}(R_0)\), \(L=\operatorname{Frac}(S)\), and
\(\mu=[L:K]\). Let \(A\) be the integral closure of \(R_0\) in \(L\),
\(X=\operatorname{Spec}(S)=\mathbb A^2_{x,y}\), and
\(Y=\operatorname{Spec}(A)\), with finite normalizer map
\(\pi:Y\to\operatorname{Spec}(R_0)=\mathbb A^2_{P,Q}\). The inclusion
\(A\hookrightarrow S\) gives the actual Keller lift \(\iota:X\to Y\).
In this frozen source packet its image is the retained open original plane.
Fix one actual original polynomial Keller pair \((P,Q)\) in the reviewed
m=7 split-chart carrier, with \(J(P,Q)=1\), its two actual
first-exceptional marked primes \(M_0,M_1\), and every actual missing normalizer prime
\(B\to\Gamma_3\), all in the same reviewed target frame. Each \(M_i\)
has missing-sheet degree \(e_{M_i}=3\), residue degree \(f_{M_i}=1\),
and signed source coefficient \(a_{M_i}=v_{M_i}(xy)=1\). Other
retained, missing, and exceptional primes remain in the complete residual ledger. Here \(B\) is the
local m=7 notation for a prime divisor of \(Y\), not the immutable target's
symbol \(B\) for the Keller-lift image in \(D(S)\), and not the normalization
ring \(A\). For each such prime retain its residue/projection
degree \(\delta_B=f_B=\deg(\widetilde B\to\widetilde\Gamma_3)\), signed source
coefficient \(a_B=v_B(xy)\), and complete residual ledger. Neither
\(\delta_B\) nor \(a_B\) is identified with \(\mu\). The pointwise result
does not reweight or discard any prime or sign. Its common embedded
resolution is a proper birational map \(\rho:\mathcal X\to Y\) resolving
the indicated divisors, and all branch labels refer to points above the
same point of \(Y\), not just equal target values.
In target polynomial variables \(X,Y\), the exact equations are
\[
 g_1(X,Y)-g_0(X,Y)=c(X-x_*),\quad c\ne0,\qquad
 R(Y)=g_0(x_*,Y)=g_1(x_*,Y),
\]
with the exact common-frame cubics
\[
g_i(X,Y)=(Y-\theta X-\zeta)^2
 -\lambda^2(X-\beta_i)(X+\alpha+\beta_i/2)^2,
\]
and the m=7 conditions \(d=\beta_1-\beta_0\ne0\) and
\(A_{\rm m7}:=\alpha+3(\beta_0+\beta_1)/4\ne0\). The frozen source
packet calls this scalar \(A\); it is distinct from the normalization ring
\(A\) fixed above. It also calls the following chart scalar \(K\),
which is distinct from the fraction field \(K\):
\[
K_{\rm m7}=\alpha^2+\alpha(\beta_0+\beta_1)
 +\tfrac14(\beta_0^2+\beta_0\beta_1+\beta_1^2),\quad
 x_*=-K_{\rm m7}/A_{\rm m7},\quad c=\lambda^2dA_{\rm m7}.
\]
Here \(\deg R=2\), including a possible double root. On the normalization
\(\widetilde B\), put
\[
 \Delta_B=P_B-x_*,\quad h_i=g_i(P_B,Q_B),\quad
 s_b=\operatorname{ord}_b\Delta_B,\quad
 r_b=\operatorname{ord}_bR(Q_B),\quad
 u_{i,b}=\operatorname{ord}_b h_i,\quad \ell_b=\min(s_b,r_b).
\]
If \(Q_B(b)=\omega\) is a root of \(R\), keep its root multiplicity
\(m_\omega\) and branch order \(e_b=\operatorname{ord}_b(Q_B-\omega)\) separate:
\(r_b=m_\omega e_b\). At a root-valued labelled fibre boundary point
\(\gamma\), its fibre order
\(e_{j,\gamma}=\operatorname{ord}_\gamma(\bar Q_j-Q_B(b))\) and cubic
restriction order \(m_\omega e_{j,\gamma}\) are not the B/fibre contact
\(I_b(\widehat B,\widehat C_{j,\gamma})\) or the B-order \(r_b\).
Every \(I_b(\widehat B,\widehat C)\) below is a local intersection/contact
length on the resolved surface, not the source intrinsic excess \(I=\sum(\operatorname{mult}(\beta)-1)\).
The exact source-ideal identities give
\[
 (h_i,\Delta_B)=(R(Q_B),\Delta_B),\qquad
 (h_0,h_1)=(R(Q_B),\Delta_B),
\]
so \(\min(u_{0,b},u_{1,b})=\ell_b\) and each \(u_{i,b}\ge\ell_b\).
This is equality of the restricted common ideal only; it is not equality or
containment of the complete divisors \(\operatorname{div}(h_i)\) and
\(\operatorname{div}(\Delta_B)\), and it leaves off-line cubic zeros open.
The local m=7 ledger is
\[
 u_{i,b}=3m_{i,b}+\tau_{i,b},\qquad
 m_{i,b}=I_b(\widehat B,\widehat M_i),\quad \tau_{i,b}\ge0,
\]
where
\(\tau_{i,b}=\sum_{D\ne\widehat M_i}m_{i,D}I_b(\widehat B,D)\)
retains every other retained-source, missing, and exceptional component.
The complete line formula is
\[
 s_b=\sum_{(j,\gamma)\in\mathcal C_B(b)}
 I_b(\widehat B,\widehat C_{j,\gamma})+\kappa_b,
\]
where
\(\kappa_b=\sum_V\nu_VI_b(\widehat B,\widehat V)
+\sum_E\epsilon_EI_b(\widehat B,E)\); all vertical-missing and
exceptional coefficients are retained.
The fibre labels are a retained affine-fibre subunion of the full
\(\Delta\)-support; \(\kappa_b\) keeps the complementary vertical-missing
and exceptional terms, so the formula never infers full-divisor containment.

The exact frozen Chau carrier is also retained: its normalization is
\(\nu_3(\xi)=(p(\xi),q(\xi))\), with \(\deg p=2n\), \(\deg q=3n\), and
\(\operatorname{lc}(q)^2=\lambda^2\operatorname{lc}(p)^3\), and
each actual \(\widetilde B\) maps finitely to
\(\widetilde\Gamma_3\simeq\mathbb A^1_\xi\) by a map \(q_B\) of degree
\(\delta_B\). Thus \(P_B=p\circ q_B\), \(Q_B=q\circ q_B\), and the line
and root divisors are finite, with
\(\deg\operatorname{div}_0(\Delta_B)=2n\delta_B\) and
\(\deg\operatorname{div}_0(R(Q_B))=6n\delta_B\). In particular
\(L_B=\deg G_B\) is finite on \(\widetilde B\), with
\(0\le L_B\le2n\delta_B\). This degree statement concerns the normalized
prime's finite map; it does not identify \(\delta_B\) with the full
normalizer degree \(\mu\) or with any branch order.

The actual carrier has \(\Gamma_3\) distinct from each marked cubic and from
the line \(\{P=x_*\}\): \(P|_{\Gamma_3}\) has positive degree. Thus \(B\) is
a component of neither \(\operatorname{div}(\Delta)\) nor
\(\operatorname{div}(h_i)\). Since \(\pi\) is finite, each nonexceptional
prime over \(P=x_*\) maps onto that line, so \(Q\) is nonconstant on it and
\(R(Q)\), hence \(h_i|_{P=x_*}\), is not identically zero. The same holds for
every affine-fibre component. These are properties of the frozen actual
carrier, not extra conjectural source hypotheses. The marked \(M_i\) is a
component of \(\operatorname{div}(h_i)\) but not of
\(\operatorname{div}(\Delta)\): its image is the distinct active
\(\Gamma_i\) of P-degree two (with \(\Gamma_0\ne\Gamma_1\)), whereas
\(P=x_*\) is a line. Likewise the
actual fiber components are smooth and reduced, and \(Q\) is étale and
nonconstant on each, by the reviewed full-J source-fibre result.

Resolve the normalizer surface and choose a common embedded resolution (or
refine the reviewed one) for the strict transform of \(B\), the full transforms
of \(\Delta\) and both \(h_i\), and every completed affine-fibre component.
Resolution of this finite curve collection is always available for the actual
normalizer. Reapplying the total-transform restriction formula on a refinement
only moves intersection terms into newly created exceptional terms; it drops
none. All strict and exceptional components below are retained. The reviewed
fibre-label correspondence ensures every strict completed affine-fibre branch
through a point is represented in \(\mathcal C_B(b)\).

## Pointwise incidence theorem

For every normalized point \(b\in\widetilde B\) with \(s_b>0\):

1. If \(r_b=0\), then \(u_{0,b}=u_{1,b}=0\) and
   \(\tau_{0,b}=\tau_{1,b}=0\). If a fibre-branch label occurs in
   \(\mathcal C_B(b)\), it is unique, crosses \(\widehat B\) transversely,
   and \(s_b=1,\ \kappa_b=0\). If no label occurs, then
   \(\mathcal C_B(b)=\varnothing\) and \(\kappa_b=s_b\); this retains the
   full vertical-missing and exceptional contribution.
2. If \(r_b>0\), then \(\mathcal C_B(b)=\varnothing\), the entire line
   order is exceptional, \(\kappa_b=s_b\), and
   \(m_{0,b}=m_{1,b}=0\). Hence \(\tau_{i,b}=u_{i,b}\), with
   \[
   \begin{array}{c|c|c}
   & (u_{0,b},u_{1,b}) & \text{paired residual length}\\ \hline
   r_b<s_b & (r_b,r_b) & \min(\tau_{0,b},\tau_{1,b})=r_b=\ell_b\\
   r_b\ge s_b & u_{i,b}\ge s_b,\ \min_i u_{i,b}=s_b
              & \min(\tau_{0,b},\tau_{1,b})=s_b=\ell_b.
   \end{array}
   \]
   In the second row at least one cubic order is exactly \(s_b\).


If \(s_b>0\) and \(r_b>0\), the empty label set describes the strict
fibre components on this common resolution: their full line-order contribution has moved to the
exceptional term \(\kappa_b\), and is not discarded. It does not assert that
the original affine fibre has no completed branch over the target point.

At points with \(s_b=0\), the relation \(h_1-h_0=c\Delta_B\) prevents
both cubics from vanishing, so \(\min(\tau_{0,b},\tau_{1,b})=0=\ell_b\).
Consequently, coefficientwise on \(\widetilde B\),
\[
 \boxed{\ \min(\tau_{0,b},\tau_{1,b})=\ell_b\quad\text{for every }b,\ }
 \qquad
 \boxed{\ \mathsf T_{0,B}\wedge\mathsf T_{1,B}=G_B,\ }
\]
where \(T_{i,B}=\sum_b\tau_{i,b}\) is the full normalized residual degree,
\(\mathsf T_{i,B}=\sum_b\tau_{i,b}[b]\), \(\wedge\) takes coefficientwise
minima, and \(G_B=\operatorname{div}_0(\Delta_B)\wedge
\operatorname{div}_0(R(Q_B))\) is the reviewed common line scheme. In
particular, with \(L_B=\deg G_B\),
\[
 \boxed{T_{i,B}\ge L_B\ (i=0,1),\qquad T_{0,B}+T_{1,B}\ge2L_B.}
\]
All degrees here are lengths on the normalization \(\widetilde B\). They are
not identified with the quotient length on a possibly singular prime \(B\);
any such comparison must retain the conductor correction in the reviewed
source-ideal result.

These inequalities hold for every sign of \(a_B=v_B(xy)\); no prime is
removed from either ledger. The theorem indexes the finite line scheme on
\(\widetilde B\). It does not recode projective points at infinity as finite
branch labels; any infinity terms used by the compactified source or
Wronskian budgets remain in those complete ledgers.

Equivalently,
\[
 G_B=\sum_{\substack{b:\ s_b>0\\r_b>0}}\ell_b[b].
\]
Thus every point of the common line scheme is root-valued; at each such
point its coefficient is supported entirely by one exceptional component
through \(\widehat b\): \(\mathcal C_B(b)=\varnothing\),
\(m_{0,b}=m_{1,b}=0\), the vertical-missing contribution there is zero,
and \(\kappa_b=s_b\). This is a statement about the component through
\(\widehat b\), not every exceptional divisor over its image point.

### Proof

Polynomial division gives \(h_i=R(Q_B)+\Delta_B k_i\), and
\(h_1-h_0=c\Delta_B\). In the DVR \(\mathcal O_{\widetilde B,b}\), the
ideal equalities therefore give \(\min(u_0,u_1)=\ell\) and \(u_i\ge\ell\).
If \(r<s\), the two summands in \(h_i=R+\Delta k_i\) have unequal orders,
so \(u_0=u_1=r\). If \(r\ge s>0\), both orders are at least \(s\), while
\(\operatorname{ord}_b(h_1-h_0)=s\); hence their minimum is exactly \(s\).

Now suppose \(r_b>0\). The image \(y\) of \(b\) lies on both marked cubic
curves, so both \(h_i\) vanish at \(\widehat b\). Each total-transform
support therefore has a component through that point. Neither \(\widehat B\)
nor a completed affine-fibre component is a component of either cubic
pullback: \(B\) maps to the distinct \(\Gamma_3\), and on a fibre \(g_i\)
restricts to the nonzero function \(R(Q_j)\). A fibre label would put
\(\widehat B\), \(\widehat C_{j,\gamma}\), and a cubic-divisor component
through one point, contradicting SNC. Thus the label set is empty.

At \(\widehat b\), the total transforms of \(\Delta\) and each \(h_i\)
have support, while \(\widehat B\) is a third support component. SNC forces
the \(\Delta\)-component and the \(h_i\)-component to be the same component
for each \(i\). It cannot be a nonexceptional vertical or affine-fibre
component: the finite map sends a vertical prime onto \(P=x_*\), where
\(R(Q)\) is not identically zero, and the same nonvanishing holds on each
affine-fibre component. Nor can it be a marked \(M_i\), since \(M_i\) is a
component of \(h_i\) but not of \(\Delta\). It is therefore exceptional;
SNC also makes it the only component of the \(\Delta\)-support meeting
\(\widehat B\) at this point.
It follows that \(\kappa_b=s_b\), \(m_{i,b}=0\), and
\(\tau_{i,b}=u_{i,b}\). This uses the component through \(\widehat b\),
not a claim that every exceptional divisor over \(y\) belongs to either
cubic pullback.

If \(r_b=0\), both \(h_i(b)=R(Q_B(b))\ne0\); their local divisors and
marked intersections are absent. If a fibre label occurs, SNC permits only
one such strict fibre component at \(\widehat b\), crossing \(\widehat B\)
transversely. Its coefficient in the divisor of \(P-x_*\) is one because the
actual Keller fibre is smooth and reduced. No other \(\Delta\)-support component can pass through that point, so \(s_b=1\) and \(\kappa_b=0\).
If there is no label, the complete reviewed line formula gives
\(\kappa_b=s_b\), retaining every vertical-missing and exceptional term.

Finally, if \(s_b=0\), then \(\ell_b=0\); the difference identity means
at least one \(h_i(b)\ne0\), so its residual order is zero. These cases give
the coefficientwise identity. Summing its nonnegative coefficients gives
the two residual bounds.

## Exact local normalization controls

In each control let \(Y=\mathbb A^2_{P,Q}\), \(\pi=\mathrm{id}\), and let
the displayed \(\Gamma_3\) be removed from the source \(U=Y\setminus\Gamma_3\).
The map \(U\to\mathbb A^2_{P,Q}\) is the identity and has Jacobian one. Thus
these controls satisfy the exact m=7 target equations, the full ideal identity
in \(\mathbb C[P,Q]\), and a finite normalizer map, but they are **not**
original-plane Keller sources: \(U\) is the complement of a curve, not all of
\(\mathbb A^2\). They check that the two branch placements permitted by the
theorem are distinct and that root-valued line points use exceptional
correction.

Use
\[
 g_0=Q^2-P^3,\quad g_1=Q^2-(P-1)(P+1/2)^2,\quad
 x_*=-1/3,\quad c=3/4,\quad R(Q)=Q^2+1/27.
\]

**Nonroot, retained-fibre label.** Take the Chau curve
\((p(z),q(z))=(z^2,z^3+z)\). At \(p=x_*\), \(z=\pm i/\sqrt3\),
\(q=\pm2i/(3\sqrt3)\), so \(R(q)=-1/9\), and
\(g_0(p,q)=g_1(p,q)=-1/9\). The line roots are simple; in the identity
normalizer, the target fibre \(P=x_*\) and this boundary curve meet
transversely at the same point. On \(Y\setminus\Gamma_3\), the completed
fibre branch is a label, \(s=1,\kappa=0\), and both cubic orders are zero.

**Root, exceptional-only placement.** Let
\(\omega=i/(3\sqrt3)\), \(a=1/(6\omega)\), and
\[
 p(z)=-1/3+z+z^2,\qquad q(z)=\omega+az+z^3.
\]
This is a finite birational polynomial normalization of degree type
\((2,3)\) with leading ratio one: \(z\) is integral over
\(\mathbb C[p,q]\) from \(p=z^2+z-1/3\), and the two generic
\(p\)-preimages \(z,-1-z\) have distinct \(q\)-values since
\(q(z)-q(-1-z)=(2z+1)(z^2+z+1+a)\not\equiv0\). At \(z=0\),
\[
 \Delta=z+z^2,\quad R(q)=\tfrac13z-\tfrac34z^2+O(z^3),
 \quad g_0(p,q)=-\tfrac1{12}z^2+O(z^3),
 \quad g_1(p,q)=\tfrac34z+\tfrac23z^2+O(z^3).
\]
Thus \((s,r,\ell)=(1,1,1)\) and \((u_0,u_1)=(2,1)\). Locally the
boundary curve is tangent to \(g_0=0\), transverse to \(g_1=0\), and
transverse to the fibre \(P=x_*\). Blowing up the common target point
separates the fibre branch from the boundary branch. The second blowup at
the boundary/\(g_0\)/first-exceptional intersection gives the boundary
point on an exceptional divisor of coefficient one for \(\Delta\), two
for \(g_0\), and one for \(g_1\). The same-resolution fibre label is
empty and \(\kappa=1\). This control has no coefficient-three marked-prime
roster; its displayed local non-marked contributions are therefore
\((\tau_0,\tau_1)=(2,1)\). It exactly realizes
\(\min(\tau_0,\tau_1)=\ell=1\) and illustrates the actual-source rule that
root-point contributions fall in the exceptional residual ledger.

These controls are local/normalization controls only. They do not realize
the full m=7 marked-prime roster, the original source \(\mathbb A^2\), or
an actual Keller counterexample. The missing same-source datum is a global
constraint from that retained original plane which bounds or couples the
exceptional root-line contributions across every actual \(B\), together
with the off-line residual terms and all retained/missing primes.

## First remaining gap and next test

The new result is a paired **lower** bound, not an upper bound on \(T_{i,B}\)
or \(L_B\). The existing bound \(T_{i,B}\le(6n-1)\delta_B-3I_{iB}\),
Wronskian capacity, and positive-\(a_B\) CAP still have no source-uniform
upper bound; the \(a_B\le0\) sector remains. Thus the identity does not
exclude a source or close row 8c.

Compared with the reviewed fixed-incidence DVR control, this rules out its
variable marked contact at a root point, since the actual common-resolution
theorem forces \(m_{i,b}=0\). It still gives no bound on nonmarked exceptional
multiplicities: when \(r_b\ge s_b\), only the smaller residual order is fixed
at \(s_b\). Thus the result does not contradict the Wronskian no-go and
supplies no pointwise upper bound.

**Next distinct test:** derive or falsify an actual-source bound on the
exceptional contact vector at the root-valued B-line points, using the same
normalizer and full branch-labelled incidence table. Keep every actual B,
the signed \(a_B\), both marked components, all retained and other-missing
components, all exceptional coefficients, and all projective infinity terms
in their respective source ledgers. This is separate from bounding the first
transverse Wronskian coefficient. A useful consumer must improve on the
present \(\delta_B\)-scaled degree cap; another line-ideal identity or
unweighted RH count does not.

**Disposition:** scoped local incidence theorem and explicit non-source
controls; independent review pending. No arbitrary row-8c admission,
uniform residual bound, m=7 exclusion, or JC2 conclusion follows.
