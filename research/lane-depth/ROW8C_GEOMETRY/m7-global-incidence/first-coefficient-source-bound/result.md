# M7 first transverse coefficient: global-bound audit

**Disposition: NARROWED / no source-level refutation.** The reviewed full
Jacobian gives the exact generic order and the complete finite-point
resolution formula for the first nonzero transverse coefficient. The natural
global candidates tested here—finite-normalizer different, dualizing
base-change, relative Picard, Riemann–Hurwitz, and the whole-source capacity
ledger—do not bound its complete divisor or every \(T_{iB}\). The first
missing datum is a source-derived, componentwise bound for the restricted
different, including singular/conductor and infinity corrections, together
with the complete incidence of individual cubic zeros. No actual Keller
source or counterexample is constructed.

## Claim and exact scope

Fix the hypothetical original m=7 polynomial pair \(F=(P,Q)\) with
\(J(P,Q)=1\), its actual finite normalizer \(\pi:Y\to\mathbb A^2_{P,Q}\),
the actual third component \(\Gamma_3\), and **every** actual prime
\(B\mid\Gamma_3\). Keep the same source coordinates, common target frame,
normalizations, residue degrees \(\delta_B\), and signs
\(a_B=v_B(xy)\). The cubic ledger is
\[
\delta_B d_i=3I_{iB}+T_{iB},\qquad i=0,1,
\]
where \(T_{iB}\) contains every retained-source, other-missing, and
resolution-exceptional intersection with its multiplicity.

The attempted claim is an upper bound, derived from this same source and
full \(J\), on the complete divisor of the first nonzero transverse
coefficient of \(dP\wedge dQ\) along each \(B\), strong enough to control
\(q'_B\) at line roots and every \(T_{iB}\). This packet establishes no such
bound. Its no-go is limited to the stated different/Picard/RH/capacity and
elimination routes; it does not refute a stronger theorem using additional
source data.

## Exact Wronskian order, with every sign of \(a_B\)

At the generic point of an actual \(B\), let \(u\) be a uniformizer and let
\(\rho_B=\operatorname{ord}_B(\pi^*\Gamma_3)\) be its normal ramification
index. For a separating residue parameter \(\xi\), write
\[
H\circ\pi=u^{\rho_B}C(u,\xi),\qquad
\xi\circ\pi=\xi_B+O(u),\qquad C(0,\xi)\ne0.
\]
The target coordinate change to \((H,\xi)\) has unit Jacobian generically,
so \(\pi^*(dP\wedge dQ)\) has exact \(u\)-order \(\rho_B-1\).

Write \(x=u^mX,\ y=u^nY\) with \(X,Y\) units and
\(a_B=m+n=v_B(xy)\), with no sign assumption. Then
\[
\begin{aligned}
\mathcal W_B&=(\partial_u x)\,d_By-(\partial_u y)\,d_Bx
              =(\partial_uP)\,d_BQ-(\partial_uQ)\,d_BP,\\
\mathcal W_B&=u^{a_B-1}\mathcal L_B(u),\\
\mathcal L_B(u)&=(mX+u\partial_uX)d_BY-(nY+u\partial_uY)d_BX.
\end{aligned}
\]
The coefficients of \(\mathcal L_B\) are regular formal coefficients. Its
first nonzero coefficient is therefore at index
\[
r_B=\rho_B-a_B\ge0.
\]
For \(a_B>0\), \(a_B=0\), and \(a_B<0\), the same order identity applies;
when \(a_B\le0\), the apparent earlier negative powers cancel because the
target form is regular. This proves the index and its nonnegativity, but no
upper bound on \(r_B\). In particular, the positive-\(a_B\) capacity does
not cover the nonpositive signs.

## What the resolved point formula controls

Resolve \(\Gamma_3\), normalize the main base change, and resolve the source
base change. For every finite point \(b\in\widetilde B\), let \(s_b\) be
the ramification index of the curve map \(q_B\), let
\(\nu_{\xi_b}\) be the order of the target-resolution Jacobian along the
resolved curve, and put
\[
\chi_{B,b}^{\Gamma_3}=\sum_{D\ne\widehat B}m_D I_b(\widehat B,D).
\]
The sum includes every other retained or missing component and every source
resolution exceptional divisor through \(b\). With
\(k_p=\operatorname{ord}_{\xi_b}(p-x_*)\), the reviewed formulas are
\[
\begin{aligned}
\operatorname{ord}_b\Lambda_B&=
  \chi_{B,b}^{\Gamma_3}+s_b-1+s_b\nu_{\xi_b},\\
\operatorname{ord}_b(dQ_B)&=s_b-1+s_b\operatorname{ord}_{\xi_b}(q'),\\
\operatorname{ord}_b(P_B-x_*)&=s_b k_p.
\end{aligned}
\]
They retain singular-image corrections, finite branches, and source
exceptionals on this resolved chart. They do not bound \(\chi\), identify it
with the P-line correction or a cubic-ledger term, or bound \(q'\) at line
roots. A complete divisor comparison also needs the compactified
contributions at infinity.

At a singular point of \(B\), the full-normalizer ideal result gives the
exact normalization correction. For
\(A=\mathcal O_{B,y}\), its semilocal normalization \(\bar A\), conductor
quotient \(C=\bar A/A\), and \(J=(\Delta_B,R(Q_B))A\),
\[
0\to (J\bar A\cap A)/J\to A/J\to\bar A/J\bar A\to C/JC\to0.
\]
Thus the normalized branch lengths do not determine the singular-point
length without both contraction excess and conductor defect. Their values
are not supplied for actual \(B\).

## Global-invariant attempts and their exact limits

**Full-normalizer different.** The actual finite normalizer is finite flat
of rank \(\mu=[\mathbb C(x,y):\mathbb C(P,Q)]\). The relative dualizing
module \(\operatorname{Hom}_R(A,R)\), and separately the Kähler different
as \(\operatorname{Fitt}_0\Omega_{A/R}\), commute with base change to the
whole possibly nonreduced \(\Gamma_3\)-fiber. This does not select one
normalized \(B\). On the good Gorenstein–Cartier locus only, adjunction gives
the normalized component ramification formula
\[
R_{\bar q_B}|_U\sim
 \nu_B^*((D_\pi+B-\pi^*\Gamma_3)|_B)|_U
 -C_B|_U+\bar q_B^*C_{\Gamma_3}^{\rm cond}|_U.
\]
At the generic point the different contribution cancels:
\((\rho_B-1)+1-\rho_B=0\). The formula leaves the finite bad
non-Gorenstein/non-Cartier locus, conductor orders, and infinity correction
uncomputed. It is an identity on \(U\), not an upper estimate for
\(\operatorname{div}(\Lambda_B)\).

**Picard and Riemann–Hurwitz.** Under the frozen actual-source completion,
\(\bar B\simeq\mathbb P^1\), so \(\operatorname{Pic}^0(\bar B)=0\).
For \(\Xi_B=\bar q_B^*(\infty)\), the complete cubic class equation
\[
[3I_{iB}+T_{iB}]=d_i[\Xi_B]
\]
is exactly the scalar degree ledger. The global Weil-class relation is just
the principal-divisor identity with the complete residual class left
unknown. Riemann–Hurwitz does give the complete equality
\(\deg R_{\bar q_B}=2\delta_B-2\), including infinity, but
\(\delta_B\) is unbounded in the current evidence and this only accounts
for the \(s_b-1\) part of the finite-point formula.

**Whole-source capacity.** The exact normalizer identities are
\[
\mu=\sum_{Z\mid\Gamma_3}\rho_Z f_Z,
\qquad
\sum_Z(\rho_Z-a_Z)f_Z\ge0,
\qquad
\sum_{B:a_B>0}a_B\delta_B\le\mu.
\]
They keep all retained and missing primes; none bounds \(\mu\), and the
last inequality gives no control for \(a_B\le0\). Summing the complete
cubic ledgers gives
\[
\sum_B T_{iB}+3\sum_B I_{iB}
 +d_i\sum_{Z\,\mathrm{retained}}\rho_Zf_Z
 +d_i\sum_B(\rho_B-1)\delta_B=d_i\mu.
\]
This is an exact all-component identity, with every term retained, but its
right side is \(\mu\)-dependent. The per-prime cap
\(T_{iB}\le(6n-1)\delta_B-3I_{iB}\) also scales with \(\delta_B\).
The CAP estimate \(C(P)\ge4+2n\sum_{B:a_B>0}a_B\delta_B\) has no reviewed
upper bound on \(C(P)\).

## Precise no-go boundary and missing source datum

Eliminating \(Y\) gives
\(\operatorname{Res}_Y(g_0,g_1)=c^2(X-x_*)^2\). Hence on actual \(B\)
the two cubic restrictions have no common zero off \(P_B=x_*\), and the
ideal \((h_i,\Delta_B)=(R(Q_B),\Delta_B)\) fixes their common scheme on
that line. This does not bound either individual off-line divisor.
The fixed m=7 target-curve family with \((p,q)=(z^2,z^3+z)\) and
\(z=t^k\) has \(4k\) off-line zeros of each cubic restriction. It proves
that the target equations and finite curve cover alone have no uniform
degree bound. It has no original Keller pair or actual normalizer prime,
so it is not a source-level counterexample.

The first missing source datum is a complete, source-derived restriction
of the relative different to every normalized actual \(B\), with its
component decomposition and an independent bound for the resulting
divisor. It must evaluate all \(\chi_{B,b}^{\Gamma_3}\), the
non-Gorenstein/non-Cartier and normalization-conductor corrections, every
finite branch, target-resolution term, and every point at infinity. To
control the ledger it must additionally give the same-source incidence of
each individual \(g_i\circ\pi\) zero with \(M_i\), every other retained or
missing divisor, and every exceptional divisor, retaining all
\(a_B\)-signs and all terms of \(T_{iB}\). A relation that only counts
common line zeros, finite jets, or total Riemann–Hurwitz ramification does
not supply this datum.

The independent polynomial/fiber probe reaches the same gap: it gives only
\(\deg_0(h_i)=\delta_Bd_i\) and \(\deg_0(\Delta_B)=2n\delta_B\), with no
source relation assigning individual off-line zeros. The different-based
probe gives whole-fiber base-change and good-locus adjunction, then stops at
the same component, conductor, bad-point, and infinity corrections. Together
they narrow the missing input to one source-specific object: the complete
componentwise different/incidence divisor with a bound on its full degree.

**Falsifier of this disposition:** an actual m=7 source calculation that
provides that complete componentwise divisor and proves a source-uniform
upper estimate for it would reopen the bound attempt. No existing control
is used as an actual Keller source.

## Cycle record

MODE / RESULT: DISCOVER then FALSIFY; no source-independent bound obtained
from the current invariant package.

CLAIM AND SCOPE: actual m=7 primes over \(\Gamma_3\), the complete
first-transverse-coefficient divisor and every \(T_{iB}\) term.

EVIDENCE: reviewed generic Wronskian order and finite-point formula;
full-normalizer ideal/conductor correction; finite-flat different
base-change; complete degree and CAP ledgers; relative Picard and RH
calculations; target-curve \(4k\) control.

FIRST GAP: componentwise source divisor of the restricted different,
including singular/conductor/bad-point/infinity corrections, with an
independent bound and full individual-cubic incidence.

SURVIVING CONDITIONAL SUFFIX: all displayed order, ideal, base-change, and
complete-ledger identities remain valid at their reviewed scopes.

NON-CLAIMS: no actual-source counterexample, m=7 carrier exclusion, m=9
result, unrestricted row-8c conclusion, or JC2 conclusion.

NEXT DISTINCT ACTION: resume only with a source-derived computation or
inequality for the complete componentwise different/incidence divisor.
