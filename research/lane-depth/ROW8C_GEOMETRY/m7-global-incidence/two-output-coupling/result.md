# Two-output Jacobian coupling on an actual m=7 boundary prime

**Disposition: NARROWED / residue-only route blocked at the transverse-jet adapter.**
This records the exact local consequence of the unchanged full Jacobian and the
first missing input needed to turn it into a restriction on the (P=x_*) line
incidence and (Q)-residue derivatives. It is not a source counterexample.

## Frozen scope and claim

Work in the actual m=7 carrier of `ROW8C_M7_SOURCE_NORMALIZER_BUDGET`, with
one original polynomial Keller pair (F=(P,Q)), (J(P,Q)=1), its full finite
normalizer (pi:Y\to\mathbb A^2_{P,Q}), and an actual prime
(B\to\Gamma_3). Keep its normalization parameter, residue degree
(delta_B), and all actual source primes. Use the common-frame cubics
(g_0,g_1), their difference (g_1-g_0=c(P-x_*)), the line-root scheme
((h_0,h_1,Delta_B)=(R(Q_B),Delta_B)), and the complete ledger
\[
\delta_B d_i=3I_{iB}+T_{iB}.
\]
Here \(d_i=\deg(g_i\circ\nu_3)\) on the normalization
\(\nu_3:\widetilde\Gamma_3\to\Gamma_3\), and \(I_{iB}\) is the complete
intersection with the named marked prime \(M_i\).
Here (T_{iB}) retains every retained-source, other-missing, and exceptional
intersection with its multiplicity. Every sign of (a_B=v_B(xy)) is retained.
Write \(\mu=[\mathbb C(x,y):\mathbb C(P,Q)]\) for the finite normalizer
degree. For any prime \(Z\) over \(\Gamma_3\), write \(f_Z\) for its residue
degree and \(\rho_Z\) for its normal ramification index; on a missing B in
this carrier, \(f_B=\delta_B\).

**Claim.** On the smooth generic locus of each actual (B), the full source
Jacobian yields a two-output differential identity, a normal-ramification
inequality, and a residue-Wronskian formula. The latter gives a
\(\mu\)-dependent aggregate capacity for all cubic residuals, but no
source-independent bound on individual off-line zeros or on \(T_{iB}\).
The unresolved input is a divisor bound for the first nonzero transverse
coefficient, together with its singular/exceptional corrections.

## Exact local identity, including valuation signs

At the generic point of (B), choose a uniformizer (u) and a nonzero
C-linear derivation (D) of its residue function field. Write the Laurent
expansions
\[
 x=u^a(X_0+O(u)),\quad y=u^b(Y_0+O(u)),\qquad a=v_B(x),\ b=v_B(y),
\]
with (X_0,Y_0\ne0), so (a_B=a+b), with no sign restriction. Since
(P,Q) are regular on the finite normalizer along (B), write
\[
 P=P_0+uP_1+O(u^2),\qquad Q=Q_0+uQ_1+O(u^2),
\]
where (P_0=P|_B=p\circ q_B) and (Q_0=Q|_B=q\circ q_B). Taking the
coefficient of (du\wedge dz), with (D=\partial_z), in the function-field
identity (dP\wedge dQ=dx\wedge dy) gives the exact equality
\[
 (\partial_uP)D(Q)-(D(P))\partial_uQ
 = (\partial_ux)D(y)-(D(x))\partial_uy.                 \tag{J_B}
\]
Its boundary coefficient on the (P,Q) side is
\[
 P_1D(Q_0)-D(P_0)Q_1.
\]
The source-coordinate side begins, when its displayed coefficient is nonzero,
\[
 u^{a+b-1}\bigl(aX_0D(Y_0)-bY_0D(X_0)\bigr),
\]
with higher terms retained if this coefficient cancels. This leading coefficient
is not assumed nonzero. Formula (J_B), not a nonvanishing claim, covers
(a_B>0), (a_B=0), and (a_B<0); for nonpositive (a_B), any apparent
negative-order terms must cancel to the order forced by regularity of (P,Q).

The order of this identity is sharper than its constant coefficient. Let
\(\rho_B:=\operatorname{ord}_B(\pi^*\Gamma_3)\) be the **normal
ramification index** of the finite map at the generic point of B, and let
\(\delta_B=f_B\) remain its residue degree. These are distinct from each
other, from the signed \(a_B\), from any missing-sheet degree, and from
pointwise ramification of \(q_B\). Since \(\Gamma_3\) is smooth at its
generic point and the residue extension is separable in characteristic zero,
local target coordinates \((H,\xi)\), with \(H=0\) defining \(\Gamma_3\),
give
\[
H\circ\pi=u^{\rho_B}C(u,z),\quad C(0,z)\ne0,
\qquad \xi\circ\pi=\xi_B(z)+O(u),\quad D\xi_B\ne0
\]
generically. The change from \((P,Q)\) to \((H,\xi)\) has unit
Jacobian at the generic point. Direct differentiation gives
\[
d(H\circ\pi)\wedge d(\xi\circ\pi)
=u^{\rho_B-1}\bigl(\rho_B C(0,z)\,du\wedge d\xi_B+O(u)\bigr).
\]
Hence the full target Jacobian coefficient has exact order \(\rho_B-1\) in
u, with first nonzero coefficient a nonzero unit times
\(\rho_B C(0,z)D\xi_B\).

Equivalently, put \(m_B=v_B(x)\), \(n_B=v_B(y)\), so
\(a_B=m_B+n_B\), and write \(x=u^{m_B}X\), \(y=u^{n_B}Y\) with X,Y
units. As a formal 1-form in the residue variable,
\[
\begin{aligned}
\mathcal W_B(u)&:=(\partial_u x)\,d_B y-(\partial_u y)\,d_B x
                 =(\partial_u P)\,d_B Q-(\partial_u Q)\,d_B P,\\
\mathcal W_B(u)&=u^{a_B-1}\mathcal L_B(u),\\
\mathcal L_B(u)&=(m_BX+u\partial_uX)d_BY-(n_BY+u\partial_uY)d_BX.
\end{aligned}
\]
The coefficients of \(\mathcal L_B\) are regular formal coefficients in u.
Because \(\operatorname{ord}_u\mathcal W_B=\rho_B-1\), its first nonzero
coefficient is exactly at index \(\rho_B-a_B\). In particular
\[
\boxed{\rho_B\ge a_B\quad\text{for every actual B, with every sign of }a_B.}
\]
If the first source residue form
\[
\omega_B=m_BX_0\,d_BY_0-n_BY_0\,d_BX_0
=X_0Y_0(m_B\,d_B\log Y_0-n_B\,d_B\log X_0)
\]
is nonzero, then \(\rho_B=a_B\). If it vanishes, the later normal
coefficients determine the gap \(\rho_B-a_B>0\). In particular, for
\(a_B\le0\) all negative-order source coefficients must cancel before the
regular target coefficient can occur. This keeps the sign strata separate.
The coefficient \(\omega_B\) directly equals the target u^0 coefficient
\(P_1d_BQ_B-Q_1d_BP_B\) only when \(a_B=1\); otherwise the first
nonzero coefficient can occur at a different transverse order. Under a
change of normal parameter the higher coefficients transform triangularly,
not each by a separate unit. The first nonzero index is invariant, and the
initial form \(\omega_B\) changes by a unit (with the induced tangent
coordinate change), so its vanishing/nonvanishing is invariant.

For the pointwise formula, take an embedded resolution
\(\sigma:\widehat T\to\mathbb A^2_{P,Q}\) of \(\Gamma_3\), so its strict
transform \(\widehat\Gamma_3\) is smooth and isomorphic to
\(\widetilde\Gamma_3\). Normalize the main component of the base change of
Y to \(\widehat T\), then resolve it, and let \(\widehat B\) be the strict
transform of B. These birational operations leave \(\widetilde B\),
\(\delta_B\), and the generic normal index \(\rho_B\) unchanged. At a finite
point b of \(\widehat B\), choose coordinates \((H,\xi)\) at its image with
\(H=0\) defining \(\widehat\Gamma_3\), and write
\(\sigma^*(dP\wedge dQ)=J_\sigma\,dH\wedge d\xi\). Put
\(\nu_{\xi_b}=\operatorname{ord}_{\xi_b}(J_\sigma|_{\widehat\Gamma_3})\).
On the resolved source the complete local total transform is
\[
\operatorname{div}(H\circ\widetilde\pi)
=\rho_B\widehat B+\sum_{D\ne\widehat B}m_DD,
\qquad
\chi_{B,b}^{\Gamma_3}:=\sum_{D\ne\widehat B}m_DI_b(\widehat B,D).
\]
The sum includes every other retained or missing prime and every
source-resolution exceptional divisor through b. Thus \(\chi_{B,b}^{\Gamma_3}\)
is nonnegative and is distinct from the P-line correction \(\kappa_{B,b}\)
and the cubic ledger term \(T_{iB}\).

Let \(s_b\) be the ramification index of the **curve map**
\(q_B:\widetilde B\to\widetilde\Gamma_3\) at b, and put
\(k_q=\operatorname{ord}_{\xi_b}(q')\),
\(k_p=\operatorname{ord}_{\xi_b}(p-x_*)\). Factoring the total transform
and differentiating gives the exact correction formula. To define its
coefficient precisely, choose a local equation \(u=0\) for \(\widehat B\)
and a parameter \(t\) on \(\widehat B\) at b. Write
\[
(\sigma\circ\widetilde\pi)^*(dP\wedge dQ)
=u^{\rho_B-1}\bigl(\Lambda_B(t)+O(u)\bigr)\,du\wedge dt.
\]
The coefficient \(\Lambda_B\) is defined up to multiplication by a local
unit when the normal or tangent parameters are changed; its order at b is
well-defined. Factoring the total transform and differentiating gives
\[
\operatorname{ord}_b\Lambda_B
=\chi_{B,b}^{\Gamma_3}+s_b-1+s_b\nu_{\xi_b},
\quad
\operatorname{ord}_b(dQ_B)=s_b-1+s_b\operatorname{ord}_{\xi_b}(q'),
\quad
\operatorname{ord}_b(\Delta_B)=s_b k_p.
\]
Thus the full Jacobian couples the Q-residue derivative at a P-line point to
the first nonzero transverse source coefficient, curve ramification of
\(q_B\), the target resolution Jacobian, and all other divisors and source
exceptionals over \(\Gamma_3\). It does not show that \(dQ_B\) is nonzero
there: the q' term is independent, and \(\Lambda_B\) is not bounded by the
reviewed ledger. At a point of \(\operatorname{div}_0(\Delta_B)\),
\(k_p\ge1\); if also \(R(Q_B)=0\), the reviewed ideal identity still gives
only the existing minimum-order common scheme, including a possible double
root. It adds no condition on q' at that point.

The reviewed branch-correspondence formula already gives the complete
pointwise divisor of \(\Delta_B\) as the actual fibre-branch contacts plus
\(\kappa_{B,b}\). This result neither rederives nor sharpens that formula: it
adds the leading coefficient of the two-form \(dP\wedge dQ\). No identity
here identifies \(\chi_{B,b}^{\Gamma_3}\) with \(\kappa_{B,b}\), a cubic
intersection, or a term of \(T_{iB}\), and no branch-incidence label is
assigned to an uncompleted contact.

This is a general codimension-one identity on each actual prime over
\(\Gamma_3\); it is separate from the reviewed split-chart coefficient
tower, which uses the common \((t,s)\) chart and the two actual primes
\(M_0,M_1\) to derive polynomial coefficient relations and the m=7/9
contact split. No map from an arbitrary B to that chart is asserted here.

This formula keeps singular-image and exceptional corrections explicit
instead of assigning them to the line or cubic divisors. Points at infinity
remain in projective Riemann--Hurwitz and divisor balances. No global
derivative divisor bound follows because neither \(\chi_{B,b}^{\Gamma_3}\)
nor the divisor of \(\Lambda_B\) is bounded by the current evidence.

The same codimension-one argument applies to every prime Z over \(\Gamma_3\),
including retained primes; on retained primes the map is étale and
\(\rho_Z=1\). Finally, the finite-normalizer degree identity sums **all** divisors
\(Z\subset\pi^{-1}(\Gamma_3)\), retained and missing:
\[
\mu=\sum_{Z\mid\Gamma_3}\rho_Zf_Z.
\]
The local Jacobian inequality gives the signed source balance
\(\sum_Z(\rho_Z-a_Z)f_Z\ge0\). For the missing B primes,
\[
\sum_{B:\,a_B>0}a_B\delta_B
\le\sum_{B\text{ missing}}\rho_B\delta_B\le\mu.
\]
Let \(\mathcal M_{\Gamma_3}\) denote every missing prime above \(\Gamma_3\).
Summing the complete cubic ledger over all \(B\in\mathcal M_{\Gamma_3}\)
also gives the exact all-component identity
\[
\sum_B T_{iB}+3\sum_B I_{iB}
+d_i\sum_{Z\text{ retained over }\Gamma_3}\rho_Zf_Z
+d_i\sum_{B\in\mathcal M_{\Gamma_3}}(\rho_B-1)\delta_B=d_i\mu.
\]
Here each \(T_{iB}\) still contains every retained-source, other-missing,
and exceptional intersection with its actual multiplicity. Exceptional
divisors introduced only on a chosen resolution are not terms in the finite
map's fundamental degree sum; they remain in \(T_{iB}\). These identities
are new source-valid capacities, but they scale with the unknown \(\mu\) and
give no source-independent ceiling for \(T_{iB}\).

## Evidence and stopping point

The exact line-scheme evidence remains valid: on each actual (B),
\[
 (h_i,\Delta_B)=(R(Q_B),\Delta_B),\qquad
 (h_0,h_1)=(R(Q_B),\Delta_B).
\]
The resultant evidence remains exactly the common-zero statement
\(\operatorname{Res}_Y(g_0,g_1)(P_B)=c^2\Delta_B^2\); it excludes simultaneous
off-line zeros only. Neither identity contains the transverse coefficients in
(J_B), and neither bounds the individual off-line divisor. The reviewed
source ledger therefore remains
\(\delta_Bd_i=3I_{iB}+T_{iB}\), with
\(0\le T_{iB}\le\delta_B(6n-1)-3I_{iB}\); this grows with \(\delta_B\).
The CAP inequality applies only to the stated (a_B>0) weighted sum and has
no reviewed upper bound for (C(P)). No terms or signs are dropped here.

The split-chart full-Jacobian identities (the vanishing coefficients at
(t^{-5},t^{-4},t^{-3})) are source-global constraints on the single
polynomial pair, but their established consumer is the (M_0,M_1) coefficient
tower and the (m=7/9) contact split. This result's codimension-one
ramification/Wronskian formula applies instead to each actual prime B over
\(\Gamma_3\); it does not import the split chart's coefficient relations.

**First gap.** The identity now fixes the normal order \(\rho_B-1\) and gives
the exact pointwise corrections \(\chi_{B,b}^{\Gamma_3}\) and
\(\nu_{\xi_b}\), but does not bound their complete divisors, the first
nonzero source transverse coefficient, or q' at the roots of p-x*. A
decisive next step is an actual-source bound for these terms over
\(\operatorname{div}_0(\Delta_B)\), with all finite branches and infinity
terms included. No current input supplies such a bound.

**Closest hostile controls.** The actual split-chart primes \(M_0,M_1\) have
normal ramification three over their marked image cubics but signed
\(a_{M_i}=1\). They show that the first residue Wronskian can cancel and
\(\rho=a\) cannot be asserted for all actual primes; they are not primes over
\(\Gamma_3\). Separately, the reviewed target-equation family has \(4k\)
off-line zeros of each cubic at cover degree k. It rules out deriving an
individual \(T_{iB}\) bound from the common target equations alone, but is
not an actual Keller source.

**Falsifier of this disposition.** An exact actual-source calculation that
bounds the first nonzero Wronskian coefficient and all target/source
resolution corrections, and thereby bounds \(dQ_B\) or individual cubic
zeros on the P-line with all signs and every \(T_{iB}\) term retained, would
overturn the stated stopping point. A target-curve or isolated local model
does not suffice.

**Return condition.** Resume this same subclaim when a source-valid divisor
bound for the first nonzero Wronskian coefficient and the singular/exceptional
corrections is available. Substitute it into the complete ledger, and either
prove a sharper residual estimate or identify its first exact failure.
Consumer: `ROW8C_GEOM_CONSUMPTION` / `NORMALIZER_DIVISOR_BRIDGE` m=7 residual
only.

## Provenance and review boundary

Frozen source base: `06d08b08` (full SHA and input hashes are in the adjacent
`freeze.json`). Principal inputs are the reviewed full-J split-chart
derivation, the exact actual-prime line ideal and independent review, the
source-normalizer budget, the reviewed branch correspondence, and the
resultant/common-zero result. This updated codimension-one package is
author-level and awaits independent review. It establishes the stated
normal-ramification and residue-Wronskian identities only; no m=9,
unrestricted row-8c, or JC2 conclusion follows.
